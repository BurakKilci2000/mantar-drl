# Rapordaki sonuçlar

Bu klasör `runs/` altındaki değerlendirme ve analiz çıktılarının kopyasıdır (`python -m betikler.teslim_hazirla`). Dosyalar komutların yazdığı biçimdedir; yeniden üretme komutları için `04_Kurulum/README.md`, Bölüm 5.

| Klasör | Raporda |
|---|---|
| `degerlendirme_genis_b` | Tablo 3.2, 3.4–3.8, Şekil 3.3 (test) |
| `degerlendirme_genis_uzun` | Bölüm 3.2: shiitake, 600 bin adım (test) |
| `degerlendirme_genis_artik` | Tablo 3.12: artık PPO (test) |
| `dogrulama_belirlenimci` | Tablo 3.3: değerlendirme biçimi (doğrulama) |
| `dogrulama_uzun` | Tablo 3.3: 600 bin adım satırı (doğrulama) |
| `dogrulama_artik` | Tablo 3.11: artık PPO (doğrulama) |
| `kademe_tani` | Tablo 3.11: kademelere yuvarlanmış reçete (doğrulama) |
| `hpo/shiitake` | Tablo 3.9, 3.10: hiperparametre araması (doğrulama) |
| `duyarlilik` | Şekil 3.6: duyarlılık analizi (test) |
| `tani` | Şekil 3.4, 3.5: tanı grafikleri (test tohumu 0) |
| `egitim_ozeti_ppo_iklim` | Şekil 3.1: yalnız iklim PPO eğitimi |
| `egitim_ozeti_ppo_ayrik` | Şekil 3.1: ayrık PPO eğitimi |
| `egitim_ozeti_ppo_iklim_uzun` | Şekil 3.2: shiitake, 600 bin adım eğitimi |
| `duman_karsilastirma.csv` | Tablo 3.1: simülasyon süreleri ↔ Duman ve diğ. verisi |
| `sekiller` | Şekil 3.1–3.6 (raporlama/sekiller.py) |
| `egitim_ozeti` | eşikleme (ilk tasarım) eğitimi, 9. hafta |
| `gecikme` | karar süresi ölçümü, 9. hafta |

`istatistik_karsilastirma.csv` ve `istatistik.md` sabit reçeteye göre, adında `_ayarlanmis_kural` olanlar ayarlanmış kurala göre eşleştirilmiş farklardır. Panel (`arayuz/uygulama.py`) bu klasörü `runs/` yoksa okur.
