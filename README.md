# mantar-drl

**Kapalı Ortam Mantar Üretiminde Derin Pekiştirmeli Öğrenme ile Türe Duyarlı İklim Reçetesi ve Hasat Zamanlaması Optimizasyonu**

Burak Kılcı (230202111) · Danışman: Doç. Dr. Alpaslan Burak İNNER
Kocaeli Üniversitesi, Bilgisayar Mühendisliği · BLM403 Araştırma Problemleri / BLM402 Bitirme Çalışması · 2026–2027

## Proje özeti

Kapalı bir mantar yetiştirme odasının simülasyonunda (dijital ikiz), tür kimliğiyle koşullanmış tek bir PPO politikası;
oda ikliminin ayar noktalarını (sıcaklık, nem, CO₂, taze hava) ve meyvelenmeyi tetikleme ile hasat kararlarını
istiridye, shiitake ve aslan yelesi mantarları için verim, kalite ve enerji maliyetini birlikte gözeterek belirler.
Ajan; sabit reçete + PID, kural tabanlı kontrolcü ve eşikleri validation senaryolarında ayarlanmış kural ile karşılaştırılır.

## Klasör yapısı

```
mantar-drl/
├── 04_Kurulum/        Kurulum adımları (README.md) ve sürümleri sabitlenmiş requirements.txt
├── mantar_ortami/     K1 · Simülasyon ortamı (Gymnasium): oda iklimi, substrat, biyoloji, kaynak alt modelleri
├── ajanlar/           K2 · PPO (ve hedeflenen SAC) ajanı
├── rakipler/          K3 · Sabit reçete + PID, kural tabanlı ve ayarlanmış kural kontrolcüleri
├── raporlama/         K4 · Kayıtlardan grafik ve özet tablo üreten betikler
├── analiz/            9. hafta · Karar ölçütleri (doğruluk, F1), istatistik testleri, gecikme, kayıp eğrileri
├── testler/           9. hafta · Sistem entegrasyon testleri (pytest)
├── arayuz/            K5 · Streamlit arayüzü
├── veri/              Gerçek veri setlerini okuyan ve temizleyen modüller (Duman 2024)
├── betikler/          Tek seferlik çalıştırılan betikler (veri temizleme, EDA, demo)
├── belgeler/          Literatür özeti, yöntem dokümanı ve raporlar
├── config.yaml        Tüm parametreler ve kaynakları (kodda sabit değer bulunmaz)
├── seeds.txt          Test tohumları (0–4); seeds_genis.txt: istatistik için 30 senaryo (0–29)
├── egit.py            Eğitim betiği
├── degerlendir.py     Değerlendirme betiği
├── Dockerfile         Docker imajı (Python 3.10, CPU)
├── compose.yaml       Arayüz, testler ve deney servisleri
├── LICENSE            MIT lisansı
└── UCUNCU_TARAF_LISANSLARI.md   Kitaplık ve veri lisansları
```

Kodda sınıf, fonksiyon ve değişken adları Türkçedir (ASCII harflerle: ı→i, ş→s, ğ→g, ü→u, ö→o, ç→c).
Gymnasium arayüzünün parçası olan `reset`, `step`, `action_space`, `observation_space`, `metadata`,
`np_random`, `terminated`, `truncated` adları kütüphane tarafından çağrıldığı için İngilizce kalır.

Eğitim ve değerlendirme kayıtları `runs/` klasörüne yazılır; bu klasör depoya eklenmez.

## Hızlı başlangıç

```
python -m rakipler.ayarlanmis_kural          # ayarlanmış kuralın parametreleri (≈10 dk)
python egit.py --tur istiridye --tohum 0     # PPO eğitimi (200 bin adım ≈4 dk, CPU)
python degerlendir.py                        # bütün yöntemler × 3 tür × 5 test tohumu
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis   # 30 senaryo
python -m analiz.istatistik --cikti degerlendirme_genis   # güven aralıkları ve anlamlılık testleri
python -m analiz.egitim_ozeti                # PPO kayıp eğrileri
python -m analiz.gecikme                     # karar süresi (ms)
python -m pytest                             # sistem entegrasyon testleri
python -m betikler.duman_karsilastir         # simülasyon süreleri ↔ Duman 2024 gerçek veri
python -m analiz.hiperparametre_arama --tur shiitake --deneme 30   # PPO hiperparametre araması (13. hafta)
python egit.py --tur shiitake --tohum 0 --eylem artik   # artık PPO: reçeteye düzeltme öğrenir (13. hafta)
streamlit run arayuz/uygulama.py             # arayüz (http://localhost:8501)
```

## Kurulum ve çalıştırma

Ayrıntılı adımlar için: [04_Kurulum/README.md](04_Kurulum/README.md)

Docker ile arayüzü açmak için `docker compose up --build` yeterlidir (http://localhost:8501).
Testler: `docker compose --profile araclar run --rm testler`

## Durum

- [~] K1 · Simülasyon ortamı (sürüm 0.2: üç tür; parametre kaynakları belgeler/parametre_kaynaklari.md)
- [x] K2 · Eğitim ve değerlendirme hattı (üç türde ayrık ve yalnız iklim PPO, 200 bin adım; 30 senaryoluk değerlendirme)
- [x] K3 · Karşılaştırma modülü (sabit reçete, kural tabanlı, ayarlanmış kural; sonuçlar: belgeler/hafta07/)
- [~] K4 · Raporlama modülü (raporlama/bolum_kaydi.py; özet tablolar degerlendir.py içinde)
- [~] K5 · Etkileşimli arayüz (ilk prototip: döngü izleme, yöntem karşılaştırma, test sonuçları)
- [x] 9. hafta · Karar ölçütleri, istatistiksel karşılaştırma, kayıp ve gecikme ölçümleri, entegrasyon testleri (belgeler/hafta09/)
- [x] 10–11. hafta · Belirlenimci değerlendirme seçimi, duyarlılık analizi, tanı grafikleri (analiz/)
- [x] 12. hafta · Docker Compose, kurulum kılavuzu ve lisans dosyaları

## Lisans

Kod MIT lisansıyla yayımlanmıştır (LICENSE). Kullanılan kitaplıkların ve verinin lisansları: UCUNCU_TARAF_LISANSLARI.md
