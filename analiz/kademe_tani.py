"""Kademe tanısı (13. hafta, Tablo 3.11): sabit reçete PPO'nun kademelerine yuvarlanırsa ne kadar kaybeder?

Soru: Shiitakede yalnız iklim PPO reçetenin gerisinde kaldı. Sorun 21 kademeli eylemin reçeteyi
ifade edememesi mi, yoksa öğrenme mi? Bunu ayırmak için sabit reçetenin ayar noktaları her adımda
PPO'nun kullandığı kademelere yuvarlanır (ajanlar/ayrik.py → kademe_degeri) ve doğrulama
senaryolarında çalıştırılır. Yuvarlanmış reçete reçeteye yakın katkı veriyorsa kademeler suçlu değildir.
41 kademe, daha ince bir ızgarayla karşılaştırma içindir (raporda kullanılmadı).

Çalıştırma (proje kök klasöründen):
    python -m analiz.kademe_tani
    python -m analiz.kademe_tani --kademeler 21 --tohum-dosyasi seeds_dogrulama.txt

Çıktılar (runs/kademe_tani/):
    sonuclar.csv   her tür × yöntem × senaryo için ekonomik katkı
    ozet.csv, ozet.md   tür × yöntem ortalaması (TL/döngü)
"""

import argparse
import os
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from ajanlar.ayrik import kademe_degeri
from degerlendir import bolum_calistir
from mantar_ortami.ortam import TURLER, MantarOrtami
from rakipler.sabit_recete import SabitRecete


class YuvarlanmisRecete(SabitRecete):
    """Sabit reçete; ölçeklenmiş ayar noktaları ([−1, 1]) en yakın kademeye yuvarlanır."""

    def __init__(self, ortam, kademe: int = 21):
        super().__init__(ortam)
        self.kademe = kademe
        self.ad = f"yuvarlanmis_recete_{kademe}"

    def eylem_sec(self, gozlem):
        eylem = super().eylem_sec(gozlem)
        i = np.rint((np.asarray(eylem["ayar"]) + 1.0) / 2.0 * (self.kademe - 1))   # [−1, 1] → 0 … kademe−1
        eylem["ayar"] = kademe_degeri(i, self.kademe)
        return eylem


def calistir(kademeler=(21, 41), turler=TURLER, tohum_dosyasi: str = "seeds_dogrulama.txt") -> pd.DataFrame:
    with open("config.yaml", encoding="utf-8") as f:
        ayarlar = yaml.safe_load(f)
    with open(tohum_dosyasi, encoding="utf-8") as f:
        tohumlar = [int(s) for s in f.read().split()]
    satirlar = []
    for tur in turler:
        ortam = MantarOrtami(ayarlar, tur=tur)
        politikalar = [("sabit_recete", SabitRecete(ortam))]
        politikalar += [(f"yuvarlanmis_recete_{k}", YuvarlanmisRecete(ortam, k)) for k in kademeler]
        for ad, politika in politikalar:
            for t in tohumlar:
                z = bolum_calistir(ortam, politika, t)
                satirlar.append({"tur": tur, "yontem": ad, "test_tohumu": t,
                                 "net_kazanc_tl": z["net_kazanc_tl"], "hasat_kg": z["hasat_kg"]})
    df = pd.DataFrame(satirlar)
    cikti = Path(os.environ.get("MANTAR_RUNS_DIR", "runs")) / "kademe_tani"
    cikti.mkdir(parents=True, exist_ok=True)
    df.to_csv(cikti / "sonuclar.csv", index=False, encoding="utf-8-sig")
    ozet = df.groupby(["tur", "yontem"], sort=False)[["net_kazanc_tl", "hasat_kg"]].mean().reset_index()
    ozet.to_csv(cikti / "ozet.csv", index=False, encoding="utf-8-sig", float_format="%.2f")
    satir = ["| Tür | Yöntem | Ekonomik katkı (TL/döngü) | Hasat (kg) |", "|---|---|---|---|"]
    for _, r in ozet.iterrows():
        satir.append(f"| {r['tur']} | {r['yontem']} | {r['net_kazanc_tl']:.0f} | {r['hasat_kg']:.1f} |")
    satir.append(f"\n{Path(tohum_dosyasi).name} senaryolarının ortalaması. Yuvarlanmış reçete: sabit reçetenin "
                 "ayar noktaları her adımda PPO'nun kademelerine yuvarlandı (şok ve hasat değişmedi).")
    metin = "\n".join(satir)
    (cikti / "ozet.md").write_text(metin + "\n", encoding="utf-8")
    print(metin)
    print("\nKayıtlar:", cikti)
    return ozet


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Sabit reçeteyi PPO'nun kademelerine yuvarlayarak çalıştırır")
    ap.add_argument("--kademeler", nargs="+", type=int, default=[21, 41])
    ap.add_argument("--turler", nargs="+", default=TURLER, choices=TURLER)
    ap.add_argument("--tohum-dosyasi", default="seeds_dogrulama.txt")
    a = ap.parse_args()
    calistir(a.kademeler, a.turler, a.tohum_dosyasi)
