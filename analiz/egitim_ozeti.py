"""PPO eğitim kayıplarının özeti (9. hafta: Loss ölçümü).

    python -m analiz.egitim_ozeti

runs/ppo/<tür>/<tohum>/progress.csv dosyalarını okur (egit.py yazar) ve bütün tür ve tohumları tek
grafikte gösterir. Tabloda her ölçütün eğitimin son %10'undaki ortalaması verilir.

Okuma kılavuzu
    Bölüm ödülü (ep_rew_mean)    yükseliyorsa ajan öğreniyor; düzleşmesi yakınsamaya işaret eder
    Değer kaybı (value_loss)     critic'in getiri tahmin hatası; düşmesi beklenir
    Politika kaybı               PPO'da küçük ve gürültülüdür; tek başına başarı ölçütü değildir
    Entropi kaybı                eylem dağılımının genişliği (eksi entropi); sıfıra yaklaşması keşfin azaldığını gösterir
    Açıklanan varyans            1'e yakınsa critic getirileri iyi açıklıyor; 0 ya da eksi ise açıklamıyor
    Yaklaşık KL                  güncellemenin büyüklüğü; çok büyürse eğitim kararsızdır (≈0,02 üstü dikkat)

Çıktılar: runs/egitim_ozeti/kayiplar.png, egitim_ozeti.csv, egitim_ozeti.md
"""

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

PANELLER = {
    "rollout/ep_rew_mean": "Bölüm ödülü (ortalama)",
    "train/value_loss": "Değer kaybı",
    "train/policy_gradient_loss": "Politika kaybı",
    "train/entropy_loss": "Entropi kaybı",
    "train/explained_variance": "Açıklanan varyans",
    "train/approx_kl": "Yaklaşık KL",
}
TUR_RENK = {"istiridye": "#1F77B4", "shiitake": "#8C564B", "aslan_yelesi": "#FF7F0E"}


def oku(kayit_kok: Path, klasor: str = "ppo") -> pd.DataFrame:
    parcalar = []
    for yol in sorted((kayit_kok / klasor).glob("*/*/progress.csv")):
        df = pd.read_csv(yol)
        df["tur"], df["tohum"] = yol.parent.parent.name, int(yol.parent.name)
        parcalar.append(df)
    return pd.concat(parcalar, ignore_index=True) if parcalar else pd.DataFrame()


def calistir(klasor: str = "ppo") -> pd.DataFrame:
    """klasor: ppo (9. hafta, eşikleme), ppo_ayrik ya da ppo_iklim (10. hafta)."""
    kayit_kok = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    df = oku(kayit_kok, klasor)
    if df.empty:
        print(f"runs/{klasor} altında progress.csv yok. Önce: python egit.py --tur istiridye --tohum 0")
        return df
    cikti = kayit_kok / ("egitim_ozeti" if klasor == "ppo" else f"egitim_ozeti_{klasor}")
    cikti.mkdir(parents=True, exist_ok=True)

    fig, eksenler = plt.subplots(2, 3, figsize=(14, 7))
    for ax, (k, baslik) in zip(eksenler.flat, PANELLER.items()):
        for (tur, tohum), alt in df.groupby(["tur", "tohum"]):
            alt = alt[["time/total_timesteps", k]].dropna()
            ax.plot(alt["time/total_timesteps"], alt[k], color=TUR_RENK.get(tur), alpha=0.8, lw=1,
                    label=tur if tohum == df[df["tur"] == tur]["tohum"].min() else None)
        ax.set_title(baslik, fontsize=10); ax.set_xlabel("Eğitim adımı", fontsize=8); ax.tick_params(labelsize=8)
    eksenler.flat[0].legend(fontsize=8)
    fig.suptitle(f"{klasor} eğitimi: ödül ve kayıplar (her çizgi bir eğitim tohumu)")
    fig.tight_layout(); fig.savefig(cikti / "kayiplar.png", dpi=130); plt.close(fig)

    satirlar = []
    for (tur, tohum), alt in df.groupby(["tur", "tohum"], sort=False):
        son = alt[alt["time/total_timesteps"] >= 0.9 * alt["time/total_timesteps"].max()]
        satirlar.append({"tur": tur, "tohum": tohum, "adim": int(alt["time/total_timesteps"].max()),
                         **{k.split("/")[1]: float(son[k].mean()) for k in PANELLER if k in son}})
    ozet = pd.DataFrame(satirlar)
    ozet.to_csv(cikti / "egitim_ozeti.csv", index=False, encoding="utf-8-sig", float_format="%.5f")
    md = ["| Tür | Tohum | Adım | " + " | ".join(PANELLER.values()) + " |", "|---|---|---|" + "---|" * len(PANELLER)]
    for _, r in ozet.iterrows():
        md.append(f"| {r['tur']} | {r['tohum']} | {r['adim']} | "
                  + " | ".join(f"{r[k.split('/')[1]]:.3g}" for k in PANELLER) + " |")
    md.append("\nDeğerler eğitimin son %10'undaki ortalamadır.")
    (cikti / "egitim_ozeti.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print("\nKayıtlar:", cikti)
    return ozet


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="PPO eğitim özeti")
    ap.add_argument("--yontem", default="ppo", choices=["ppo", "ppo_ayrik", "ppo_iklim", "ppo_iklim_uzun"])
    calistir(ap.parse_args().yontem)
