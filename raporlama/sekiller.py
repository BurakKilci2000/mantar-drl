"""Rapordaki Şekil 3.1–3.6'yı kayıtlı sonuçlardan çizer (14. hafta).

Şekiller eğitim, değerlendirme ve analiz komutlarının yazdığı CSV dosyalarından çizilir; simülasyon ya da
eğitim çalıştırılmaz. Dosyalar önce runs/ altında, yoksa belgeler/sonuclar/ (sonuçlar) ve modeller/
(eğitim kayıtları) altında aranır. Şekil 2.1 bir akış şemasıdır, veriden çizilmez.

Çalıştırma (proje kök klasöründen):
    python -m raporlama.sekiller                    # bütün şekiller → runs/sekiller/
    python -m raporlama.sekiller --sekiller 3.3 3.6

Şekil → veri
    3.1  ppo_iklim ve ppo_ayrik /<tür>/<tohum>/progress.csv   rollout/ep_rew_mean (son 100 bölümün ortalama ödülü)
    3.2  ppo_iklim_uzun/shiitake ve ppo_iklim/shiitake /<tohum>/progress.csv
    3.3  degerlendirme_genis_b/istatistik_karsilastirma_ayarlanmis_kural.csv
    3.4  tani/istiridye_0/tani.csv
    3.5  tani/aslan_yelesi_0/tani.csv
    3.6  duyarlilik/ozet.csv (python -m analiz.duyarlilik --yalniz-ozet ile bütün senaryolardan yazılmış olmalı)
"""

import argparse
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

KOK = Path(__file__).resolve().parents[1]
TURLER = {"istiridye": "İstiridye", "shiitake": "Shiitake", "aslan_yelesi": "Aslan yelesi"}
TURUNCU, MAVI, GRI, SIYAH = "#F47230", "#257DE0", "#8A8A8A", "#191919"
CIZGI = "#BDBDBD"            # sıfır çizgisi ve evre geçişleri

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9, "legend.fontsize": 7,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#B0B0B0",
    "xtick.color": "#444444", "ytick.color": "#444444",
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.6,
})


def kayit_kok() -> Path:
    k = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    return k if k.is_absolute() else KOK / k


def bul(goreli: str) -> Path:
    """Sonuç dosyası: önce runs/, yoksa belgeler/sonuclar/."""
    for kok in (kayit_kok(), KOK / "belgeler" / "sonuclar"):
        if (kok / goreli).exists():
            return kok / goreli
    raise FileNotFoundError(f"{goreli} ne runs/ ne de belgeler/sonuclar/ altında var")


def egitim_kayitlari(yontem: str, tur: str) -> list[pd.DataFrame]:
    """Her eğitim tohumu için (adim, odul) tablosu; önce runs/, yoksa modeller/."""
    for kok in (kayit_kok(), KOK / "modeller"):
        yollar = sorted((kok / yontem / tur).glob("*/progress.csv"))
        if yollar:
            break
    else:
        raise FileNotFoundError(f"{yontem}/{tur} için progress.csv yok")
    sutunlar = {"time/total_timesteps": "adim", "rollout/ep_rew_mean": "odul"}
    return [pd.read_csv(y)[list(sutunlar)].dropna().rename(columns=sutunlar) for y in yollar]


def kaydet(fig, yol: Path) -> None:
    fig.savefig(yol, dpi=200, bbox_inches="tight")
    plt.close(fig)


def egriler(ax, yontem: str, tur: str, renk: str, etiket: str, cizgi: str = "-") -> None:
    for i, df in enumerate(egitim_kayitlari(yontem, tur)):
        ax.plot(df["adim"] / 1000, df["odul"], color=renk, lw=1, ls=cizgi, label=etiket if i == 0 else None)


def sekil_3_1(cikti: Path) -> None:
    """Eğitim boyunca bölüm ödülü (her çizgi bir eğitim tohumu)."""
    fig, eksenler = plt.subplots(1, 3, figsize=(6.3, 2.2))
    for ax, (tur, baslik) in zip(eksenler, TURLER.items()):
        egriler(ax, "ppo_iklim", tur, TURUNCU, "Yalnız iklim PPO")
        egriler(ax, "ppo_ayrik", tur, MAVI, "Ayrık PPO")
        ax.axhline(0, color=CIZGI, lw=0.8)
        ax.set_title(baslik)
        ax.set_xlabel("Eğitim adımı (bin)")
    eksenler[0].set_ylabel("Bölüm ödülü")
    eksenler[0].legend(loc="lower right", frameon=False)
    kaydet(fig, cikti / "sekil_3_1.png")


def sekil_3_2(cikti: Path) -> None:
    """Shiitakede yalnız iklim PPO'nun 600 bin adımlık eğitimi."""
    fig, ax = plt.subplots(figsize=(3.9, 2.2))
    egriler(ax, "ppo_iklim_uzun", "shiitake", TURUNCU, "600 bin adım")
    egriler(ax, "ppo_iklim", "shiitake", "black", "200 bin adım", "--")
    ax.axhline(0, color=CIZGI, lw=0.8)
    ax.set_xlabel("Eğitim adımı (bin)")
    ax.set_ylabel("Bölüm ödülü")
    ax.legend(loc="lower right", frameon=False)
    kaydet(fig, cikti / "sekil_3_2.png")


def fark_paneli(ax, satirlar: list[tuple], baslik: str) -> None:
    """satirlar: (etiket, ortalama, gu_alt, gu_ust, renk, ici_dolu); değerler TL. Yukarıdan aşağı sırayla çizilir."""
    n = len(satirlar)
    for j, (_, orta, alt, ust, renk, dolu) in enumerate(satirlar):
        if orta is None:
            continue
        ax.errorbar(orta / 1000, n - 1 - j, xerr=[[(orta - alt) / 1000], [(ust - orta) / 1000]], fmt="o",
                    color=renk, mfc=renk if dolu else "white", mew=1.4, ms=5, elinewidth=1.4)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_title(baslik)
    ax.set_xlabel("Fark (bin TL/döngü)")
    ax.grid(axis="y", visible=False)
    ax.set_yticks(range(n), [s[0] for s in satirlar][::-1])


SEKIL_3_3 = [  # (degerlendir.py yöntemi, etiket, renk, belirlenimci mi)
    ("sabit_recete", "Sabit reçete", GRI, False), ("kural_tabanli", "Kural tabanlı", GRI, False),
    ("ppo", "PPO, eşikleme", SIYAH, False), ("ppo_ayrik", "Ayrık PPO, örneklemeli", MAVI, False),
    ("ppo_iklim", "İklim PPO, örneklemeli", TURUNCU, False),
    ("ppo_ayrik_belirlenimci", "Ayrık PPO, belirlenimci", MAVI, True),
    ("ppo_iklim_belirlenimci", "İklim PPO, belirlenimci", TURUNCU, True),
]


def sekil_3_3(cikti: Path) -> None:
    """Ayarlanmış kurala göre ekonomik katkı farkı ve %95 GA (içi dolu: belirlenimci biçim)."""
    k = pd.read_csv(bul("degerlendirme_genis_b/istatistik_karsilastirma_ayarlanmis_kural.csv"))
    k = k[(k["olcut"] == "net_kazanc_tl") & (k["referans"] == "ayarlanmis_kural")]
    fig, eksenler = plt.subplots(1, 3, figsize=(6.3, 2.9), sharey=True)
    for ax, (tur, baslik) in zip(eksenler, TURLER.items()):
        satirlar = []
        for yontem, etiket, renk, dolu in SEKIL_3_3:
            r = k[(k["tur"] == tur) & (k["yontem"] == yontem)]
            orta, alt, ust = (r.iloc[0][["ortalama_fark", "gu_alt", "gu_ust"]] if len(r) else (None, None, None))
            satirlar.append((etiket, orta, alt, ust, renk, dolu))
        fark_paneli(ax, satirlar, baslik)
    kaydet(fig, cikti / "sekil_3_3.png")


SENARYOLAR = [  # analiz/duyarlilik.py senaryosu, etiket (istiridye_1000 senaryoları raporlanmadı, Bölüm 3.10)
    ("temel", "Temel model"), ("co2_hafif", "CO₂ büyüme eğrisi, hafif"), ("co2_sert", "CO₂ büyüme eğrisi, sert"),
    ("taslak_won", "Taslak gecikmesi (Won)"), ("taslak_chi", "Taslak gecikmesi (Chi)"),
    ("shiitake_2000", "Shiitake CO₂ sınırı 2.000 ppm"), ("shiitake_3000", "Shiitake CO₂ sınırı 3.000 ppm"),
    ("ppo_aleyhine", "PPO aleyhine birleşim"), ("ppo_lehine", "PPO lehine birleşim"),
    ("istiridye_jang", "İstiridye eğrisi Jang Tablo 2"), ("istiridye_jang_taslak_won", "Jang + taslak gecikmesi (Won)"),
]


def sekil_3_6(cikti: Path) -> None:
    """Duyarlılık senaryolarında yalnız iklim PPO'nun ayarlanmış kurala göre farkı (içi boş: p (Holm) ≥ 0,05)."""
    d = pd.read_csv(bul("duyarlilik/ozet.csv"))
    d = d[d["yontem"] == "ppo_iklim_belirlenimci"]
    fig, eksenler = plt.subplots(1, 3, figsize=(6.3, 3.0), sharey=True)
    for ax, (tur, baslik) in zip(eksenler, TURLER.items()):
        satirlar = []
        for senaryo, etiket in SENARYOLAR:
            r = d[(d["tur"] == tur) & (d["senaryo"] == senaryo)]
            if len(r):
                r = r.iloc[0]
                satirlar.append((etiket, r["ortalama_fark_net_kazanc_tl"], r["gu_alt_net_kazanc_tl"],
                                 r["gu_ust_net_kazanc_tl"], TURUNCU, bool(r["p_holm_net_kazanc_tl"] < 0.05)))
            else:
                satirlar.append((etiket, None, None, None, TURUNCU, False))
        fark_paneli(ax, satirlar, baslik)
    kaydet(fig, cikti / "sekil_3_6.png")


EVRE_ETIKETI = {"inkubasyon": "inkübasyon", "kahverengilesme": "kahverengileşme", "pin": "taslak",
                "buyume": "büyüme", "dinlenme": "dinlenme"}
TANI_YONTEMLERI = {"sabit_recete": ("Sabit reçete", GRI), "ayarlanmis_kural": ("Ayarlanmış kural", MAVI),
                   "ppo_iklim_belirlenimci": ("İklim PPO (belirlenimci)", TURUNCU)}


def evre_parcalari(df: pd.DataFrame) -> list[tuple[str, float, float]]:
    """Ardışık aynı evredeki adımlar → (evre, başlangıç günü, bitiş günü)."""
    parcalar, onceki_gun = [], 0.0
    for _, grup in df.groupby((df["evre"] != df["evre"].shift()).cumsum(), sort=False):
        parcalar.append((grup["evre"].iloc[0], onceki_gun, grup["gun"].iloc[-1]))
        onceki_gun = grup["gun"].iloc[-1]
    return parcalar


def tani_sekli(goreli: str, paneller: list[tuple[str, str]], yontemler: list[str], boy: float, yol: Path) -> None:
    """Tek döngü: oda iklimi ve biyokütle oranı; dikey çizgiler ayarlanmış kuralın evre geçişleri."""
    df = pd.read_csv(bul(goreli))
    parcalar = evre_parcalari(df[df["yontem"] == "ayarlanmis_kural"])
    fig, eksenler = plt.subplots(len(paneller), 1, figsize=(6.3, boy), sharex=True)
    for ax, (sutun, etiket) in zip(eksenler, paneller):
        for _, _, bitis in parcalar[:-1]:
            ax.axvline(bitis, color=CIZGI, lw=0.6)
        for y in yontemler:
            alt = df[df["yontem"] == y]
            ad, renk = TANI_YONTEMLERI[y]
            ax.plot(alt["gun"], alt[sutun], color=renk, lw=1.2, label=ad)
        ax.set_ylabel(etiket)
        ax.grid(axis="x", visible=False)
    for evre, bas, bitis in parcalar:
        if evre in EVRE_ETIKETI:
            eksenler[0].text((bas + bitis) / 2, 1.02, EVRE_ETIKETI[evre], transform=eksenler[0].get_xaxis_transform(),
                             ha="center", va="bottom", fontsize=7, color="#444444")
    eksenler[-1].set_xlabel("Döngü günü")
    tutamaklar, etiketler = eksenler[0].get_legend_handles_labels()
    fig.legend(tutamaklar, etiketler, loc="lower center", ncol=len(yontemler), frameon=False)
    fig.tight_layout(rect=(0, 0.06, 1, 0.97))
    kaydet(fig, yol)


def sekil_3_4(cikti: Path) -> None:
    tani_sekli("tani/istiridye_0/tani.csv",
               [("oda_co2_ppm", "CO₂ (ppm)"), ("oda_sicaklik_c", "Sıcaklık (°C)"), ("biyokutle_orani", "Biyokütle oranı")],
               ["ayarlanmis_kural", "ppo_iklim_belirlenimci"], 4.7, cikti / "sekil_3_4.png")


def sekil_3_5(cikti: Path) -> None:
    tani_sekli("tani/aslan_yelesi_0/tani.csv",
               [("oda_co2_ppm", "CO₂ (ppm)"), ("oda_sicaklik_c", "Sıcaklık (°C)"), ("oda_bagil_nem", "Bağıl nem (%)"),
                ("biyokutle_orani", "Biyokütle oranı")],
               ["sabit_recete", "ayarlanmis_kural", "ppo_iklim_belirlenimci"], 6.3, cikti / "sekil_3_5.png")


SEKILLER = {"3.1": sekil_3_1, "3.2": sekil_3_2, "3.3": sekil_3_3, "3.4": sekil_3_4, "3.5": sekil_3_5, "3.6": sekil_3_6}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Rapordaki şekilleri kayıtlı sonuçlardan çizer")
    ap.add_argument("--sekiller", nargs="+", default=list(SEKILLER), choices=list(SEKILLER))
    a = ap.parse_args()
    cikti = kayit_kok() / "sekiller"
    cikti.mkdir(parents=True, exist_ok=True)
    for ad in a.sekiller:
        try:
            SEKILLER[ad](cikti)
            print(f"Şekil {ad} → {cikti / ('sekil_' + ad.replace('.', '_') + '.png')}")
        except FileNotFoundError as hata:
            print(f"Şekil {ad} atlandı: {hata}")
