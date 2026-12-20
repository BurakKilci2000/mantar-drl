"""Değerlendirme betiği (K2, K3): bütün yöntemleri aynı test senaryolarında çalıştırır.

Çalıştırma (proje kök klasöründen):
    python degerlendir.py                              # bütün yöntemler, üç tür
    python degerlendir.py --turler istiridye           # tek tür
    python degerlendir.py --yontemler sabit_recete kural_tabanli
    python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis   # 9. hafta: 30 senaryo
    python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_belirlenimci \
        --yontemler ppo_ayrik ppo_iklim ppo_ayrik_belirlenimci ppo_iklim_belirlenimci   # 10. hafta

Yöntemler: sabit_recete, kural_tabanli, ayarlanmis_kural, ppo
  ayarlanmis_kural için önce:  python -m rakipler.ayarlanmis_kural
  ppo için önce:               python egit.py --tur <tür> --tohum <n>   (runs/ppo/<tür>/<n>/model.zip)
  Eksik olan yöntem uyarıyla atlanır.
  ppo_ayrik_belirlenimci, ppo_iklim_belirlenimci: aynı modeller, eylem örneklenmeden seçilir. Hangisinin
  test senaryolarında kullanılacağı yalnız doğrulama tohumlarında (seeds_dogrulama.txt, 100–109) seçilir.

Test tohumları seeds.txt'den (ya da --tohum-dosyasi ile verilen dosyadan) okunur. Her test tohumu aynı
dış hava, suş kayması, verimlilik ve kontaminasyon rastgeleliğini üretir; yani bütün yöntemler aynı
senaryolarla karşılaşır.

Her bölümde ekonomik ölçütlerin yanında karar ölçütleri (analiz/karar_metrikleri.py: hasat doğruluğu,
F1, zamanlama hatası, şok gecikmesi, izleme hatası) ve karar verme süresi (ms) de kaydedilir.

Çıktılar (runs/<cikti>/, varsayılan runs/degerlendirme/):
    sonuclar.csv   her yöntem × tür × (eğitim tohumu) × test tohumu için bir satır
    ozet.csv       yöntem × tür için ortalama ve standart sapma
    ozet.md        rapora konacak tablolar (ekonomik ölçütler, karar ölçütleri)
    karsilastirma.png
Anlamlılık testleri ve güven aralıkları için: python -m analiz.istatistik --cikti <cikti>
"""

import argparse
import os
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

from analiz.karar_metrikleri import KararIzleyici, mikro_ozet  # noqa: E402
from mantar_ortami.ortam import TURLER, MantarOrtami  # noqa: E402
from rakipler.kural_tabanli import KuralTabanli  # noqa: E402
from rakipler.sabit_recete import SabitRecete  # noqa: E402

YONTEMLER = ["sabit_recete", "kural_tabanli", "ayarlanmis_kural", "ppo", "ppo_ayrik", "ppo_iklim",
             "ppo_ayrik_belirlenimci", "ppo_iklim_belirlenimci",
             "ppo_iklim_uzun", "ppo_iklim_uzun_belirlenimci",   # 10. hafta: shiitake uzun eğitim (egit.py --ek uzun)
             "ppo_iklim_hpo", "ppo_iklim_hpo_belirlenimci",     # 13. hafta: aramada bulunan ayarlarla (--ek hpo)
             "ppo_iklim_kontrol", "ppo_iklim_kontrol_belirlenimci",   # 13. hafta: bugünkü ayarlar, tek çekirdekle
             "ppo_artik", "ppo_artik_belirlenimci"]   # 13. hafta: artık PPO (egit.py --eylem artik)
BELIRLENIMCI_EK = "_belirlenimci"   # 10. hafta: aynı model, eylem örneklenmeden (en olası eylem) seçilir
OLCUTLER = {   # sütun → tablodaki başlık
    "net_kazanc_tl": "Net kazanç (TL)",
    "hasat_kg": "Hasat (kg)",
    "biyolojik_verimlilik": "BV",
    "ortalama_kalite": "Kalite",
    "kwh_kg": "kWh/kg",
    "su_l_kg": "Su (L/kg)",
    "ihlal_orani": "İhlal oranı",
    "gun": "Döngü (gün)",
}
KARAR_OLCUTLERI = {   # 9. hafta: kararların doğruluğu
    "zamanlama_mae_gun": "Hasat zamanlama hatası (gün)",
    "erken_sok": "Erken şok",
    "sok_gecikme_saat": "Şok gecikmesi (saat)",
    "sicaklik_rmse_c": "Sıcaklık izleme RMSE (°C)",
    "nem_rmse": "Nem izleme RMSE (%)",
    "karar_ms": "Karar süresi (ms)",
}


def bolum_calistir(ortam, politika, tohum: int) -> dict:
    politika.sifirla(tohum)
    gozlem, _ = ortam.reset(seed=tohum)
    izleyici = KararIzleyici(ortam)
    odul, kazanc, bitti, sureler = 0.0, 0.0, False, []
    while not bitti:
        t0 = time.perf_counter()
        eylem = politika.eylem_sec(gozlem)
        sureler.append(time.perf_counter() - t0)
        izleyici.once(eylem)
        gozlem, r, terminated, truncated, bilgi = ortam.step(eylem)
        izleyici.sonra(bilgi)
        odul += r
        kazanc += bilgi["odul_tl"]
        bitti = terminated or truncated
    z = bilgi["ozet"]
    hasat_var = z["hasat_kg"] > 0
    return {**z, "odul": odul, "net_kazanc_tl": kazanc,
            "kwh_kg": z["kwh_kg"] if hasat_var else float("nan"),        # hasat yoksa tanımsız
            "su_l_kg": z["su_l"] / z["hasat_kg"] if hasat_var else float("nan"),
            "hasatsiz": not hasat_var, "kesildi": bool(truncated),
            **izleyici.ozet(),
            "karar_ms": 1000.0 * float(np.mean(sureler)), "karar_ms_maks": 1000.0 * float(np.max(sureler))}


def politikalar(yontem: str, ortam, tur: str, kayit_kok: Path):
    """(eğitim tohumu, politika) çiftleri üretir; öğrenmeyen yöntemlerde eğitim tohumu -1'dir."""
    if yontem == "sabit_recete":
        yield -1, SabitRecete(ortam)
    elif yontem == "kural_tabanli":
        yield -1, KuralTabanli(ortam)
    elif yontem == "ayarlanmis_kural":
        from rakipler.ayarlanmis_kural import parametreleri_oku
        p = parametreleri_oku()[tur]
        yield -1, KuralTabanli(ortam, {k: v for k, v in p.items() if k != "dogrulama_odulu"})
    elif yontem.startswith("ppo"):   # ppo (9. hafta, eşikleme), ppo_ayrik, ppo_iklim (10. hafta)
        from ajanlar.ppo_ajani import PPOAjani
        klasor, belirlenimci = ppo_ayari(yontem)
        modeller = sorted((kayit_kok / klasor / tur).glob("*/model.zip"))
        if not modeller:
            raise FileNotFoundError(f"runs/{klasor}/{tur}/ altında model yok")
        for m in modeller:
            yield int(m.parent.name), PPOAjani(m, ortam, belirlenimci=belirlenimci)


def ppo_ayari(yontem: str) -> tuple[str, bool]:
    """"ppo_iklim_belirlenimci" → ("ppo_iklim", True): model klasörü ve eylem seçme biçimi."""
    if yontem.endswith(BELIRLENIMCI_EK):
        return yontem[: -len(BELIRLENIMCI_EK)], True
    return yontem, False


def ozetle(df: pd.DataFrame) -> pd.DataFrame:
    anahtar = ["tur", "yontem"]
    sutunlar = list(OLCUTLER) + [k for k in KARAR_OLCUTLERI if k in df.columns]
    g = df.groupby(anahtar, sort=False)[sutunlar]
    ozet = g.mean().add_suffix("_ort").join(g.std(ddof=1).add_suffix("_std"))
    ozet["bolum"] = g.size()
    ozet["hasatsiz_bolum"] = df.groupby(anahtar, sort=False)["hasatsiz"].sum()
    if "hasat_tp" in df.columns:                          # hasat sınıflandırması: mikro ortalama
        mikro = df.groupby(anahtar, sort=False).apply(lambda x: pd.Series(mikro_ozet(x)), include_groups=False)
        ozet = ozet.join(mikro)
    return ozet.reset_index()


def _hucre(ort: float, std: float) -> str:
    if np.isnan(ort):
        return "–"
    basamak = 0 if abs(ort) >= 100 else (2 if abs(ort) < 10 else 1)
    return f"{ort:.{basamak}f} ± {0 if np.isnan(std) else std:.{basamak}f}"


def markdown_tablo(ozet: pd.DataFrame) -> str:
    satirlar = ["| Tür | Yöntem | " + " | ".join(OLCUTLER.values()) + " | n |",
                "|---|---|" + "---|" * (len(OLCUTLER) + 1)]
    for _, r in ozet.iterrows():
        hucre = [_hucre(r[f"{k}_ort"], r[f"{k}_std"]) for k in OLCUTLER]
        satirlar.append(f"| {r['tur']} | {r['yontem']} | " + " | ".join(hucre) + f" | {int(r['bolum'])} |")
    satirlar.append("\nOrtalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).")
    for _, r in ozet[ozet["hasatsiz_bolum"] > 0].iterrows():
        satirlar.append(f"{r['tur']} / {r['yontem']}: {int(r['hasatsiz_bolum'])} bölümde hiç hasat yok "
                        "(kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).")
    if "hasat_f1" in ozet.columns:
        satirlar += ["", "**Karar ölçütleri**", "",
                     "| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | "
                     + " | ".join(KARAR_OLCUTLERI.values()) + " |",
                     "|---|---|---|---|---|---|" + "---|" * len(KARAR_OLCUTLERI)]
        for _, r in ozet.iterrows():
            sinif = [("–" if np.isnan(r[k]) else f"{r[k]:.2f}")
                     for k in ["hasat_dogruluk", "hasat_kesinlik", "hasat_duyarlilik", "hasat_f1"]]
            karar = [_hucre(r[f"{k}_ort"], r[f"{k}_std"]) for k in KARAR_OLCUTLERI]
            satirlar.append(f"| {r['tur']} | {r['yontem']} | " + " | ".join(sinif + karar) + " |")
        satirlar.append("\nHasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır "
                        "(doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). "
                        "Tanımlar: analiz/karar_metrikleri.py.")
    return "\n".join(satirlar)


def grafik(ozet: pd.DataFrame, yol: Path) -> None:
    olcutler = ["net_kazanc_tl", "hasat_kg", "kwh_kg", "su_l_kg"]
    yontemler = list(dict.fromkeys(ozet["yontem"]))
    turler = list(dict.fromkeys(ozet["tur"]))
    fig, eksenler = plt.subplots(1, len(olcutler), figsize=(4.2 * len(olcutler), 4))
    genislik = 0.8 / len(yontemler)
    for ax, o in zip(eksenler, olcutler):
        for i, y in enumerate(yontemler):
            alt = ozet[ozet["yontem"] == y].set_index("tur").reindex(turler)
            ax.bar(np.arange(len(turler)) + i * genislik, alt[f"{o}_ort"], genislik,
                   yerr=alt[f"{o}_std"].fillna(0), capsize=2, label=y)
        ax.set_xticks(np.arange(len(turler)) + genislik * (len(yontemler) - 1) / 2, turler, rotation=15)
        ax.set_title(OLCUTLER[o])
    eksenler[0].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


def calistir(yontemler, turler, tohum_dosyasi: str = "seeds.txt", cikti_adi: str = "degerlendirme",
             ayarlar: dict | None = None) -> pd.DataFrame:
    """ayarlar verilmezse config.yaml okunur (duyarlılık analizi değiştirilmiş ayarlarla çağırır)."""
    if ayarlar is None:
        with open("config.yaml", encoding="utf-8") as f:
            ayarlar = yaml.safe_load(f)
    with open(tohum_dosyasi, encoding="utf-8") as f:
        test_tohumlari = [int(s) for s in f.read().split()]
    kayit_kok = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    cikti = kayit_kok / cikti_adi
    cikti.mkdir(parents=True, exist_ok=True)

    satirlar = []
    for tur in turler:
        ortam = MantarOrtami(ayarlar, tur=tur)
        for yontem in yontemler:
            try:
                for egitim_tohumu, politika in politikalar(yontem, ortam, tur, kayit_kok):
                    for t in test_tohumlari:
                        satirlar.append({"yontem": yontem, "tur": tur, "egitim_tohumu": egitim_tohumu,
                                         "test_tohumu": t, **bolum_calistir(ortam, politika, t)})
            except FileNotFoundError as hata:
                print(f"  atlandı: {yontem} / {tur} ({hata})")
    df = pd.DataFrame(satirlar)
    df.to_csv(cikti / "sonuclar.csv", index=False, encoding="utf-8-sig")
    ozet = ozetle(df)
    ozet.to_csv(cikti / "ozet.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    tablo = markdown_tablo(ozet)
    (cikti / "ozet.md").write_text(tablo + "\n", encoding="utf-8")
    grafik(ozet, cikti / "karsilastirma.png")
    print(tablo)
    print("\nKayıtlar:", cikti)
    return df


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Yöntemleri test tohumlarında karşılaştırır")
    ap.add_argument("--yontemler", nargs="+", default=YONTEMLER, choices=YONTEMLER)
    ap.add_argument("--turler", nargs="+", default=TURLER, choices=TURLER)
    ap.add_argument("--tohum-dosyasi", default="seeds.txt", help="test tohumları (varsayılan: seeds.txt, 0–4)")
    ap.add_argument("--cikti", default="degerlendirme", help="runs/ altındaki çıktı klasörü")
    a = ap.parse_args()
    calistir(a.yontemler, a.turler, a.tohum_dosyasi, a.cikti)
