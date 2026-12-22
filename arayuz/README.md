# K5 · Streamlit arayüzü

```
streamlit run arayuz/uygulama.py
```
Tarayıcıda http://localhost:8501 açılır. Simülasyon arayüzün içinde çalışır (bir döngü < 1 s).

Sekmeler:
- **Döngüyü izle**: tür, senaryo (tohum) ve yöntem seçilir; oda iklimi, ayar noktaları, evreler, şok ve hasat
  kararları, kolonizasyon ve biyokütle grafikte; zaman kaydırıcısı ve ▶ Oynat ile adım adım izlenir.
- **Yöntemleri karşılaştır**: aynı senaryoda seçilen yöntemlerin özet tablosu, sabit reçeteye göre fark,
  birikimli hasat ve kazanç eğrileri.
- **Test sonuçları**: 30 test senaryosundaki değerlendirmeler (ana karşılaştırma, artık PPO, shiitake 600 bin adım);
  ortalama ve %95 güven aralığı, ayarlanmış kurala ya da sabit reçeteye göre eşleştirilmiş farklar. Altında
  doğrulama senaryolarında verilen kararlar (değerlendirme biçimi, hiperparametre araması, kademe tanısı).
- **Model hakkında**: türün parametreleri, kaynakları ve PPO yöntemleri.

Yöntemler: sabit reçete, kural tabanlı, ayarlanmış kural, yalnız iklim PPO, ayrık PPO, artık PPO ve eşikleme
(ilk tasarım). PPO modelleri önce `runs/<yöntem>/<tür>/<tohum>/model.zip`, yoksa depodaki `modeller/` altında
aranır; eğitim tohumu yan çubuktan seçilir. Değerlendirme biçimi doğrulamada seçilen biçimdir (Tablo 3.3): yalnız
iklim ve artık PPO belirlenimci, ayrık PPO aslan yelesinde örneklemeli, diğer türlerde belirlenimci.
Test sonuçları önce `runs/`, yoksa `belgeler/sonuclar/` altından okunur.
