# Kurulum kılavuzu

Bu belge mantar-drl projesini başka bir bilgisayarda kurmak, kurulumu doğrulamak ve raporun sonuçlarını
yeniden üretmek içindir. İki yol vardır: Python sanal ortamıyla yerel kurulum ya da Docker. Raporun
sonuçları yerel kurulumla, Windows 11 üzerinde ve yalnız işlemciyle (CPU) üretildi.

Depoda eğitilmiş PPO modelleri (`modeller/`) ve rapordaki sonuçların kopyası (`belgeler/sonuclar/`) bulunur.
Arayüzü açmak, sonuçları incelemek ve şekilleri çizmek için eğitim gerekmez.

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
arayüz açılır. Durdurmak için Ctrl+C, kapsayıcıyı silmek için `docker compose down` kullanılır. Görüntüye
depodaki modeller ve sonuçlar da girer; arayüz eğitim yapılmadan bütün yöntemlerle açılır.

Görüntü PyTorch'un CPU sürümünü kurar; Linux'taki varsayılan PyPI paketi CUDA kitaplıklarıyla birlikte
yaklaşık 2,5 GB indirdiği için bilerek kullanılmadı.

Diğer işler aynı görüntüyle çalıştırılır. Kayıtlar bilgisayardaki `runs/` klasörüne yazılır:

```
docker compose run --rm testler
docker compose run --rm deney -m betikler.teslim_hazirla --hazir-modeller
docker compose run --rm deney egit.py --tur istiridye --tohum 0 --eylem iklim
docker compose run --rm deney degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_b
docker compose run --rm deney -m analiz.istatistik --cikti degerlendirme_genis_b
```

## 4. Kurulumu doğrulama

```
python -m pytest -q -m "not yavas"
```

Beklenen sonuç `61 passed, 5 deselected`. Atlanan beş test PPO eğitimi yaptığı ya da arayüzü başlattığı için
uzun sürer; `python -m pytest -q` ile 66 testin hepsi çalıştırılır (birkaç dakika).

Arayüz: `streamlit run arayuz/uygulama.py` (yerel) ya da `docker compose up` (Docker). Arayüz PPO modellerini
önce `runs/`, yoksa `modeller/` klasöründe; test sonuçlarını önce `runs/`, yoksa `belgeler/sonuclar/` klasöründe arar.

## 5. Raporun sonuçlarını yeniden üretme

Komutlar proje kök klasöründe, sanal ortam etkinken sırayla çalıştırılır ve çıktılarını `runs/` klasörüne
yazar. Süreler Intel 10. nesil işlemcili bir dizüstü bilgisayarda ölçüldü. Bir komut bitmeden ötekini
başlatmayın; uzun komutları bir kez yapıştırın. Hangi tablonun ve şeklin hangi komutla üretildiği Bölüm 6'da.

**5.0. Eğitimi atlamak için hazır modeller.** PPO eğitimleri toplam yaklaşık 9 saat sürer. Rapordaki
modellerle 5.3'ten başlamak için:

```
python -m betikler.teslim_hazirla --hazir-modeller
```

Komut `modeller/` klasöründeki modelleri `runs/` altına kopyalar; `runs/` altında var olan modellere dokunmaz.
Modeller yeniden eğitilmediği için değerlendirme sonuçları rapordakilerle aynı çıkar. PyTorch ve NumPy
sürümleri `requirements.txt`'dekinden farklıysa küçük farklar olabilir.

**5.1. Ayarlanmış kuralın parametreleri** (Tablo 2.4; ≈ 10 dk) → `rakipler/ayarlanmis_parametreler.yaml`

```
python -m rakipler.ayarlanmis_kural
```

**5.2. PPO eğitimleri** → `runs/ppo`, `runs/ppo_ayrik`, `runs/ppo_iklim`, `runs/ppo_artik`, `runs/ppo_iklim_uzun`

```
foreach ($tur in "istiridye","shiitake","aslan_yelesi") { foreach ($t in 0,1,2) {
  python egit.py --tur $tur --tohum $t                      # eşikleme (ilk tasarım), ≈ 6 dk
  python egit.py --tur $tur --tohum $t --eylem ayrik        # ayrık PPO, ≈ 16 dk
  python egit.py --tur $tur --tohum $t --eylem iklim        # yalnız iklim PPO, ≈ 12 dk
  python egit.py --tur $tur --tohum $t --eylem artik        # artık PPO (13. hafta)
} }
foreach ($t in 0,1,2) { python egit.py --tur shiitake --tohum $t --adim 600000 --eylem iklim --ek uzun }   # ≈ 35 dk/tohum
```

Toplam yaklaşık 9 saat sürer. Farklı türleri iki PowerShell penceresinde paralel çalıştırmak süreyi kısaltır;
aynı tür ve tohumu iki pencerede çalıştırmayın.

PPO sonuçları PyTorch sürümünün yanında işlemcinin iş parçacığı sayısına da duyarlıdır (Bölüm 3.11). Ana
modeller PyTorch'un varsayılan iş parçacığı sayısıyla eğitildi. Aynı tohumla aynı modeli almak için aynı
sürümler ve aynı iş parçacığı sayısı gerekir; başka bir bilgisayarda yeniden eğitilen modeller rapordakilerden
farklı sonuç verebilir. Rapordaki modellerin kendisi `modeller/` klasöründedir (5.0).

**5.3. Değerlendirme biçiminin doğrulama senaryolarında seçimi** (Tablo 3.3)

```
python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_belirlenimci --yontemler ppo_ayrik ppo_iklim ppo_ayrik_belirlenimci ppo_iklim_belirlenimci
python -m analiz.belirlenimci_secim
python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_uzun --turler shiitake --yontemler ppo_iklim_uzun ppo_iklim_uzun_belirlenimci
python -m analiz.belirlenimci_secim --cikti dogrulama_uzun
```

**5.4. Test senaryoları ve istatistik** (Tablo 3.2, 3.4–3.8, Şekil 3.3; ≈ 30 dk)

```
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_b
python -m analiz.istatistik --cikti degerlendirme_genis_b
python -m analiz.istatistik --cikti degerlendirme_genis_b --referans ayarlanmis_kural
python -m analiz.fiyat_senaryolari --cikti degerlendirme_genis_b --referans ayarlanmis_kural
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_uzun --turler shiitake --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci ppo_iklim_uzun ppo_iklim_uzun_belirlenimci
python -m analiz.istatistik --cikti degerlendirme_genis_uzun --referans ayarlanmis_kural
```

İlk istatistik komutu sabit reçeteye göre farkları (`istatistik_karsilastirma.csv`, `istatistik.md`; Tablo 3.5),
ikincisi ayarlanmış kurala göre farkları yazar (`istatistik_karsilastirma_ayarlanmis_kural.csv`,
`istatistik_ayarlanmis_kural.md`; Tablo 3.6). Fiyat senaryoları (`fiyat_senaryolari.md`) Tablo 3.8'dir.

**5.5. Eğitim kayıtlarının özeti ve tanı kayıtları** (Şekil 3.1, 3.2, 3.4, 3.5)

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
python -m analiz.duyarlilik --yalniz-ozet
```

İkinci komut özeti `runs/duyarlilik/` altındaki bütün senaryolardan yeniden yazar. İstiridyede CO₂ sınırının
1.000 ppm alındığı iki senaryo (`istiridye_1000`, `istiridye_1000_taslak_won`) da çalıştırıldı, Bölüm 3.10'daki
gerekçeyle raporlanmadı; sonuçları `belgeler/sonuclar/duyarlilik/` altındadır.

**5.7. Simülasyonun gerçek veriyle karşılaştırılması** (Tablo 3.1; birkaç saniye)

```
python -m betikler.duman_karsilastir
```

**5.8. İstiridye serası verisi** (Tablo 2.8)

Duman ve diğ. verisi depoya eklenmedi. Mendeley Data'dan indirilir (doi:10.17632/hf55tkx489.1); aşağıda
`<veri>`, indirilen klasörün yoludur.

```
python betikler\arduino_birlestir.py "<veri>\Sensor Data\Cycle I\Arduino IoT Cloud Data"
python betikler\temizle_duman.py "<veri>\Sensor Data"
python betikler\evre_etiketle.py "<veri>\Sensor Data"
```

Tablo 2.8, son komutun ekrana yazdığı "Evre bazinda ortalama ± std" tablosudur.

**5.9. Hiperparametre araması** (Tablo 2.7, 3.9, 3.10)

Arama uzayı (Tablo 2.7) `analiz/hiperparametre_arama.py` dosyasındaki `UZAY` sözlüğüdür.

```
python -m analiz.hiperparametre_arama --tur shiitake --deneme 32
python -m analiz.hiperparametre_arama --tur shiitake --yalniz-ozet
```

Her deneme tek çekirdekte bir PPO eğitimi yapar. `--deneme`, o çalıştırmada eklenecek deneme sayısıdır: arama
kesilirse aynı komut kaldığı yerden sürer, iki pencerede `--deneme 16` ile çalıştırılırsa iki deneme aynı anda
yürür. Arayıcıya sabit tohum verilmediği için yeniden yapılan bir arama aynı ayarları denemez. Rapordaki 32
denemenin ayarları ve puanları `belgeler/sonuclar/hpo/shiitake/denemeler.csv` dosyasındadır (Tablo 3.9).

En iyi ayarın üç tohumla yeniden eğitilmesi ve karşılaştırma (Tablo 3.10):

```
$env:OMP_NUM_THREADS = 1
foreach ($t in 0,1,2) {
  python egit.py --tur shiitake --tohum $t --eylem iklim --ek hpo --hiper runs/hpo/shiitake/en_iyi.yaml
  python egit.py --tur shiitake --tohum $t --eylem iklim --ek kontrol
}
Remove-Item Env:OMP_NUM_THREADS
python -m analiz.hiperparametre_arama --tur shiitake --karsilastir
```

Aramadaki denemeler tek iş parçacığıyla yapıldığı için aranan ayar (`hpo`) ve kontrol grubu (`kontrol`, Tablo 2.3
ayarları) da tek iş parçacığıyla eğitildi. Bu koşulda `hpo` tohum 0, aramadaki deneme 20'nin; `kontrol` tohum 0,
deneme 0'ın puanını aynen verir. Son komut Tablo 3.10'u `runs/hpo/shiitake/karsilastirma/secim.md` dosyasına yazar.

Ana modellerle kontrol grubu arasındaki farkın kodla ilgisi olmadığı şöyle sınandı (Bölüm 3.11): Tablo 2.3
ayarları ve tohum 0 çok iş parçacığıyla yeniden eğitildi; ikinci komut iki modelin ağırlıkları arasındaki en büyük
farkı yazar ve `0.0` çıkar.

```
python egit.py --tur shiitake --tohum 0 --eylem iklim --ek tekrar
python -c "from stable_baselines3.common.save_util import load_from_zip_file as y; a=y('runs/ppo_iklim/shiitake/0/model.zip')[1]['policy']; b=y('runs/ppo_iklim_tekrar/shiitake/0/model.zip')[1]['policy']; print(max((a[k]-b[k]).abs().max().item() for k in a))"
```

**5.10. Artık PPO** (Tablo 3.11, 3.12; eğitim 5.2'de)

```
python degerlendir.py --tohum-dosyasi seeds_dogrulama.txt --cikti dogrulama_artik --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci ppo_artik_belirlenimci
python -m analiz.kademe_tani
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis_artik --yontemler sabit_recete ayarlanmis_kural ppo_iklim_belirlenimci ppo_artik_belirlenimci
python -m analiz.istatistik --cikti degerlendirme_genis_artik --referans ayarlanmis_kural
python -m analiz.istatistik --cikti degerlendirme_genis_artik
```

Tablo 3.11'in "21 kademeye yuvarlanmış" satırı `runs/kademe_tani/ozet.md`, diğer satırları
`runs/dogrulama_artik/ozet.csv` dosyasındadır. Artık PPO ayrı bir karşılaştırma ailesidir. Bu klasördeki bootstrap
yeniden örneklemesi ana değerlendirmedekinden farklı sırayla yapıldığı için sabit reçete ve yalnız iklim PPO'nun
güven aralıkları ana tablodakinden birkaç TL farklı çıkar; raporda bu iki yöntem için ana tablonun değerleri kullanıldı.

**5.11. Şekiller** (Şekil 3.1–3.6; birkaç saniye)

```
python -m raporlama.sekiller
```

Şekiller `runs/sekiller/` klasörüne çizilir. Veri önce `runs/`, yoksa `belgeler/sonuclar/` ve `modeller/`
klasörlerinden okunur; bu komut eğitim yapılmadan da çalışır. Şekil 2.1 bir akış şemasıdır, veriden çizilmez.

**5.12. Sonuçları depoya kopyalama**

```
python -m betikler.teslim_hazirla
```

`runs/` altındaki rapor sonuçlarını `belgeler/sonuclar/`, eğitilmiş modelleri `modeller/` klasörüne kopyalar ve
eksik olanları listeler. `runs/` klasörü depoya gönderilmez; depodaki kopyalar bu komutla güncellenir.

## 6. Tablo ve şekillerin kaynakları

Dosya yolları `runs/` altındaki yollardır; aynı dosyalar depoda `belgeler/sonuclar/` altında da bulunur.

| Tablo / şekil | Kılavuzda | Kaynak |
|---|---|---|
| Tablo 2.1 | – | `config.yaml` (parametreler ve kaynakları) |
| Tablo 2.2 | – | `mantar_ortami/ortam.py` (gözlem vektörü) |
| Tablo 2.3 | – | `config.yaml` → `egitim` |
| Tablo 2.4 | 5.1 | `rakipler/ayarlanmis_parametreler.yaml` |
| Tablo 2.5 | – | `degerlendir.py`, `analiz/karar_metrikleri.py` (ölçüt tanımları) |
| Tablo 2.6 | 5.6 | `analiz/duyarlilik.py` → `SENARYOLAR` |
| Tablo 2.7 | 5.9 | `analiz/hiperparametre_arama.py` → `UZAY` |
| Tablo 2.8 | 5.8 | `evre_etiketle.py` ekran çıktısı (veri depoda değil) |
| Tablo 3.1 | 5.7 | `duman_karsilastirma.csv` |
| Şekil 3.1, 3.2 | 5.2, 5.11 | `ppo_iklim/`, `ppo_ayrik/`, `ppo_iklim_uzun/` altındaki `progress.csv` (depoda `modeller/`) |
| Tablo 3.2 | 5.4 | `degerlendirme_genis_b/ozet.csv` |
| Tablo 3.3 | 5.3 | `dogrulama_belirlenimci/secim.md`, `dogrulama_uzun/secim.md` |
| Tablo 3.4 | 5.4 | `degerlendirme_genis_b/ozet.csv`, `istatistik_gu.csv` |
| Tablo 3.5 | 5.4 | `degerlendirme_genis_b/istatistik_karsilastirma.csv` |
| Tablo 3.6, Şekil 3.3 | 5.4, 5.11 | `degerlendirme_genis_b/istatistik_karsilastirma_ayarlanmis_kural.csv` |
| Tablo 3.7 | 5.4 | `degerlendirme_genis_b/ozet.md` (karar ölçütleri) |
| Şekil 3.4, 3.5 | 5.5, 5.11 | `tani/istiridye_0/tani.csv`, `tani/aslan_yelesi_0/tani.csv` |
| Tablo 3.8 | 5.4 | `degerlendirme_genis_b/fiyat_senaryolari.md` |
| Şekil 3.6 | 5.6, 5.11 | `duyarlilik/ozet.csv` |
| Tablo 3.9 | 5.9 | `hpo/shiitake/denemeler.csv`, `hpo/shiitake/ozet.md` |
| Tablo 3.10 | 5.9 | `hpo/shiitake/karsilastirma/secim.md` |
| Tablo 3.11 | 5.10 | `dogrulama_artik/ozet.csv`, `kademe_tani/ozet.md` |
| Tablo 3.12 | 5.10 | `degerlendirme_genis_artik/` (`ozet.csv`, `istatistik_karsilastirma*.csv`) |

Bölüm 3.12'deki enerji, su, hasat ve bölüm ödülü ortalamaları `degerlendirme_genis_artik/sonuclar.csv`
dosyasındaki bölüm kayıtlarından hesaplanır.

## 7. Sorun giderme

- **`pip install` torch'ta takılıyor ya da çok büyük dosya indiriyor:** Linux'ta `pip install "torch==2.3.1+cpu" --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple` ile önce CPU sürümünü kurun, sonra `requirements.txt`'yi kurun.
- **Docker Desktop açılırken "WSL not installed" uyarısı:** Yönetici olarak açılan PowerShell'de `wsl --install --no-distribution` çalıştırın, bilgisayarı yeniden başlatın.
- **Tarayıcı `0.0.0.0:8501` adresini açmıyor:** Bu adres kapsayıcının içinden görünen adrestir. Tarayıcıya http://localhost:8501 yazın.
- **`'Get-ChildItem' is not recognized`:** Komut klasik komut isteminde (cmd) çalıştırılmış. PowerShell açın.
- **Arayüz açılmıyor (8501 portu dolu):** `streamlit run arayuz/uygulama.py --server.port 8502` ya da `compose.yaml`'da `"8502:8501"`.
- **PPO sonuçları rapordakinden farklı:** PyTorch ve NumPy sürümleri `requirements.txt`'dekinden farklıysa sayılar küçük farklarla değişebilir. Modeller yeniden eğitildiyse fark büyük olabilir, çünkü PPO eğitimi iş parçacığı sayısına da duyarlıdır (5.2); rapordaki modellerle değerlendirmek için 5.0. Kural tabanlı yöntemlerin sonuçları sürümden bağımsızdır.
- **Arayüzde artık PPO ya da test sonuçları görünmüyor:** `modeller/` ve `belgeler/sonuclar/` klasörlerinin depodan indiğini kontrol edin. Docker'da görüntüyü yeniden derleyin: `docker compose up --build`.
- **Docker'da `runs/` klasörüne yazılamıyor (Linux):** Kapsayıcı 1000 numaralı kullanıcıyla çalışır; `sudo chown -R 1000:1000 runs` ile klasörün sahibini değiştirin.

## 8. Ortam değişkenleri

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `MANTAR_RUNS_DIR` | `runs` | Kayıtların yazıldığı klasör |
| `MANTAR_DEVICE` | `cpu` | Eğitimin çalıştığı cihaz (`cuda` ekran kartı için; sonuçlar CPU ile üretildi) |
| `OMP_NUM_THREADS` | ayarsız | PyTorch'un iş parçacığı sayısı. Ana modeller ayarsız, Tablo 3.10'daki `hpo` ve `kontrol` modelleri 1 ile eğitildi (5.9) |

Projede parola ya da API anahtarı kullanılmaz. Lisans bilgileri için kök klasördeki `LICENSE` ve
`UCUNCU_TARAF_LISANSLARI.md` dosyalarına bakın.
