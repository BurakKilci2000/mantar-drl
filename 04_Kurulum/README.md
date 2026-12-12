# Kurulum kılavuzu

Bu belge mantar-drl projesini başka bir bilgisayarda kurmak, kurulumu doğrulamak ve raporun sonuçlarını
yeniden üretmek içindir. İki yol vardır: Python sanal ortamıyla yerel kurulum ya da Docker. Raporun
sonuçları yerel kurulumla, Windows 11 üzerinde ve yalnız işlemciyle (CPU) üretildi.

## 1. Gereksinimler

| | Yerel kurulum | Docker |
|---|---|---|
| İşletim sistemi | Windows 10/11, Linux ya da macOS | Docker Desktop (Windows'ta WSL 2 ile) ya da Linux'ta Docker Engine |
| Python | 3.10 (sonuçlar 3.10.9 ile üretildi) | Gerekmez, görüntünün içinde |
| Git | Evet | Evet |
| Disk | ≈ 3 GB | ≈ 2 GB |
| Ekran kartı | Gerekmez | Gerekmez |

## 2. Yerel kurulum (Windows, PowerShell)

```
git clone https://github.com/BurakKilci2000/mantar-drl.git
cd mantar-drl

py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r 04_Kurulum/requirements.txt
```

Linux ve macOS'ta sanal ortam `python3.10 -m venv .venv` ile kurulur, `source .venv/bin/activate` ile etkinleştirilir.

Komutlar PowerShell içindir. `Get-ChildItem` ve `foreach` gibi komutlar klasik komut isteminde (cmd) çalışmaz.

## 3. Docker ile kurulum

```
git clone https://github.com/BurakKilci2000/mantar-drl.git
cd mantar-drl
docker compose up --build
```

İlk derleme bağımlılıkları indirdiği için birkaç dakika sürer. Sonra tarayıcıda http://localhost:8501 adresinde
arayüz açılır. Durdurmak için Ctrl+C, kapsayıcıyı silmek için `docker compose down` kullanılır.

Görüntü PyTorch'un CPU sürümünü kurar; Linux'taki varsayılan PyPI paketi CUDA kitaplıklarıyla birlikte
yaklaşık 2,5 GB indirdiği için bilerek kullanılmadı.

Diğer işler aynı görüntüyle çalıştırılır. Kayıtlar bilgisayardaki `runs/` klasörüne yazılır:

```
docker compose run --rm testler
docker compose run --rm deney egit.py --tur istiridye --tohum 0 --eylem iklim
docker compose run --rm deney degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_b
docker compose run --rm deney -m analiz.istatistik --cikti degerlendirme_genis_b
```

## 4. Kurulumu doğrulama

```
python -m pytest -q -m "not yavas"
```

Beklenen sonuç `51 passed, 4 deselected`. Atlanan dört test PPO eğitimi içerdiği için uzun sürer;
`python -m pytest -q` ile hepsi çalıştırılabilir.

Arayüz: `streamlit run arayuz/uygulama.py` (yerel) ya da `docker compose up` (Docker).

## 5. Raporun sonuçlarını yeniden üretme

Komutlar proje kök klasöründe, sanal ortam etkinken sırayla çalıştırılır. Süreler Intel 10. nesil işlemcili
bir dizüstü bilgisayarda ölçüldü. Bir komut bitmeden ötekini başlatmayın; uzun komutları bir kez yapıştırın.

**5.1. Ayarlanmış kuralın parametreleri** (≈ 10 dk) → `rakipler/ayarlanmis_parametreler.yaml`

```
python -m rakipler.ayarlanmis_kural
```

**5.2. PPO eğitimleri** → `runs/ppo`, `runs/ppo_ayrik`, `runs/ppo_iklim`, `runs/ppo_iklim_uzun`

```
foreach ($tur in "istiridye","shiitake","aslan_yelesi") { foreach ($t in 0,1,2) {
  python egit.py --tur $tur --tohum $t                      # eşikleme (ilk tasarım), ≈ 6 dk
  python egit.py --tur $tur --tohum $t --eylem ayrik        # ayrık PPO, ≈ 16 dk
  python egit.py --tur $tur --tohum $t --eylem iklim        # yalnız iklim PPO, ≈ 12 dk
} }
foreach ($t in 0,1,2) { python egit.py --tur shiitake --tohum $t --adim 600000 --eylem iklim --ek uzun }   # ≈ 35 dk/tohum
```

Toplam yaklaşık 7 saat sürer. Farklı türleri iki PowerShell penceresinde paralel çalıştırmak süreyi kısaltır;
aynı tür ve tohumu iki pencerede çalıştırmayın.

**5.3. Değerlendirme biçiminin doğrulama senaryolarında seçimi** (Tablo 3.3)

```
python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_belirlenimci --yontemler ppo_ayrik ppo_iklim ppo_ayrik_belirlenimci ppo_iklim_belirlenimci
python -m analiz.belirlenimci_secim
python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_uzun --turler shiitake --yontemler ppo_iklim_uzun ppo_iklim_uzun_belirlenimci
python -m analiz.belirlenimci_secim --cikti dogrulama_uzun
```

**5.4. Test senaryoları ve istatistik** (Tablo 3.2, 3.4–3.8; ≈ 30 dk)

```
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_b
python -m analiz.istatistik --cikti degerlendirme_genis_b
python -m analiz.istatistik --cikti degerlendirme_genis_b --referans ayarlanmis_kural
python -m analiz.fiyat_senaryolari --cikti degerlendirme_genis_b --referans ayarlanmis_kural
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_uzun --turler shiitake --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci ppo_iklim_uzun ppo_iklim_uzun_belirlenimci
python -m analiz.istatistik --cikti degerlendirme_genis_uzun --referans ayarlanmis_kural
```

**5.5. Eğitim eğrileri ve tanı grafikleri** (Şekil 3.1–3.5)

```
python -m analiz.egitim_ozeti --yontem ppo_iklim
python -m analiz.egitim_ozeti --yontem ppo_ayrik
python -m analiz.egitim_ozeti --yontem ppo_iklim_uzun
python -m analiz.tani_grafigi --tur istiridye --yontemler ayarlanmis_kural ppo_iklim_belirlenimci
python -m analiz.tani_grafigi --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci
```

**5.6. Duyarlılık analizi** (Şekil 3.6; ≈ 10 dk/senaryo)

```
python -m analiz.duyarlilik --senaryolar co2_hafif co2_sert taslak_won taslak_chi shiitake_2000 shiitake_3000 ppo_aleyhine ppo_lehine istiridye_jang istiridye_jang_taslak_won
```

**5.7. Simülasyonun gerçek veriyle karşılaştırılması** (Tablo 3.1; birkaç saniye)

```
python -m betikler.duman_karsilastir
```

## 6. Sorun giderme

- **`pip install` torch'ta takılıyor ya da çok büyük dosya indiriyor:** Linux'ta `pip install "torch==2.3.1+cpu" --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple` ile önce CPU sürümünü kurun, sonra `requirements.txt`'yi kurun.
- **Docker Desktop açılırken "WSL not installed" uyarısı:** Yönetici olarak açılan PowerShell'de `wsl --install --no-distribution` çalıştırın, bilgisayarı yeniden başlatın.
- **Tarayıcı `0.0.0.0:8501` adresini açmıyor:** Bu adres kapsayıcının içinden görünen adrestir. Tarayıcıya http://localhost:8501 yazın.
- **`'Get-ChildItem' is not recognized`:** Komut klasik komut isteminde (cmd) çalıştırılmış. PowerShell açın.
- **Arayüz açılmıyor (8501 portu dolu):** `streamlit run arayuz/uygulama.py --server.port 8502` ya da `compose.yaml`'da `"8502:8501"`.
- **PPO sonuçları rapordakinden biraz farklı:** PyTorch ve NumPy sürümleri `requirements.txt`'dekinden farklıysa sayılar küçük farklarla değişebilir. Kural tabanlı yöntemlerin sonuçları sürümden bağımsızdır.
- **Docker'da `runs/` klasörüne yazılamıyor (Linux):** Kapsayıcı 1000 numaralı kullanıcıyla çalışır; `sudo chown -R 1000:1000 runs` ile klasörün sahibini değiştirin.

## 7. Ortam değişkenleri

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `MANTAR_RUNS_DIR` | `runs` | Kayıtların yazıldığı klasör |
| `MANTAR_DEVICE` | `cpu` | Eğitimin çalıştığı cihaz (`cuda` ekran kartı için; sonuçlar CPU ile üretildi) |

Projede parola ya da API anahtarı kullanılmaz. Lisans bilgileri için kök klasördeki `LICENSE` ve
`UCUNCU_TARAF_LISANSLARI.md` dosyalarına bakın.
