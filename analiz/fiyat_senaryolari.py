"""Fiyat senaryoları (10. hafta): enerji ve su giderleri sonrası ekonomik katkı.

Girdi: degerlendir.py'nin ürettiği runs/<cikti>/sonuclar.csv ve config.yaml → ekonomi.fiyat_senaryolari
    python -m analiz.fiyat_senaryolari --cikti degerlendirme_genis

Yöntem
    Her bölüm için ekonomik katkı yeniden hesaplanır; yeniden eğitim ya da simülasyon gerekmez:
        katkı = pazarlanabilir kg × mantar fiyatı − enerji (kWh) × elektrik fiyatı − su (L) × su fiyatı
        pazarlanabilir kg = hasat_kg × ortalama_kalite (ortamdaki hasat_deger_kg)
    Eğitim ve kural ayarı config.yaml → ekonomi.mantar_tl_kg fiyatıyla yapılır. Bu fiyattaki senaryo,
    sonuclar.csv'deki net_kazanc_tl ile aynı çıkmalıdır; çıkmazsa betik hata verir (iç tutarlılık denetimi).
    Her senaryoda yöntemler referansa göre analiz.istatistik ile aynı yöntemle karşılaştırılır
    (eşleştirilmiş fark, bootstrap güven aralığı, Wilcoxon, Holm).
    Sınırlılık: politikalar yalnız eğitim fiyatına göre öğrenir; diğer senaryolarda aynı kararlar
    farklı fiyatla değerlendirilir.

Çıktılar (runs/<cikti>/):
    fiyat_senaryolari.csv   tür × yöntem × senaryo ortalama katkı ve referansa göre fark
    fiyat_senaryolari.md    rapora konacak tablo
"""

import argparse
import os
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from analiz.istatistik import analiz_et

SUTUN = "net_kazanc_tl"   # istatistik modülünün bildiği sütun adı; burada senaryo katkısıyla doldurulur


def ekonomik_katki(sonuclar: pd.DataFrame, mantar_tl_kg: float, ekonomi: dict) -> pd.Series:
    pazarlanabilir_kg = sonuclar["hasat_kg"] * sonuclar["ortalama_kalite"]
    return (pazarlanabilir_kg * mantar_tl_kg
            - sonuclar["enerji_kwh"] * ekonomi["elektrik_tl_kwh"]
            - sonuclar["su_l"] * ekonomi["su_tl_litre"])


def tutarlilik_denetimi(sonuclar: pd.DataFrame, ekonomi: dict) -> float:
    """Eğitim fiyatıyla yeniden hesaplanan katkı, ortamın adım adım topladığı net kazançla aynı olmalı."""
    yeniden = ekonomik_katki(sonuclar, ekonomi["mantar_tl_kg"], ekonomi)
    fark = float(np.max(np.abs(yeniden - sonuclar[SUTUN]))) if len(sonuclar) else 0.0
    if fark > 0.01:
        raise ValueError(f"Yeniden hesaplanan katkı net kazançla uyuşmuyor (en büyük fark {fark:.4f} TL). "
                         "sonuclar.csv config.yaml'daki mantar_tl_kg ile mi üretildi?")
    return fark


def hesapla(sonuclar: pd.DataFrame, ekonomi: dict, referans: str) -> pd.DataFrame:
    satirlar = []
    for ad, fiyat in ekonomi["fiyat_senaryolari"].items():
        df = sonuclar.copy()
        df[SUTUN] = ekonomik_katki(sonuclar, fiyat, ekonomi)
        _, gu, kars = analiz_et(df, referans)
        gu = gu[gu["olcut"] == SUTUN]
        kars = kars[kars["olcut"] == SUTUN] if not kars.empty else kars
        for _, g in gu.iterrows():
            satir = {"senaryo": ad, "mantar_tl_kg": fiyat, "tur": g["tur"], "yontem": g["yontem"],
                     "katki_ortalama": g["ortalama"], "katki_gu_alt": g["gu_alt"], "katki_gu_ust": g["gu_ust"]}
            k = kars[(kars["tur"] == g["tur"]) & (kars["yontem"] == g["yontem"])] if not kars.empty else kars
            if len(k):
                k = k.iloc[0]
                satir.update({"fark": k["ortalama_fark"], "fark_gu_alt": k["gu_alt"], "fark_gu_ust": k["gu_ust"],
                              "n": k["n"], "p_holm": k["p_holm"]})
            satirlar.append(satir)
    return pd.DataFrame(satirlar)


def _tl(x) -> str:
    return "–" if pd.isna(x) else f"{x:,.0f}".replace(",", ".")


def markdown(tablo: pd.DataFrame, referans: str, ekonomi: dict) -> str:
    fiyatlar = ", ".join(f"{a} {v:g} TL/kg" for a, v in ekonomi["fiyat_senaryolari"].items())
    satirlar = [f"## Fiyat senaryoları: enerji ve su giderleri sonrası ekonomik katkı (TL/döngü)", "",
                f"Senaryolar: {fiyatlar}. Elektrik {ekonomi['elektrik_tl_kwh']:g} TL/kWh, "
                f"su {ekonomi['su_tl_litre']:g} TL/L. Politikalar {ekonomi['mantar_tl_kg']:g} TL/kg ile eğitildi.",
                f"Fark: aynı test senaryosunda yöntem − {referans}; [%95 GA]; p: Holm düzeltmeli Wilcoxon.", ""]
    for tur, alt in tablo.groupby("tur", sort=False):
        satirlar += [f"### {tur}", "", "| Yöntem | Senaryo | Katkı | Fark | %95 GA | p (Holm) |",
                     "|---|---|---:|---:|---|---:|"]
        for _, r in alt.iterrows():
            ga = "–" if pd.isna(r.get("fark_gu_alt")) else f"{_tl(r['fark_gu_alt'])} … {_tl(r['fark_gu_ust'])}"
            p = "–" if pd.isna(r.get("p_holm")) else (f"{r['p_holm']:.3g}" if r.get("n", 0) >= 6 else "yetersiz örnek")
            satirlar.append(f"| {r['yontem']} | {r['senaryo']} | {_tl(r['katki_ortalama'])} | {_tl(r.get('fark'))} | {ga} | {p} |")
        isaret = (alt.dropna(subset=["fark"]).groupby("yontem")["fark"]
                  .apply(lambda s: (s > 0).any() and (s < 0).any()))
        degisen = [y for y, v in isaret.items() if v]
        satirlar += ["", "Farkın işareti senaryoya göre değişen yöntemler: " + (", ".join(degisen) if degisen else "yok"), ""]
    return "\n".join(satirlar)


def calistir(cikti_adi: str, referans: str) -> pd.DataFrame:
    with open("config.yaml", encoding="utf-8") as f:
        ekonomi = yaml.safe_load(f)["ekonomi"]
    klasor = Path(os.environ.get("MANTAR_RUNS_DIR", "runs")) / cikti_adi
    sonuclar = pd.read_csv(klasor / "sonuclar.csv")
    fark = tutarlilik_denetimi(sonuclar, ekonomi)
    tablo = hesapla(sonuclar, ekonomi, referans)
    tablo.to_csv(klasor / "fiyat_senaryolari.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    metin = markdown(tablo, referans, ekonomi)
    (klasor / "fiyat_senaryolari.md").write_text(metin + "\n", encoding="utf-8")
    print(metin)
    print(f"\nTutarlılık denetimi: en büyük fark {fark:.6f} TL")
    print("Kayıtlar:", klasor)
    return tablo


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Fiyat senaryolarında ekonomik katkı")
    ap.add_argument("--cikti", default="degerlendirme_genis", help="runs/ altındaki değerlendirme klasörü")
    ap.add_argument("--referans", default="sabit_recete", help="karşılaştırmada referans yöntem")
    a = ap.parse_args()
    calistir(a.cikti, a.referans)
