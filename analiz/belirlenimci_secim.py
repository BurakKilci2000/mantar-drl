"""PPO değerlendirmesinde eylemin örneklenip örneklenmeyeceğini doğrulama tohumlarında seçer (10. hafta).

Önce (proje kök klasöründen):
    python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_belirlenimci \
        --yontemler ppo_ayrik ppo_iklim ppo_ayrik_belirlenimci ppo_iklim_belirlenimci
Sonra:
    python -m analiz.belirlenimci_secim

Kural (sonuçlar görülmeden önce yazıldı): her PPO türü ve mantar türü için doğrulama tohumlarındaki
ortalama ekonomik katkısı yüksek olan biçim seçilir; eşitlikte örneklemeli (varsayılan) kalır.
Test senaryoları (seeds_genis.txt) bu seçimde kullanılmaz.
Çıktı: runs/<cikti>/secim.md
"""

import argparse
import os
from pathlib import Path

import pandas as pd

EK = "_belirlenimci"


def sec(df: pd.DataFrame) -> pd.DataFrame:
    satirlar = []
    for (tur, yontem), g in df[df["yontem"].str.endswith(EK)].groupby(["tur", "yontem"], sort=False):
        temel = yontem[: -len(EK)]
        o = df[(df["tur"] == tur) & (df["yontem"] == temel)]
        if o.empty:
            continue
        # aynı model ve aynı senaryo çiftleri: eğitim tohumu × doğrulama tohumu
        e = o.merge(g, on=["egitim_tohumu", "test_tohumu"], suffixes=("_o", "_b"))
        fark = e["net_kazanc_tl_b"] - e["net_kazanc_tl_o"]
        satirlar.append({
            "tur": tur, "yontem": temel,
            "orneklemeli": o["net_kazanc_tl"].mean(), "belirlenimci": g["net_kazanc_tl"].mean(),
            "fark_ort": fark.mean(), "belirlenimci_iyi_cift": int((fark > 0).sum()), "cift": len(fark),
            "hasatsiz_belirlenimci": int(g["hasatsiz"].sum()),
            "secim": "belirlenimci" if g["net_kazanc_tl"].mean() > o["net_kazanc_tl"].mean() else "orneklemeli",
        })
    return pd.DataFrame(satirlar)


def markdown(s: pd.DataFrame) -> str:
    satir = ["| Tür | Yöntem | Örneklemeli | Belirlenimci | Fark | Belirlenimcinin iyi olduğu çift | "
             "Hasatsız bölüm (belirlenimci) | Seçim |", "|---|---|---|---|---|---|---|---|"]
    for _, r in s.iterrows():
        satir.append(f"| {r['tur']} | {r['yontem']} | {r['orneklemeli']:.0f} | {r['belirlenimci']:.0f} | "
                     f"{r['fark_ort']:+.0f} | {r['belirlenimci_iyi_cift']}/{r['cift']} | "
                     f"{r['hasatsiz_belirlenimci']} | {r['secim']} |")
    satir.append("\nEkonomik katkı TL/döngü, doğrulama tohumları (eğitim tohumu × doğrulama tohumu ortalaması). "
                 "Seçim kuralı: ortalaması yüksek olan; eşitlikte örneklemeli.")
    return "\n".join(satir)


def calistir(cikti: str = "dogrulama_belirlenimci") -> pd.DataFrame:
    klasor = Path(os.environ.get("MANTAR_RUNS_DIR", "runs")) / cikti
    s = sec(pd.read_csv(klasor / "sonuclar.csv"))
    metin = markdown(s)
    (klasor / "secim.md").write_text(metin + "\n", encoding="utf-8")
    print(metin)
    return s


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Örneklemeli / belirlenimci PPO seçimi (doğrulama tohumları)")
    ap.add_argument("--cikti", default="dogrulama_belirlenimci")
    calistir(ap.parse_args().cikti)
