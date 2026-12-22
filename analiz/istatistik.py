"""Yöntemlerin istatistiksel karşılaştırması (9. hafta).

Girdi: degerlendir.py'nin ürettiği runs/<cikti>/sonuclar.csv
    python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis
    python -m analiz.istatistik --cikti degerlendirme_genis
    python -m analiz.istatistik --cikti degerlendirme_genis --referans ayarlanmis_kural

Yöntem
    Birim: test senaryosu (test tohumu). Bütün yöntemler aynı senaryolarla karşılaştığı için
    karşılaştırmalar EŞLEŞTİRİLMİŞTİR. PPO'da birden çok eğitim tohumu varsa her test tohumu için
    eğitim tohumlarının ortalaması alınır; eğitim tohumları arasındaki fark ayrıca raporlanır.

    Her tür × yöntem × ölçüt için:
        ortalama ve %95 güven aralığı (bootstrap, 10 000 yeniden örnekleme, yüzdelik yöntemi)
    Her yöntem için referansa göre (varsayılan: sabit_recete):
        fark = yöntem − referans (aynı test tohumunda)
        ortalama fark ve %95 bootstrap güven aralığı; medyan fark
        Wilcoxon testi medyanı sınadığı için "daha iyi / daha kötü" yönü medyan farkın işaretinden okunur
        Wilcoxon işaretli sıra testi (dağılım varsayımı yok; ana test) ve eşleştirilmiş t testi
        Holm–Bonferroni düzeltmesi (aynı tür ve ölçütteki karşılaştırmalar bir aile sayılır)
        Eşleşen senaryo sayısı 6'dan azsa (ör. hiç hasat dalgası oluşmayan bölümler ölçüt dışı kaldığında)
        Wilcoxon testi anlamlılık veremez; bu satırlar "yetersiz örnek" diye işaretlenir
        etki büyüklüğü: Cohen d_z = ortalama fark / farkların standart sapması
    PPO eğitim tohumu sağlamlığı: her eğitim tohumunun test ortalaması, en iyi ve en kötü tohum farkı.

Çıktılar (runs/<cikti>/):
    istatistik_gu.csv          ortalama ve güven aralıkları (referanstan bağımsız)
    istatistik_karsilastirma.csv referansa göre farklar ve p değerleri
    istatistik.md              rapora konacak tablolar
    dagilim_<olcut>.png        test senaryolarına göre dağılım (kutu grafiği)
    hasat_yaslari.png          yapılan hasatların meyve yaşı dağılımı ve doğru hasat penceresi
Referans sabit_recete değilse karşılaştırma dosyalarının adına referans eklenir
(istatistik_karsilastirma_ayarlanmis_kural.csv, istatistik_ayarlanmis_kural.md). Böylece aynı klasörde
iki referansla çalıştırılan analiz birbirinin üzerine yazmaz (14. hafta).
"""

import argparse
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

OLCUTLER = {   # sütun → (başlık, büyük olan iyi mi)
    "net_kazanc_tl": ("Net kazanç (TL)", True),
    "hasat_kg": ("Hasat (kg)", True),
    "kwh_kg": ("kWh/kg", False),
    "ortalama_kalite": ("Kalite", True),
    "hasat_dogruluk": ("Hasat doğruluğu", True),
    "zamanlama_mae_gun": ("Hasat zamanlama hatası (gün)", False),
}
BOOTSTRAP = 10_000
ALFA = 0.05
EN_AZ_N = 6     # çift yönlü Wilcoxon testi n < 6 iken hiçbir veride p < 0,05 veremez


def bootstrap_gu(x: np.ndarray, rng: np.random.Generator, n: int = BOOTSTRAP) -> tuple:
    """Ortalamanın %95 bootstrap güven aralığı (yüzdelik yöntemi)."""
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return float("nan"), float("nan")
    ortalamalar = rng.choice(x, size=(n, len(x)), replace=True).mean(axis=1)
    return float(np.percentile(ortalamalar, 2.5)), float(np.percentile(ortalamalar, 97.5))


def holm(p_degerleri: list) -> list:
    """Holm–Bonferroni düzeltilmiş p değerleri (NaN'lar korunur)."""
    p = np.asarray(p_degerleri, dtype=float)
    gecerli = ~np.isnan(p)
    m = int(gecerli.sum())
    duzeltilmis = np.full_like(p, np.nan)
    if m == 0:
        return duzeltilmis.tolist()
    sira = np.argsort(np.where(gecerli, p, np.inf))[:m]
    onceki = 0.0
    for i, j in enumerate(sira):
        deger = min(1.0, (m - i) * p[j])
        onceki = max(onceki, deger)               # monotonluk
        duzeltilmis[j] = onceki
    return duzeltilmis.tolist()


def senaryo_tablosu(df: pd.DataFrame) -> pd.DataFrame:
    """Her tür × yöntem × test tohumu için bir satır (PPO: eğitim tohumlarının ortalaması)."""
    df = df.copy()
    if "hasat_dogruluk" in df.columns:
        df["hasat_dogruluk"] = df["hasat_tp"] / df["dalga_sayisi"].where(df["dalga_sayisi"] > 0)
    sutunlar = [k for k in OLCUTLER if k in df.columns]
    return df.groupby(["tur", "yontem", "test_tohumu"], sort=False)[sutunlar].mean().reset_index()


def eslestirilmis_test(fark: np.ndarray) -> dict:
    fark = fark[~np.isnan(fark)]
    n = len(fark)
    sonuc = {"n": n, "p_wilcoxon": float("nan"), "p_t": float("nan"), "d_z": float("nan")}
    if n < 2:
        return sonuc
    if np.allclose(fark, 0.0):
        return {**sonuc, "p_wilcoxon": 1.0, "p_t": 1.0, "d_z": 0.0}
    try:
        sonuc["p_wilcoxon"] = float(stats.wilcoxon(fark, zero_method="wilcox").pvalue)
    except ValueError:                             # bütün farklar sıfır ya da çok az gözlem
        pass
    sd = fark.std(ddof=1)
    if sd > 1e-9 * max(1.0, abs(fark.mean())):      # farklar sabitse (yalnız yuvarlama gürültüsü) d_z tanımsız
        sonuc["p_t"] = float(stats.ttest_1samp(fark, 0.0).pvalue)
        sonuc["d_z"] = float(fark.mean() / sd)
    return sonuc


def analiz_et(sonuclar: pd.DataFrame, referans: str, tohum: int = 0):
    rng = np.random.default_rng(tohum)
    sen = senaryo_tablosu(sonuclar)
    olcutler = [k for k in OLCUTLER if k in sen.columns]

    gu_satirlari = []
    for (tur, yontem), alt in sen.groupby(["tur", "yontem"], sort=False):
        for k in olcutler:
            x = alt[k].to_numpy(dtype=float)
            alt_s, ust_s = bootstrap_gu(x, rng)
            gu_satirlari.append({"tur": tur, "yontem": yontem, "olcut": k, "n": int((~np.isnan(x)).sum()),
                                 "ortalama": float(np.nanmean(x)) if (~np.isnan(x)).any() else float("nan"),
                                 "std": float(np.nanstd(x, ddof=1)) if (~np.isnan(x)).sum() > 1 else float("nan"),
                                 "gu_alt": alt_s, "gu_ust": ust_s})
    gu = pd.DataFrame(gu_satirlari)

    kars_satirlari = []
    for tur, alt in sen.groupby("tur", sort=False):
        ref = alt[alt["yontem"] == referans].set_index("test_tohumu")
        if ref.empty:
            continue
        for yontem in [y for y in alt["yontem"].unique() if y != referans]:
            diger = alt[alt["yontem"] == yontem].set_index("test_tohumu")
            ortak = ref.index.intersection(diger.index)
            for k in olcutler:
                fark = (diger.loc[ortak, k] - ref.loc[ortak, k]).to_numpy(dtype=float)
                alt_s, ust_s = bootstrap_gu(fark, rng)
                kars_satirlari.append({"tur": tur, "yontem": yontem, "referans": referans, "olcut": k,
                                       "ortalama_fark": float(np.nanmean(fark)) if len(fark) else float("nan"),
                                       "medyan_fark": float(np.nanmedian(fark)) if len(fark) else float("nan"),
                                       "gu_alt": alt_s, "gu_ust": ust_s, **eslestirilmis_test(fark)})
    kars = pd.DataFrame(kars_satirlari)
    if not kars.empty:
        kars["p_holm"] = np.nan
        for _, idx in kars.groupby(["tur", "olcut"]).groups.items():
            kars.loc[idx, "p_holm"] = holm(kars.loc[idx, "p_wilcoxon"].tolist())
        kars["anlamli"] = kars["p_holm"] < ALFA
    return sen, gu, kars


def ppo_tohum_sagligi(sonuclar: pd.DataFrame) -> pd.DataFrame:
    ppo = sonuclar[sonuclar["yontem"].astype(str).str.startswith("ppo")]
    if ppo.empty:
        return pd.DataFrame()
    t = ppo.groupby(["yontem", "tur", "egitim_tohumu"])["net_kazanc_tl"].mean().reset_index()
    return t.groupby(["yontem", "tur"])["net_kazanc_tl"].agg(["count", "mean", "min", "max", "std"]).reset_index().rename(
        columns={"count": "egitim_tohumu", "mean": "ortalama", "min": "en_kotu", "max": "en_iyi"})


def _sayi(x: float, basamak: int | None = None) -> str:
    if x is None or np.isnan(x):
        return "–"
    if basamak is None:
        basamak = 0 if abs(x) >= 100 else (2 if abs(x) < 10 else 1)
    return f"{x:.{basamak}f}"


def _p(p: float) -> str:
    if np.isnan(p):
        return "–"
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


def markdown(gu: pd.DataFrame, kars: pd.DataFrame, saglik: pd.DataFrame, referans: str) -> str:
    s = ["## Ortalama ve %95 güven aralığı", "",
         "Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.", ""]
    olcutler = [k for k in OLCUTLER if k in set(gu["olcut"])]
    s.append("| Tür | Yöntem | n | " + " | ".join(OLCUTLER[k][0] for k in olcutler) + " |")
    s.append("|---|---|---|" + "---|" * len(olcutler))
    for (tur, yontem), alt in gu.groupby(["tur", "yontem"], sort=False):
        a = alt.set_index("olcut")
        hucre = [f"{_sayi(a.loc[k, 'ortalama'])} [{_sayi(a.loc[k, 'gu_alt'])}, {_sayi(a.loc[k, 'gu_ust'])}]"
                 for k in olcutler]
        s.append(f"| {tur} | {yontem} | {int(a['n'].max())} | " + " | ".join(hucre) + " |")
    if not kars.empty:
        s += ["", f"## Referansa ({referans}) göre eşleştirilmiş karşılaştırma", "",
              "Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; "
              "p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. "
              "Sonuç sütunundaki yön medyan farka göredir.", "",
              "| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for _, r in kars.iterrows():
            baslik, buyuk_iyi = OLCUTLER[r["olcut"]]
            if r["n"] < EN_AZ_N:
                sonuc = f"yetersiz örnek (n < {EN_AZ_N})"
            elif np.isnan(r["p_holm"]):
                sonuc = "test edilemedi"
            elif not r["anlamli"] or r["medyan_fark"] == 0:
                sonuc = "anlamlı fark yok"
            else:
                iyi = (r["medyan_fark"] > 0) == buyuk_iyi
                sonuc = "anlamlı, daha iyi" if iyi else "anlamlı, daha kötü"
            s.append(f"| {r['tur']} | {r['yontem']} | {baslik} | {int(r['n'])} | {_sayi(r['ortalama_fark'])} "
                     f"[{_sayi(r['gu_alt'])}, {_sayi(r['gu_ust'])}] | {_sayi(r['medyan_fark'])} | "
                     f"{_p(r['p_wilcoxon'])} | {_p(r['p_holm'])} | "
                     f"{_sayi(r['d_z'], 2)} | {sonuc} |")
    if not saglik.empty:
        s += ["", "## PPO eğitim tohumu sağlamlığı (net kazanç, TL)", "",
              "| Tür | Yöntem | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |",
              "|---|---|---|---|---|---|---|"]
        for _, r in saglik.iterrows():
            s.append(f"| {r['tur']} | {r['yontem']} | {int(r['egitim_tohumu'])} | {_sayi(r['ortalama'])} | {_sayi(r['en_kotu'])} | "
                     f"{_sayi(r['en_iyi'])} | {_sayi(r['std'])} |")
    return "\n".join(s)


def dagilim_grafigi(sen: pd.DataFrame, olcut: str, yol: Path) -> None:
    turler = list(dict.fromkeys(sen["tur"]))
    fig, eksenler = plt.subplots(1, len(turler), figsize=(4.6 * len(turler), 4), squeeze=False)
    for ax, tur in zip(eksenler[0], turler):
        alt = sen[sen["tur"] == tur]
        yontemler = list(dict.fromkeys(alt["yontem"]))
        veri = [alt[alt["yontem"] == y][olcut].dropna().to_numpy() for y in yontemler]
        ax.boxplot(veri, showmeans=True)
        ax.set_xticks(range(1, len(yontemler) + 1), yontemler, rotation=20, fontsize=8)
        ax.set_title(tur)
    eksenler[0][0].set_ylabel(OLCUTLER[olcut][0])
    fig.suptitle(f"{OLCUTLER[olcut][0]} — test senaryolarına göre dağılım")
    fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


def hasat_yasi_grafigi(sonuclar: pd.DataFrame, yol: Path) -> None:
    """Her tür için yöntemlerin hasat yaptığı meyve yaşları; gri bant doğru hasat penceresidir."""
    if "hasat_yaslari" not in sonuclar.columns:
        return
    import yaml
    with open("config.yaml", encoding="utf-8") as f:
        ayarlar = yaml.safe_load(f)
    w = (ayarlar.get("analiz") or {}).get("hasat_pencere_gun", 1.0)
    turler = list(dict.fromkeys(sonuclar["tur"]))
    fig, eksenler = plt.subplots(1, len(turler), figsize=(4.8 * len(turler), 3.8), squeeze=False)
    for ax, tur in zip(eksenler[0], turler):
        opt = ayarlar["turler"][tur]["biyoloji"]["hasat_opt_yas_gun"]
        ax.axvspan(opt - w, opt + w, color="0.85", label="doğru pencere")
        alt = sonuclar[sonuclar["tur"] == tur]
        for yontem, g in alt.groupby("yontem", sort=False):
            yaslar = [float(y) for s in g["hasat_yaslari"].dropna().astype(str) for y in s.split(";") if y and y != "nan"]
            if yaslar:
                ax.hist(yaslar, bins=np.arange(0, ayarlar["turler"][tur]["biyoloji"]["curume_yas_gun"] + 0.5, 1 / 3),
                        histtype="step", lw=1.5, density=True, label=yontem)
        ax.set_title(tur); ax.set_xlabel("Hasat edilen meyvenin yaşı (gün)")
    eksenler[0][0].set_ylabel("Yoğunluk"); eksenler[0][0].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(yol, dpi=130); plt.close(fig)


def dosya_eki(referans: str) -> str:
    """Varsayılan referansta ek yok; diğerlerinde "_<referans>" (ör. istatistik_ayarlanmis_kural.md)."""
    return "" if referans == "sabit_recete" else f"_{referans}"


def calistir(cikti_adi: str, referans: str) -> None:
    klasor = Path(os.environ.get("MANTAR_RUNS_DIR", "runs")) / cikti_adi
    sonuclar = pd.read_csv(klasor / "sonuclar.csv")
    sen, gu, kars = analiz_et(sonuclar, referans)
    saglik = ppo_tohum_sagligi(sonuclar)
    ek = dosya_eki(referans)
    gu.to_csv(klasor / "istatistik_gu.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    kars.to_csv(klasor / f"istatistik_karsilastirma{ek}.csv", index=False, encoding="utf-8-sig",
                float_format="%.5f")
    tablo = markdown(gu, kars, saglik, referans)
    (klasor / f"istatistik{ek}.md").write_text(tablo + "\n", encoding="utf-8")
    for k in ["net_kazanc_tl", "kwh_kg"]:
        dagilim_grafigi(sen, k, klasor / f"dagilim_{k}.png")
    hasat_yasi_grafigi(sonuclar, klasor / "hasat_yaslari.png")
    print(tablo)
    print("\nKayıtlar:", klasor)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Yöntemlerin istatistiksel karşılaştırması")
    ap.add_argument("--cikti", default="degerlendirme_genis", help="runs/ altındaki değerlendirme klasörü")
    ap.add_argument("--referans", default="sabit_recete", help="karşılaştırmada referans yöntem")
    a = ap.parse_args()
    calistir(a.cikti, a.referans)
