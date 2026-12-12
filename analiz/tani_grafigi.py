"""Tek bir döngünün tanı grafiği (10. hafta): yöntemlerin ayar noktaları, oda iklimi ve biyokütlesi.

Amaç: PPO'nun uzun döngülü türlerde (aslan yelesi, shiitake) ayarlanmış kurala göre neden daha az hasat
ettiğini görmek. Aynı test tohumunda her yöntem bir kez çalıştırılır; senaryo (dış hava, suş kayması,
verimlilik) hepsinde aynıdır.

Çalıştırma (proje kök klasöründen):
    python -m analiz.tani_grafigi                                   # aslan yelesi, test tohumu 0
    python -m analiz.tani_grafigi --tur shiitake --tohum 3
    python -m analiz.tani_grafigi --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci

PPO yöntemlerinde --egitim-tohumu ile seçilen model kullanılır (varsayılan: en küçük tohum numarası).
Çıktılar (runs/tani/<tür>_<tohum>/):
    tani.png   ayar noktası ve oda iklimi (sıcaklık, nem, CO2), biyokütle ve hasatlar, birikimli katkı
    tani.csv   her karar adımı için bir satır
    tani.md    meyvelenme evrelerindeki ortalama ayar noktaları ve sonuç özeti
"""

import argparse
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

from degerlendir import politikalar  # noqa: E402
from mantar_ortami.ortam import TURLER, MantarOrtami  # noqa: E402

MEYVELENME = ("pin", "buyume", "dinlenme")


def bolum_kaydet(ortam, politika, tohum: int) -> pd.DataFrame:
    """Bir bölümü çalıştırır ve her karar adımını kaydeder."""
    politika.sifirla(tohum)
    gozlem, _ = ortam.reset(seed=tohum)
    satirlar, katki, bitti = [], 0.0, False
    while not bitti:
        eylem = politika.eylem_sec(gozlem)
        karar = np.asarray(eylem["karar"]).astype(int)
        gozlem, _, terminated, truncated, bilgi = ortam.step(eylem)
        g, a = bilgi["gozlem"], bilgi["ayar_noktalari"]
        katki += bilgi["odul_tl"]
        satirlar.append({
            "gun": ortam.saat / 24.0, "evre": bilgi["evre"],
            "ayar_sicaklik_c": a["sicaklik_c"], "ayar_bagil_nem": a["bagil_nem"], "ayar_co2_ppm": a["co2_ppm"],
            "oda_sicaklik_c": g["sicaklik_c"], "oda_bagil_nem": g["bagil_nem"], "oda_co2_ppm": g["co2_ppm"],
            "biyokutle_orani": g["biyokutle_orani"], "meyve_yas_gun": g["meyve_yas_gun"], "kalite": g["kalite"],
            "sok": int(karar[0]), "hasat": int(karar[1]),
            "enerji_kwh": bilgi["enerji_kwh"], "katki_tl": katki,
        })
        bitti = terminated or truncated
    df = pd.DataFrame(satirlar)
    df.attrs["ozet"] = bilgi["ozet"]
    return df


def ozet_tablosu(kayitlar: dict) -> str:
    satir = ["| Yöntem | Ayar sıcaklık (°C) | Oda sıcaklık (°C) | Ayar nem (%) | Oda nem (%) | Ayar CO₂ (ppm) | Oda CO₂ taslak (ppm) | Oda CO₂ büyüme (ppm) | "
             "Hasat (kg) | Kalite | Enerji (kWh) | Katkı (TL) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for ad, df in kayitlar.items():
        m = df[df["evre"].isin(MEYVELENME)]
        z = df.attrs["ozet"]
        satir.append(f"| {ad} | {m['ayar_sicaklik_c'].mean():.1f} | {m['oda_sicaklik_c'].mean():.1f} | "
                     f"{m['ayar_bagil_nem'].mean():.0f} | {m['oda_bagil_nem'].mean():.0f} | "
                     f"{m['ayar_co2_ppm'].mean():.0f} | {df.loc[df['evre'] == 'pin', 'oda_co2_ppm'].mean():.0f} | "
                     f"{df.loc[df['evre'] == 'buyume', 'oda_co2_ppm'].mean():.0f} | {z['hasat_kg']:.1f} | {z['ortalama_kalite']:.2f} | "
                     f"{z['enerji_kwh']:.0f} | {df['katki_tl'].iloc[-1]:.0f} |")
    satir.append("\nAyar ve oda değerleri meyvelenme evrelerinin (pin, büyüme, dinlenme) ortalamasıdır.")
    return "\n".join(satir)


def ciz(kayitlar: dict, meyve: dict, baslik: str, yol: Path) -> None:
    fig, eksen = plt.subplots(5, 1, figsize=(11, 13), sharex=True)
    renkler = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    paneller = [("sicaklik_c", "Sıcaklık (°C)", meyve.get("sicaklik_opt")),
                ("bagil_nem", "Bağıl nem (%)", meyve.get("nem_opt")),
                ("co2_ppm", "CO₂ (ppm)", None)]
    for ax, (k, ad, bant) in zip(eksen, paneller):
        if bant:
            ax.axhspan(bant[0], bant[1], color="0.9", zorder=0, label="meyvelenme optimumu")
        for i, (yontem, df) in enumerate(kayitlar.items()):
            r = renkler[i % len(renkler)]
            ax.plot(df["gun"], df[f"oda_{k}"], color=r, lw=1.0, label=f"{yontem} (oda)")
            ax.plot(df["gun"], df[f"ayar_{k}"], color=r, lw=0.8, ls="--", alpha=0.7, label=f"{yontem} (ayar)")
        if k == "co2_ppm" and meyve.get("co2_iyi_maks_ppm"):
            ax.axhline(meyve["co2_iyi_maks_ppm"], color="0.5", lw=0.8, ls=":")
        ax.set_ylabel(ad)
    eksen[0].legend(fontsize=7, ncol=3, loc="upper right")
    for i, (yontem, df) in enumerate(kayitlar.items()):
        r = renkler[i % len(renkler)]
        eksen[3].plot(df["gun"], df["biyokutle_orani"], color=r, lw=1.0, label=yontem)
        h = df[df["hasat"] == 1]
        eksen[3].scatter(h["gun"], np.full(len(h), -0.05 - 0.05 * i), color=r, marker="|", s=80)
        eksen[4].plot(df["gun"], df["katki_tl"], color=r, lw=1.2, label=yontem)
    eksen[3].set_ylabel("Biyokütle / kapasite")
    eksen[3].legend(fontsize=7)
    eksen[4].set_ylabel("Birikimli katkı (TL)")
    eksen[4].set_xlabel("Döngü günü")
    # evreler: ilk yöntemin evre geçişleri
    ilk = next(iter(kayitlar.values()))
    gecis = ilk[ilk["evre"] != ilk["evre"].shift()]
    for ax in eksen:
        for g in gecis["gun"].iloc[1:]:
            ax.axvline(g, color="0.8", lw=0.6, zorder=0)
    for _, r in gecis.iterrows():
        eksen[0].annotate(r["evre"], (r["gun"], 1.0), xycoords=("data", "axes fraction"),
                          fontsize=6, va="bottom", rotation=30)
    fig.suptitle(baslik + "\n(kesikli çizgi: ayar noktası, düz çizgi: oda; dikey çizgiler: "
                 f"{next(iter(kayitlar))} evre geçişleri; alt paneldeki çentikler: hasat kararları)", fontsize=9)
    fig.tight_layout()
    fig.savefig(yol, dpi=130)
    plt.close(fig)


def calistir(tur: str = "aslan_yelesi", tohum: int = 0, yontemler=None, egitim_tohumu=None) -> dict:
    yontemler = yontemler or ["ayarlanmis_kural", "ppo_iklim_belirlenimci"]
    with open("config.yaml", encoding="utf-8") as f:
        ayarlar = yaml.safe_load(f)
    kayit_kok = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    ortam = MantarOrtami(ayarlar, tur=tur)
    kayitlar = {}
    for yontem in yontemler:
        try:
            adaylar = list(politikalar(yontem, ortam, tur, kayit_kok))
        except FileNotFoundError as hata:
            print(f"  atlandı: {yontem} ({hata})")
            continue
        secilen = [p for e, p in adaylar if egitim_tohumu is None or e == egitim_tohumu]
        if not secilen:
            print(f"  atlandı: {yontem} (eğitim tohumu {egitim_tohumu} yok)")
            continue
        kayitlar[yontem] = bolum_kaydet(ortam, secilen[0], tohum)
    cikti = kayit_kok / "tani" / f"{tur}_{tohum}"
    cikti.mkdir(parents=True, exist_ok=True)
    pd.concat([df.assign(yontem=y) for y, df in kayitlar.items()]).to_csv(
        cikti / "tani.csv", index=False, encoding="utf-8-sig")
    meyve = ayarlar["turler"][tur]["meyvelenme"]
    ciz(kayitlar, meyve, f"{tur}, test tohumu {tohum}", cikti / "tani.png")
    tablo = ozet_tablosu(kayitlar)
    (cikti / "tani.md").write_text(tablo + "\n", encoding="utf-8")
    print(tablo)
    print("\nKayıtlar:", cikti)
    return kayitlar


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Tek döngünün tanı grafiği")
    ap.add_argument("--tur", default="aslan_yelesi", choices=TURLER)
    ap.add_argument("--tohum", type=int, default=0, help="test tohumu (senaryo)")
    ap.add_argument("--yontemler", nargs="+", default=["ayarlanmis_kural", "ppo_iklim_belirlenimci"])
    ap.add_argument("--egitim-tohumu", type=int, default=None, help="PPO modeli (varsayılan: ilk tohum)")
    a = ap.parse_args()
    calistir(a.tur, a.tohum, a.yontemler, a.egitim_tohumu)
