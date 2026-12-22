"""Teslim hazırlığı (14. hafta): rapordaki sonuçları ve eğitilmiş modelleri runs/ klasöründen depoya kopyalar.

runs/ klasörü .gitignore'da olduğu için GitHub'a gönderilmez. Bu betik rapordaki tablo ve şekillerin
kaynağı olan sonuç dosyalarını belgeler/sonuclar/ klasörüne, eğitilmiş PPO modellerini modeller/
klasörüne kopyalar ve eksik olanları listeler. Böylece depo eğitim yapılmadan kullanılabilir: panel
modeller/ ve belgeler/sonuclar/ klasörlerini okur.

Çalıştırma (proje kök klasöründen):
    python -m betikler.teslim_hazirla                  # runs/ → belgeler/sonuclar/ ve modeller/
    python -m betikler.teslim_hazirla --deneme         # yalnız listeler, hiçbir şeyi kopyalamaz
    python -m betikler.teslim_hazirla --hazir-modeller # ters yön: modeller/ → runs/ (eğitimi atlamak için)

Kopyalanmayanlar: hiperparametre denemelerinin modelleri (runs/hpo/<tür>/deneme_*/), eğitim
grafiklerinin PNG'leri (egit.py yeniden çizer) ve 5 MB'tan büyük dosyalar.
Her çalıştırmada hedef klasörler silinip yeniden yazılır; runs/ klasörüne dokunulmaz
(--hazir-modeller dışında; o da runs/ altında var olan modelin üzerine yazmaz).
"""

import argparse
import os
import shutil
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
SONUC_HEDEF = KOK / "belgeler" / "sonuclar"
MODEL_HEDEF = KOK / "modeller"
EN_BUYUK_BAYT = 5 * 1024 * 1024
TURLER = ["istiridye", "shiitake", "aslan_yelesi"]

# runs/ altındaki sonuç → raporda nerede. "zorunlu": False olanlar yoksa eksik sayılmaz.
SONUCLAR = {
    "degerlendirme_genis_b": ("Tablo 3.2, 3.4–3.8, Şekil 3.3 (test)", True),
    "degerlendirme_genis_uzun": ("Bölüm 3.2: shiitake, 600 bin adım (test)", True),
    "degerlendirme_genis_artik": ("Tablo 3.12: artık PPO (test)", True),
    "dogrulama_belirlenimci": ("Tablo 3.3: değerlendirme biçimi (doğrulama)", True),
    "dogrulama_uzun": ("Tablo 3.3: 600 bin adım satırı (doğrulama)", True),
    "dogrulama_artik": ("Tablo 3.11: artık PPO (doğrulama)", True),
    "kademe_tani": ("Tablo 3.11: kademelere yuvarlanmış reçete (doğrulama)", True),
    "hpo/shiitake": ("Tablo 3.9, 3.10: hiperparametre araması (doğrulama)", True),
    "duyarlilik": ("Şekil 3.6: duyarlılık analizi (test)", True),
    "tani": ("Şekil 3.4, 3.5: tanı grafikleri (test tohumu 0)", True),
    "egitim_ozeti_ppo_iklim": ("Şekil 3.1: yalnız iklim PPO eğitimi", True),
    "egitim_ozeti_ppo_ayrik": ("Şekil 3.1: ayrık PPO eğitimi", True),
    "egitim_ozeti_ppo_iklim_uzun": ("Şekil 3.2: shiitake, 600 bin adım eğitimi", True),
    "duman_karsilastirma.csv": ("Tablo 3.1: simülasyon süreleri ↔ Duman ve diğ. verisi", True),
    "sekiller": ("Şekil 3.1–3.6 (raporlama/sekiller.py)", True),
    "egitim_ozeti": ("eşikleme (ilk tasarım) eğitimi, 9. hafta", False),
    "gecikme": ("karar süresi ölçümü, 9. hafta", False),
}

# runs/ altındaki model klasörü → (açıklama, türler, eğitim tohumları)
MODELLER = {
    "ppo_iklim": ("yalnız iklim PPO, ana yöntem", TURLER, [0, 1, 2]),
    "ppo_ayrik": ("ayrık PPO", TURLER, [0, 1, 2]),
    "ppo_artik": ("artık PPO (Bölüm 3.12)", TURLER, [0, 1, 2]),
    "ppo": ("eşikleme, ilk tasarım (Tablo 3.2)", TURLER, [0, 1, 2]),
    "ppo_iklim_uzun": ("yalnız iklim PPO, 600 bin adım (Bölüm 3.2)", ["shiitake"], [0, 1, 2]),
    "ppo_iklim_hpo": ("aramada bulunan ayar, tek iş parçacığı (Tablo 3.10)", ["shiitake"], [0, 1, 2]),
    "ppo_iklim_kontrol": ("Tablo 2.3 ayarları, tek iş parçacığı (Tablo 3.10)", ["shiitake"], [0, 1, 2]),
    "ppo_iklim_tekrar": ("Tablo 2.3 ayarları, çok iş parçacığı; ana modelle aynı ağırlıklar (Bölüm 3.11)",
                         ["shiitake"], [0]),
}
MODEL_DOSYALARI = ["model.zip", "ayarlar.yaml", "progress.csv", "izleme.monitor.csv"]


def kayit_kok() -> Path:
    k = Path(os.environ.get("MANTAR_RUNS_DIR", "runs"))
    return k if k.is_absolute() else KOK / k


def artik_dogrulama_bul(runs: Path) -> Path | None:
    """Artık PPO'nun doğrulama değerlendirmesi: klasör adı dogrulama_artik değilse içeriğinden bulunur
    (sonuclar.csv'de ppo_artik_belirlenimci var ve senaryolar 100–109)."""
    if (runs / "dogrulama_artik" / "sonuclar.csv").exists():
        return runs / "dogrulama_artik"
    import pandas as pd
    for yol in sorted(runs.glob("*/sonuclar.csv")):
        try:
            df = pd.read_csv(yol, usecols=["yontem", "test_tohumu"])
        except (ValueError, OSError):
            continue
        if "ppo_artik_belirlenimci" in set(df["yontem"]) and df["test_tohumu"].min() >= 100:
            return yol.parent
    return None


def kopyalanacak_dosyalar(kaynak: Path) -> tuple[list[Path], list[Path]]:
    """(kopyalanacaklar, büyük olduğu için atlananlar). HPO deneme klasörleri ve model.zip'ler atlanır."""
    if kaynak.is_file():
        return ([kaynak], []) if kaynak.stat().st_size <= EN_BUYUK_BAYT else ([], [kaynak])
    alinan, buyuk = [], []
    for yol in sorted(p for p in kaynak.rglob("*") if p.is_file()):
        goreli = yol.relative_to(kaynak)
        if any(parca.startswith("deneme_") for parca in goreli.parts) or yol.name == "model.zip":
            continue
        (alinan if yol.stat().st_size <= EN_BUYUK_BAYT else buyuk).append(yol)
    return alinan, buyuk


def guvenli_sil(yol: Path) -> None:
    """Yalnız belgeler/sonuclar/ ve modeller/ içindeki bir klasörü ya da dosyayı siler."""
    yol = yol.resolve()
    if not any(yol.is_relative_to(h.resolve()) and yol != h.resolve() for h in (SONUC_HEDEF, MODEL_HEDEF)):
        raise RuntimeError(f"Silinmesi beklenmeyen yol: {yol}")
    if yol.is_dir():
        shutil.rmtree(yol)
    elif yol.exists():
        yol.unlink()


def kopyala(dosyalar: list[Path], kaynak_kok: Path, hedef_kok: Path, deneme: bool) -> int:
    toplam = 0
    for d in dosyalar:
        hedef = hedef_kok / d.relative_to(kaynak_kok)
        toplam += d.stat().st_size
        if not deneme:
            hedef.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(d, hedef)
    return toplam


def mb(bayt: int) -> str:
    return f"{bayt / 1024 / 1024:.1f} MB"


def sonuclari_topla(runs: Path, deneme: bool) -> list[str]:
    eksikler, satirlar, toplam = [], [], 0
    print(f"Sonuçlar: {runs} → {SONUC_HEDEF.relative_to(KOK)}")
    for ad, (aciklama, zorunlu) in SONUCLAR.items():
        kaynak = runs / ad
        if ad == "dogrulama_artik":
            kaynak = artik_dogrulama_bul(runs) or kaynak
        if not kaynak.exists():
            if zorunlu:
                eksikler.append(f"runs/{ad}  ({aciklama})")
            continue
        dosyalar, buyuk = kopyalanacak_dosyalar(kaynak)
        hedef = SONUC_HEDEF / ad
        if not deneme:
            guvenli_sil(hedef)
        boyut = kopyala(dosyalar, kaynak if kaynak.is_dir() else kaynak.parent,
                        hedef if kaynak.is_dir() else SONUC_HEDEF, deneme)
        toplam += boyut
        not_ = f"  (kaynak: runs/{kaynak.relative_to(runs).as_posix()})" if kaynak.name != Path(ad).name else ""
        print(f"  {ad:30s} {len(dosyalar):4d} dosya {mb(boyut):>8s}{not_}")
        for b in buyuk:
            print(f"      atlandı (5 MB'tan büyük): {b.relative_to(runs).as_posix()} {mb(b.stat().st_size)}")
        satirlar.append(f"| `{ad}` | {aciklama} |")
    print(f"  toplam {mb(toplam)}")
    if not deneme and satirlar:
        (SONUC_HEDEF / "README.md").write_text(
            "# Rapordaki sonuçlar\n\n"
            "Bu klasör `runs/` altındaki değerlendirme ve analiz çıktılarının kopyasıdır "
            "(`python -m betikler.teslim_hazirla`). Dosyalar komutların yazdığı biçimdedir; yeniden üretme "
            "komutları için `04_Kurulum/README.md`, Bölüm 5.\n\n"
            "| Klasör | Raporda |\n|---|---|\n" + "\n".join(satirlar) + "\n\n"
            "`istatistik_karsilastirma.csv` ve `istatistik.md` sabit reçeteye göre, adında `_ayarlanmis_kural` "
            "olanlar ayarlanmış kurala göre eşleştirilmiş farklardır. Panel (`arayuz/uygulama.py`) bu "
            "klasörü `runs/` yoksa okur.\n", encoding="utf-8")
    return eksikler


def modelleri_topla(runs: Path, deneme: bool) -> list[str]:
    eksikler, satirlar, toplam = [], [], 0
    print(f"\nModeller: {runs} → {MODEL_HEDEF.relative_to(KOK)}")
    for ad, (aciklama, turler, tohumlar) in MODELLER.items():
        if not deneme and (MODEL_HEDEF / ad).exists():
            guvenli_sil(MODEL_HEDEF / ad)
        sayi, boyut = 0, 0
        for tur in turler:
            for t in tohumlar:
                klasor = runs / ad / tur / str(t)
                if not (klasor / "model.zip").exists():
                    eksikler.append(f"runs/{ad}/{tur}/{t}/model.zip  ({aciklama})")
                    continue
                dosyalar = [klasor / d for d in MODEL_DOSYALARI if (klasor / d).exists()]
                boyut += kopyala(dosyalar, runs, MODEL_HEDEF, deneme)
                sayi += 1
        toplam += boyut
        print(f"  {ad:30s} {sayi:4d} model {mb(boyut):>8s}  {aciklama}")
        if sayi:
            satirlar.append(f"| `{ad}` | {aciklama} | {', '.join(turler)} | {', '.join(map(str, tohumlar))} |")
    print(f"  toplam {mb(toplam)}")
    if not deneme and satirlar:
        (MODEL_HEDEF / "README.md").write_text(
            "# Eğitilmiş PPO modelleri\n\n"
            "Rapordaki PPO sonuçlarını üreten modeller. Klasör yapısı `runs/` ile aynıdır: "
            "`<yöntem>/<tür>/<eğitim tohumu>/`. Her klasörde `model.zip` (Stable-Baselines3), `ayarlar.yaml` "
            "(eylem biçimi ve eğitim ayarları), `progress.csv` (kayıplar) ve `izleme.monitor.csv` (bölüm "
            "ödülleri) vardır.\n\n"
            "| Klasör | Yöntem | Türler | Eğitim tohumları |\n|---|---|---|---|\n" + "\n".join(satirlar) + "\n\n"
            "Panel bu klasörü `runs/` altında model yoksa kendiliğinden okur. Değerlendirme ve analiz "
            "komutları modelleri `runs/` altında arar; eğitimi atlamak için önce:\n\n"
            "```\npython -m betikler.teslim_hazirla --hazir-modeller\n```\n\n"
            "PPO sonuçları PyTorch sürümüne ve işlemcinin iş parçacığı sayısına duyarlıdır; aynı modeli "
            "yeniden eğitmek için `04_Kurulum/README.md`, Bölüm 5'e bakın.\n", encoding="utf-8")
    return eksikler


def hazir_modelleri_kur(runs: Path) -> None:
    """modeller/ → runs/: var olan modellerin üzerine yazmaz."""
    sayi, atlanan = 0, 0
    for model in sorted(MODEL_HEDEF.glob("*/*/*/model.zip")):
        klasor = model.parent
        hedef = runs / klasor.relative_to(MODEL_HEDEF)
        if (hedef / "model.zip").exists():
            atlanan += 1
            continue
        hedef.mkdir(parents=True, exist_ok=True)
        for d in klasor.iterdir():
            shutil.copy2(d, hedef / d.name)
        sayi += 1
    print(f"{sayi} model {runs} altına kopyalandı; {atlanan} model zaten vardı, dokunulmadı.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Rapordaki sonuçları ve modelleri runs/ klasöründen depoya kopyalar")
    ap.add_argument("--deneme", action="store_true", help="yalnız listeler, kopyalamaz")
    ap.add_argument("--hazir-modeller", action="store_true", help="ters yön: modeller/ → runs/")
    a = ap.parse_args()
    runs = kayit_kok()
    if a.hazir_modeller:
        hazir_modelleri_kur(runs)
        return
    if not runs.exists():
        raise SystemExit(f"{runs} yok. Betik proje kök klasöründen çalıştırılmalı.")
    eksikler = sonuclari_topla(runs, a.deneme) + modelleri_topla(runs, a.deneme)
    if eksikler:
        print(f"\nEksik ({len(eksikler)}):")
        for e in eksikler:
            print("  -", e)
    else:
        print("\nEksik yok.")
    if a.deneme:
        print("Deneme: hiçbir dosya kopyalanmadı.")


if __name__ == "__main__":
    main()
