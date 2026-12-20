"""Yalnız iklim PPO için hiperparametre araması (13. hafta).

Neden: Ayarlanmış kuralın dört parametresi doğrulama tohumlarında ızgara aramasıyla ayarlandı; PPO'nun
öğrenme ayarları ise SB3 varsayılanlarına yakın bırakıldı. Bu betik PPO'ya da aynı doğrulama
tohumlarında bir ayar şansı verir.

Kurallar (sonuçlar görülmeden önce yazıldı):
  * Ajan: yalnız iklim PPO (--eylem iklim). Değerlendirme belirlenimci, çünkü 10. haftada doğrulama
    tohumlarında üç tür için de belirlenimci seçildi.
  * Her deneme tek eğitim tohumuyla (0) config.yaml'daki adım sayısı kadar (200 bin) eğitilir ve doğrulama tohumlarında
    (seeds_dogrulama.txt, 100–109) çalıştırılır. Puan: ortalama ekonomik katkı (TL/döngü).
  * İlk deneme bugünkü ayarlardır (config.yaml → egitim). Arama bundan iyisini bulamazsa bu görülür.
  * Arayıcı: Optuna TPE (ilk 10 deneme rastgele, sonra öncekilerin sonucuna göre). Arayıcıya sabit tohum
    verilmez; verilseydi yarıda kesilip yeniden başlatılan ya da iki terminalde çalışan arama aynı ayarları
    yeniden denerdi. Her denemenin ayarı ve puanı arama.db'de kalır, son modeller sabit tohumlarla eğitilir.
  * Test senaryoları (seeds_genis.txt) bu aramada hiç kullanılmaz.
  * Sonra en iyi ayar 0, 1, 2 tohumlarıyla yeniden eğitilir (egit.py --hiper) ve --karsilastir ile
    doğrulama tohumlarında bugünkü modellerle karşılaştırılır. Ayarlanmış model yalnız ortalaması
    yüksekse test senaryolarına geçer.

Çalıştırma (proje kök klasöründen):
    python -m analiz.hiperparametre_arama --tur shiitake --deneme 30
    python -m analiz.hiperparametre_arama --tur shiitake --deneme 2 --adim 4096    # kısa deneme
    python -m analiz.hiperparametre_arama --tur shiitake --yalniz-ozet
    python -m analiz.hiperparametre_arama --tur shiitake --karsilastir

Arama runs/hpo/<tür>/arama.db dosyasına yazılır. Yarıda kesilirse aynı komut kaldığı yerden sürer:
--deneme, bu çalıştırmada eklenecek deneme sayısıdır. Aynı komut iki terminalde birlikte çalıştırılırsa
iki deneme aynı anda yürür (her biri bir işlemci çekirdeği kullanır).

Çıktılar (runs/hpo/<tür>/):
    arama.db              Optuna kaydı
    denemeler.csv         her deneme: ayarlar, puan, standart sapma, hasatsız bölüm, süre
    ozet.md               rapora konacak tablo (en iyi 10 deneme ve bugünkü ayar)
    en_iyi.yaml           en iyi ayarlar (egit.py --hiper bu dosyayı okur)
    deneme_<n>/           her denemenin modeli ve eğitim kayıtları
    karsilastirma/        --karsilastir çıktısı (secim.md)
"""

import argparse
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

TOHUM_DOSYASI = "seeds_dogrulama.txt"
EGITIM_TOHUMU = 0

# Arama uzayı. Sayılı seçenekler raporda açıklanabilsin diye çoğu liste olarak verildi.
UZAY = {
    "ogrenme_orani": (1e-5, 1e-3),              # logaritmik aralık
    "n_steps": [512, 1024, 2048, 4096],         # güncelleme başına toplanan adım
    "batch_size": [32, 64, 128, 256],           # hepsi n_steps'i tam böler
    "n_epochs": [5, 10, 20],
    "gamma": [0.98, 0.99, 0.995],               # etkin ufuk ≈ 50 / 100 / 200 adım ≈ 8 / 17 / 33 gün
    "gae_lambda": [0.9, 0.95, 0.98],
    "clip_eps": [0.1, 0.2, 0.3],
    "ent_coef": [0.0, 1e-4, 1e-3, 1e-2],
    "ag_genisligi": [64, 128, 256],             # iki gizli katmanın genişliği
}


def kok() -> Path:
    return Path(os.environ.get("MANTAR_RUNS_DIR", "runs")) / "hpo"


def bugunku_ayarlar() -> dict:
    with open("config.yaml", encoding="utf-8") as f:
        e = yaml.safe_load(f)["egitim"]
    return {k: e[k] for k in UZAY if k in e} | {"ag_genisligi": e.get("ag_genisligi", 64)}


def oner(deneme) -> dict:
    """Optuna denemesinden bir ayar seti çeker."""
    h = {"ogrenme_orani": deneme.suggest_float("ogrenme_orani", *UZAY["ogrenme_orani"], log=True)}
    for ad, secenekler in UZAY.items():
        if ad != "ogrenme_orani":
            h[ad] = deneme.suggest_categorical(ad, secenekler)
    return h


def dogrulama_tohumlari(dosya: str = TOHUM_DOSYASI) -> list[int]:
    with open(dosya, encoding="utf-8") as f:
        return [int(s) for s in f.read().split()]


def puanla(model_yolu: Path, tur: str, tohumlar: list[int]) -> dict:
    """Modeli doğrulama tohumlarında belirlenimci çalıştırır (degerlendir.py ile aynı bölüm döngüsü)."""
    from ajanlar.ppo_ajani import PPOAjani
    from degerlendir import bolum_calistir
    from mantar_ortami.ortam import MantarOrtami
    with open("config.yaml", encoding="utf-8") as f:
        ayarlar = yaml.safe_load(f)
    ortam = MantarOrtami(ayarlar, tur=tur)
    ajan = PPOAjani(model_yolu, ortam, belirlenimci=True)
    sonuc = [bolum_calistir(ortam, ajan, t) for t in tohumlar]
    katki = np.array([s["net_kazanc_tl"] for s in sonuc])
    return {"puan": float(katki.mean()), "std": float(katki.std(ddof=1)) if len(katki) > 1 else 0.0,
            "hasatsiz": int(sum(s["hasatsiz"] for s in sonuc))}


def hedef_fonksiyonu(tur: str, adim: int | None, tohumlar: list[int]):
    from egit import egit

    def hedef(deneme) -> float:
        h = oner(deneme)
        klasor = kok() / tur / f"deneme_{deneme.number:03d}"
        t0 = time.time()
        model = egit(tur, EGITIM_TOHUMU, adim=adim, eylem="iklim", hiper_ek=h, klasor=klasor)
        p = puanla(model, tur, tohumlar)
        for k, v in p.items():
            deneme.set_user_attr(k, v)
        deneme.set_user_attr("sure_dk", round((time.time() - t0) / 60, 1))
        print(f"deneme {deneme.number}: {p['puan']:.0f} TL/döngü (std {p['std']:.0f}, hasatsız {p['hasatsiz']})")
        return p["puan"]

    return hedef


def calisma_ac(tur: str):
    import optuna
    klasor = kok() / tur
    klasor.mkdir(parents=True, exist_ok=True)
    return optuna.create_study(study_name=f"ppo_iklim_{tur}", direction="maximize",
                               storage=f"sqlite:///{(klasor / 'arama.db').as_posix()}", load_if_exists=True,
                               sampler=optuna.samplers.TPESampler())


def denemeler_tablosu(calisma) -> pd.DataFrame:
    satir = []
    for d in calisma.trials:
        if d.state.name != "COMPLETE":
            continue
        satir.append({"deneme": d.number, **d.params, "puan": d.value, "std": d.user_attrs.get("std"),
                      "hasatsiz": d.user_attrs.get("hasatsiz"), "sure_dk": d.user_attrs.get("sure_dk")})
    return pd.DataFrame(satir)


def ozet_yaz(tur: str, calisma, tohum_dosyasi: str = TOHUM_DOSYASI) -> pd.DataFrame:
    df = denemeler_tablosu(calisma)
    klasor = kok() / tur
    if df.empty:
        print("Tamamlanmış deneme yok.")
        return df
    df.to_csv(klasor / "denemeler.csv", index=False, encoding="utf-8-sig")
    en_iyi = df.loc[df["puan"].idxmax()]
    bugun = df[df["deneme"] == 0]
    sutun = ["deneme"] + list(UZAY) + ["puan", "std", "hasatsiz"]
    sirali = df.sort_values("puan", ascending=False)
    gosterilen = pd.concat([sirali.head(10), bugun]).drop_duplicates("deneme")[sutun]
    satir = ["| " + " | ".join(sutun) + " |", "|" + "---|" * len(sutun)]
    for _, r in gosterilen.iterrows():
        hucre = [f"{r['deneme']:.0f}", f"{r['ogrenme_orani']:.2e}"] + [f"{r[k]:g}" for k in list(UZAY)[1:]]
        hucre += [f"{r['puan']:.0f}", f"{r['std']:.0f}", f"{r['hasatsiz']:.0f}"]
        satir.append("| " + " | ".join(hucre) + " |")
    satir.append(f"\n{tur}: {len(df)} deneme. Puan: doğrulama tohumlarında ({Path(tohum_dosyasi).name}) belirlenimci "
                 f"ortalama ekonomik katkı (TL/döngü), eğitim tohumu {EGITIM_TOHUMU}. Deneme 0 bugünkü ayarlardır.")
    (klasor / "ozet.md").write_text("\n".join(satir) + "\n", encoding="utf-8")
    hiper = {k: (float(en_iyi[k]) if isinstance(en_iyi[k], float) else int(en_iyi[k])) for k in UZAY}
    for k in ("n_steps", "batch_size", "n_epochs", "ag_genisligi"):
        hiper[k] = int(hiper[k])
    with open(klasor / "en_iyi.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump({"tur": tur, "deneme": int(en_iyi["deneme"]), "puan": float(en_iyi["puan"]),
                        "bugunku_ayar_puani": float(bugun["puan"].iloc[0]) if not bugun.empty else None,
                        "hiperparametreler": hiper}, f, allow_unicode=True, sort_keys=False)
    print("\n".join(satir))
    return df


def ara(tur: str, deneme_sayisi: int, adim: int | None = None, tohum_dosyasi: str = TOHUM_DOSYASI) -> None:
    import optuna
    import torch
    torch.set_num_threads(1)    # küçük ağda tek çekirdek aynı hızda; paralel terminaller birbirini yavaşlatmaz
    optuna.logging.set_verbosity(optuna.logging.WARNING)
    calisma = calisma_ac(tur)
    if not calisma.trials:                      # deneme 0: bugünkü ayarlar
        calisma.enqueue_trial(bugunku_ayarlar())
    calisma.optimize(hedef_fonksiyonu(tur, adim, dogrulama_tohumlari(tohum_dosyasi)), n_trials=deneme_sayisi)
    ozet_yaz(tur, calisma, tohum_dosyasi)


def karsilastir(tur: str, tohum_dosyasi: str = TOHUM_DOSYASI) -> pd.DataFrame:
    """Bugünkü modeller (runs/ppo_iklim) ile aramada bulunan ayarlarla eğitilenler (runs/ppo_iklim_hpo),
    ikisi de 0–2 tohumlarıyla, doğrulama tohumlarında belirlenimci karşılaştırılır.
    runs/ppo_iklim_kontrol varsa o da gösterilir: bugünkü ayarlar, ayarlanmış modellerle aynı koşullarda
    (aynı kod, OMP_NUM_THREADS=1) yeniden eğitilmiş. Seçim kuralını değiştirmez, yalnız yorum içindir."""
    import degerlendir
    kayit = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    yontemler = ["ppo_iklim_belirlenimci", "ppo_iklim_hpo_belirlenimci"]
    if (kayit / "ppo_iklim_kontrol" / tur).exists():
        yontemler.append("ppo_iklim_kontrol_belirlenimci")
    cikti = Path("hpo") / tur / "karsilastirma"
    df = degerlendir.calistir(yontemler, [tur], tohum_dosyasi, str(cikti))
    o = df.groupby("yontem")["net_kazanc_tl"].mean()
    t = df.groupby(["yontem", "egitim_tohumu"])["net_kazanc_tl"].mean().unstack().round(0)
    secim = ("ppo_iklim_hpo_belirlenimci" if o.get("ppo_iklim_hpo_belirlenimci", -np.inf)
             > o.get("ppo_iklim_belirlenimci", -np.inf) else "ppo_iklim_belirlenimci")
    metin = (f"{tur}, doğrulama tohumları: bugünkü ayarlar {o.get('ppo_iklim_belirlenimci', np.nan):.0f}, "
             f"aramada bulunan ayarlar {o.get('ppo_iklim_hpo_belirlenimci', np.nan):.0f} TL/döngü "
             f"({df['egitim_tohumu'].nunique()} eğitim tohumu × {df['test_tohumu'].nunique()} senaryo). "
             f"Seçim: {secim}. Kural: ortalaması yüksek olan; eşitlikte bugünkü ayarlar.")
    if "ppo_iklim_kontrol_belirlenimci" in o:
        metin += (f"\nKontrol (bugünkü ayarlar, aynı koşullarda yeniden eğitildi): "
                  f"{o['ppo_iklim_kontrol_belirlenimci']:.0f} TL/döngü. Seçime katılmaz.")
    metin += "\n\nEğitim tohumu başına ortalama (TL/döngü):\n" + t.to_string()
    yol = kayit / cikti / "secim.md"
    yol.write_text(metin + "\n", encoding="utf-8")
    print(metin)
    return df


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Yalnız iklim PPO için hiperparametre araması")
    ap.add_argument("--tur", required=True, choices=["istiridye", "shiitake", "aslan_yelesi"])
    ap.add_argument("--deneme", type=int, default=30, help="bu çalıştırmada eklenecek deneme sayısı")
    ap.add_argument("--adim", type=int, default=None, help="deneme başına eğitim adımı (varsayılan: config.yaml)")
    ap.add_argument("--tohum-dosyasi", default=TOHUM_DOSYASI)
    ap.add_argument("--yalniz-ozet", action="store_true", help="eğitmeden özet tabloyu yeniden yazar")
    ap.add_argument("--karsilastir", action="store_true", help="yeniden eğitilen modelleri doğrulamada karşılaştırır")
    a = ap.parse_args()
    if a.karsilastir:
        karsilastir(a.tur, a.tohum_dosyasi)
    elif a.yalniz_ozet:
        ozet_yaz(a.tur, calisma_ac(a.tur), a.tohum_dosyasi)
    else:
        ara(a.tur, a.deneme, a.adim, a.tohum_dosyasi)
