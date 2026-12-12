"""Duyarlılık analizi (10. hafta): CO2 varsayımları değişirse AS3'ün cevabı değişir mi?

Eğitilmiş politikalar ve ayarlanmış kuralın parametreleri olduğu gibi kalır; yalnız ortamın biyolojisi
değiştirilir ve aynı test senaryolarında yeniden değerlendirilir. Temel config.yaml değişmez.

Senaryolar (dayanaklar: Tez_Calisma_Notlari.md 12.14):
    co2_hafif         büyümede CO2 cezası düzleşen eğri: 2 × iyi_maks'ta −%25, ≥ 3 × iyi_maks'ta −%35
    co2_sert          aynı eğri: −%50 ve −%60      (Won vd. 2010; Kinugawa vd. 1994)
    taslak_won        taslak evresi 1.000 ppm üstünde uzar: 2.000 ppm'de +%50, en çok +%100   (Won vd. 2010)
    taslak_chi        taslak evresi 800 ppm üstünde hızla uzar: 1.000 ppm'de +%80, en çok +%100 (Chi vd. 2009)
    shiitake_2000     shiitake meyvelenmesinde biyolojinin CO2 sınırı 1.000 → 2.000 ppm
    shiitake_3000     aynı, 3.000 ppm (Kashino vd. 2016'daki üretim koşulu: ≤ 3.000 ppm)
    ppo_aleyhine      co2_sert + taslak_chi   (PPO'nun taslak evresindeki tasarrufu en çok cezalanır)
    ppo_lehine        co2_hafif + shiitake_3000 (büyümede yüksek CO2 en az cezalanır)
    istiridye_1000    istiridye meyvelenmesinde biyolojinin CO2 sınırı 3.000 → 1.000 ppm (Won vd. 2010'da en iyi
                      1.000 ppm; Kinugawa vd. 1994'te 3.000 ppm verimi %26–36 düşürüyor). co2_hafif/co2_sert
                      eğrileri sınırın katlarıyla tanımlı olduğu için istiridyede 6.000 ppm'den önce etki etmez;
                      bu senaryo literatürdeki mutlak düzeyleri istiridyeye uygular.
    istiridye_1000_taslak_won   istiridye_1000 + taslak_won
    istiridye_jang    istiridye büyüme çarpanı doğrudan Jang vd. 2003 Tablo 2'den (göreli verim, aralar doğrusal).
                      Temel modelin 3.000 ppm sınırı aynı makalenin özetinden alınmıştı; tablo ise verimin
                      300 ppm'den itibaren düştüğünü gösteriyor. Kaynağa en sadık senaryo budur.
    istiridye_jang_taslak_won   istiridye_jang + taslak_won
Kurallar shiitake ve istiridye sınır senaryolarında da CO2 ayar noktasını eski sınırdan (co2_iyi_maks_ppm) hesaplar;
yani hiçbir yöntem yeni bilgiye göre yeniden ayarlanmaz.

Çalıştırma (proje kök klasöründen):
    python -m analiz.duyarlilik                               # bütün senaryolar, üç tür (≈ 10 dk/senaryo)
    python -m analiz.duyarlilik --senaryolar taslak_won taslak_chi --turler istiridye
    python -m analiz.duyarlilik --yalniz-ozet                 # değerlendirme yapmadan özeti yeniden yaz
Çıktılar: runs/duyarlilik/<senaryo>/ (degerlendir.py çıktıları), runs/duyarlilik/ozet.md, ozet.csv
"""

import argparse
import copy
import os
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

import degerlendir
from analiz.istatistik import analiz_et
from mantar_ortami.ortam import TURLER

YONTEMLER = ["sabit_recete", "ayarlanmis_kural", "ppo_iklim_belirlenimci", "ppo_ayrik_belirlenimci"]
REFERANS = "ayarlanmis_kural"

_CO2_HAFIF = {"co2_buyume": {"egri": "duzlesen", "kayip_2kat": 0.25, "kayip_3kat": 0.35}}
_CO2_SERT = {"co2_buyume": {"egri": "duzlesen", "kayip_2kat": 0.50, "kayip_3kat": 0.60}}
_TASLAK_WON = {"co2_buyume": {"taslak_gecikmesi": {"acik": True, "esik_ppm": 1000.0, "egim_1000ppm": 0.5,
                                                    "maks_uzama": 1.0}}}
_TASLAK_CHI = {"co2_buyume": {"taslak_gecikmesi": {"acik": True, "esik_ppm": 800.0, "egim_1000ppm": 4.0,
                                                    "maks_uzama": 1.0}}}


def _tur_siniri(tur: str, ppm: float) -> dict:
    return {"turler": {tur: {"meyvelenme": {"co2_biyoloji_iyi_maks_ppm": ppm}}}}


# Jang vd. 2003 [14], Tablo 2 (s. 147): P. ostreatus, taslak oluşumundan hemen sonra sürekli CO2;
# verim 289 / 251 / 201 / 53 g/şişe (300 / 1.000 / 3.000 / 5.000 ppm). Göreli verim büyüme çarpanı olarak
# kullanılır (yaklaşım: verim kaybı büyüme hızı kaybına eşit sayılır); aralar doğrusal, uçlar sabit.
_ISTIRIDYE_JANG = {"turler": {"istiridye": {"meyvelenme": {"co2_buyume_tablosu": [
    [300.0, 1.0], [1000.0, 251 / 289], [3000.0, 201 / 289], [5000.0, 53 / 289]]}}}}


def _shiitake(ppm: float) -> dict:
    return _tur_siniri("shiitake", ppm)


def birlestir(taban: dict, ek: dict) -> dict:
    """İç içe sözlükleri birleştirir; taban değişmez."""
    sonuc = copy.deepcopy(taban)
    for k, v in ek.items():
        if isinstance(v, dict) and isinstance(sonuc.get(k), dict):
            sonuc[k] = birlestir(sonuc[k], v)
        else:
            sonuc[k] = copy.deepcopy(v)
    return sonuc


SENARYOLAR = {
    "co2_hafif": _CO2_HAFIF,
    "co2_sert": _CO2_SERT,
    "taslak_won": _TASLAK_WON,
    "taslak_chi": _TASLAK_CHI,
    "shiitake_2000": _shiitake(2000.0),
    "shiitake_3000": _shiitake(3000.0),
    "ppo_aleyhine": birlestir(_CO2_SERT, _TASLAK_CHI),
    "ppo_lehine": birlestir(_CO2_HAFIF, _shiitake(3000.0)),
    "istiridye_1000": _tur_siniri("istiridye", 1000.0),
    "istiridye_1000_taslak_won": birlestir(_tur_siniri("istiridye", 1000.0), _TASLAK_WON),
    "istiridye_jang": _ISTIRIDYE_JANG,
    "istiridye_jang_taslak_won": birlestir(_ISTIRIDYE_JANG, _TASLAK_WON),
}


def senaryo_ayarlari(taban: dict, ad: str) -> dict:
    return birlestir(taban, SENARYOLAR[ad])


def karsilastir(sonuclar: pd.DataFrame, senaryo: str) -> pd.DataFrame:
    """Ekonomik katkı ve hasat için ayarlanmış kurala göre eşleştirilmiş farklar."""
    _, gu, kars = analiz_et(sonuclar, REFERANS)
    ort = gu[gu["olcut"] == "net_kazanc_tl"][["tur", "yontem", "ortalama"]].rename(columns={"ortalama": "katki"})
    k = kars[kars["olcut"].isin(["net_kazanc_tl", "hasat_kg"])]
    k = k.pivot_table(index=["tur", "yontem"], columns="olcut",
                      values=["ortalama_fark", "gu_alt", "gu_ust", "p_holm"], aggfunc="first")
    k.columns = [f"{a}_{b}" for a, b in k.columns]
    tablo = ort.merge(k.reset_index(), on=["tur", "yontem"], how="left")
    tablo.insert(0, "senaryo", senaryo)
    return tablo


def _sayi(x: float) -> str:
    return "–" if pd.isna(x) else f"{x:,.0f}".replace(",", ".")


def markdown(ozet: pd.DataFrame) -> str:
    satir = ["## Duyarlılık analizi: ayarlanmış kurala göre ekonomik katkı farkı (TL/döngü)", "",
             "Politikalar ve kural parametreleri yeniden eğitilmedi/ayarlanmadı; yalnız ortamın CO2 tepkisi değişti. "
             "Hücre: ortalama fark [%95 GA], p (Holm, aynı tür ve senaryodaki yöntemler); "
             "* anlamlı (p < 0,05). İlk sütun ayarlanmış kuralın katkısı.", ""]
    yontemler = [y for y in YONTEMLER if y != REFERANS and y in set(ozet["yontem"])]
    for tur in [t for t in TURLER if t in set(ozet["tur"])]:
        satir += [f"### {tur}", "",
                  "| Senaryo | Ayarlanmış kural | " + " | ".join(yontemler) + " |",
                  "|---|---:|" + "---|" * len(yontemler)]
        alt = ozet[ozet["tur"] == tur]
        for sen in dict.fromkeys(alt["senaryo"]):
            s = alt[alt["senaryo"] == sen].set_index("yontem")
            if REFERANS not in s.index:
                continue
            hucre = []
            for y in yontemler:
                if y not in s.index:
                    hucre.append("–")
                    continue
                r = s.loc[y]
                p = r.get("p_holm_net_kazanc_tl", np.nan)
                isaret = "*" if (not pd.isna(p) and p < 0.05) else ""
                hucre.append(f"{_sayi(r['ortalama_fark_net_kazanc_tl'])} [{_sayi(r['gu_alt_net_kazanc_tl'])}, "
                             f"{_sayi(r['gu_ust_net_kazanc_tl'])}]{isaret}")
            satir.append(f"| {sen} | {_sayi(s.loc[REFERANS, 'katki'])} | " + " | ".join(hucre) + " |")
        satir.append("")
    satir.append("Senaryo tanımları: analiz/duyarlilik.py; dayanaklar: Tez_Calisma_Notlari.md 12.14.")
    return "\n".join(satir)


def calistir(senaryolar, turler, tohum_dosyasi="seeds_genis.txt", temel_cikti="degerlendirme_genis_b",
             yontemler=None, yalniz_ozet=False) -> pd.DataFrame:
    yontemler = yontemler or YONTEMLER
    kok = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    with open("config.yaml", encoding="utf-8") as f:
        taban = yaml.safe_load(f)
    parcalar = []
    temel = kok / temel_cikti / "sonuclar.csv"
    if temel.exists():                                   # temel model: zaten var olan değerlendirme
        df = pd.read_csv(temel)
        df = df[df["yontem"].isin(yontemler) & df["tur"].isin(turler)]
        if not df.empty:
            parcalar.append(karsilastir(df, "temel"))
    for sen in senaryolar:
        klasor = f"duyarlilik/{sen}"
        if yalniz_ozet:
            yol = kok / klasor / "sonuclar.csv"
            if not yol.exists():
                print(f"  atlandı: {sen} (sonuç yok)")
                continue
            df = pd.read_csv(yol)
        else:
            print(f"\n=== {sen} ===")
            df = degerlendir.calistir(yontemler, turler, tohum_dosyasi, klasor, ayarlar=senaryo_ayarlari(taban, sen))
        parcalar.append(karsilastir(df, sen))
    ozet = pd.concat(parcalar, ignore_index=True)
    (kok / "duyarlilik").mkdir(parents=True, exist_ok=True)
    ozet.to_csv(kok / "duyarlilik" / "ozet.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    metin = markdown(ozet)
    (kok / "duyarlilik" / "ozet.md").write_text(metin + "\n", encoding="utf-8")
    print("\n" + metin)
    print("\nKayıtlar:", kok / "duyarlilik")
    return ozet


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="CO2 varsayımları için duyarlılık analizi")
    ap.add_argument("--senaryolar", nargs="+", default=list(SENARYOLAR), choices=list(SENARYOLAR))
    ap.add_argument("--turler", nargs="+", default=TURLER, choices=TURLER)
    ap.add_argument("--tohum-dosyasi", default="seeds_genis.txt")
    ap.add_argument("--temel-cikti", default="degerlendirme_genis_b",
                    help="temel modelin değerlendirmesi (özete 'temel' satırı olarak girer)")
    ap.add_argument("--yalniz-ozet", action="store_true", help="değerlendirme yapmadan kayıtlı sonuçlardan özet")
    a = ap.parse_args()
    calistir(a.senaryolar, a.turler, a.tohum_dosyasi, a.temel_cikti, yalniz_ozet=a.yalniz_ozet)
