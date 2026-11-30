"""Gecikme ölçümü (9. hafta): karar verme, simülasyon adımı ve arayüz bölüm süreleri.

    python -m analiz.gecikme                    # bütün yöntemler, üç tür, CPU
    MANTAR_DEVICE=cuda python -m analiz.gecikme # PPO çıkarımı ekran kartında (varsa)

Her tür × yöntem için test tohumu 0'da bir bölüm çalıştırılır ve şunlar ölçülür:
    karar_ms_medyan, karar_ms_p95, karar_ms_maks   politika.eylem_sec süresi (bir karar)
    adim_ms_medyan                                 ortam.step süresi (4 saatlik karar adımı = 16 iç adım)
    bolum_s                                        bütün bölümün süresi (arayüzün bir döngüyü çizme süresi)
İlk 5 karar ısınma için ölçüme katılmaz (PyTorch ilk çağrıda yavaştır).

Gerçek sistemde karar aralığı 4 saattir (14 400 000 ms); karar süresi bunun yanında ihmal edilebilir.
Ölçüm, ileride kararın ESP32 ya da Raspberry Pi gibi küçük bir cihazda verilip verilemeyeceğine dair
ilk fikri verir.

Çıktılar: runs/gecikme/gecikme.csv, gecikme.md
"""

import argparse
import os
import platform
import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from mantar_ortami.ortam import TURLER, MantarOrtami

ISINMA = 5


def olc(ortam, politika, tohum: int = 0) -> dict:
    politika.sifirla(tohum)
    gozlem, _ = ortam.reset(seed=tohum)
    kararlar, adimlar, bitti = [], [], False
    t_bolum = time.perf_counter()
    while not bitti:
        t0 = time.perf_counter()
        eylem = politika.eylem_sec(gozlem)
        t1 = time.perf_counter()
        gozlem, _, terminated, truncated, _ = ortam.step(eylem)
        t2 = time.perf_counter()
        kararlar.append(t1 - t0)
        adimlar.append(t2 - t1)
        bitti = terminated or truncated
    bolum = time.perf_counter() - t_bolum
    k = np.array(kararlar[ISINMA:] or kararlar) * 1000.0
    a = np.array(adimlar) * 1000.0
    return {"karar_sayisi": len(kararlar),
            "karar_ms_medyan": float(np.median(k)), "karar_ms_p95": float(np.percentile(k, 95)),
            "karar_ms_maks": float(k.max()), "adim_ms_medyan": float(np.median(a)), "bolum_s": bolum}


def calistir(yontemler, turler) -> pd.DataFrame:
    from degerlendir import politikalar        # proje kökünden çalıştırılır
    with open("config.yaml", encoding="utf-8") as f:
        ayarlar = yaml.safe_load(f)
    kayit_kok = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    cihaz = os.environ.get("MANTAR_DEVICE", "cpu")
    satirlar = []
    for tur in turler:
        ortam = MantarOrtami(ayarlar, tur=tur)
        for yontem in yontemler:
            try:
                for egitim_tohumu, politika in politikalar(yontem, ortam, tur, kayit_kok):
                    if yontem == "ppo" and cihaz != "cpu":
                        politika.model.policy.to(cihaz)
                    satirlar.append({"tur": tur, "yontem": yontem, "cihaz": cihaz if yontem == "ppo" else "cpu",
                                     **olc(ortam, politika)})
                    break                         # her yöntemden bir model yeterli
            except FileNotFoundError as hata:
                print(f"  atlandı: {yontem} / {tur} ({hata})")
    df = pd.DataFrame(satirlar)
    cikti = kayit_kok / "gecikme"
    cikti.mkdir(parents=True, exist_ok=True)
    df.to_csv(cikti / "gecikme.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    md = ["| Tür | Yöntem | Cihaz | Karar sayısı | Karar (ms, medyan) | Karar (ms, %95) | Karar (ms, en çok) | "
          "Simülasyon adımı (ms, medyan) | Bölüm (s) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for _, r in df.iterrows():
        md.append(f"| {r['tur']} | {r['yontem']} | {r['cihaz']} | {r['karar_sayisi']} | {r['karar_ms_medyan']:.3f} | "
                  f"{r['karar_ms_p95']:.3f} | {r['karar_ms_maks']:.3f} | {r['adim_ms_medyan']:.3f} | {r['bolum_s']:.2f} |")
    md.append(f"\nÖlçüm ortamı: {platform.processor() or platform.machine()}, Python {platform.python_version()}, "
              f"{platform.system()}. Karar aralığı 4 saat = 14 400 000 ms.")
    (cikti / "gecikme.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print("\nKayıtlar:", cikti)
    return df


if __name__ == "__main__":
    from degerlendir import YONTEMLER
    ap = argparse.ArgumentParser(description="Karar ve simülasyon adımı gecikmesi")
    ap.add_argument("--yontemler", nargs="+", default=YONTEMLER, choices=YONTEMLER)
    ap.add_argument("--turler", nargs="+", default=TURLER, choices=TURLER)
    a = ap.parse_args()
    calistir(a.yontemler, a.turler)
