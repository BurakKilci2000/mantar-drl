# 9. hafta: istatistiksel analizler ve sayısal deneyler

Ödev: metrik ölçümleri (Accuracy, F1-score, Loss, gecikme süreleri vb.) ve sistem entegrasyon testleri.

Bu proje bir sınıflandırıcı değil, bir pekiştirmeli öğrenme ajanıdır. Bu yüzden ölçütler şöyle uyarlandı:

| Ödevdeki ölçüt | Bu projedeki karşılığı | Dosya |
|---|---|---|
| Accuracy, F1 | Ajanın ayrık kararlarının doğruluğu: her hasat dalgası doğru pencerede (optimum yaş ± 1 gün) mi hasat edildi; doğruluk, kesinlik, duyarlılık, F1, hasat zamanlama hatası (gün); şok için erken şok sayısı ve şok gecikmesi | `analiz/karar_metrikleri.py` |
| Loss | PPO eğitimindeki değer kaybı, politika kaybı, entropi, KL ıraksaması, açıklanan varyans | `egit.py` (progress.csv), `analiz/egitim_ozeti.py` |
| Gecikme | Bir kararın süresi (ms), simülasyon adımının süresi, bir döngünün süresi | `analiz/gecikme.py` |
| İstatistiksel analiz | 30 test senaryosu; %95 bootstrap güven aralığı; eşleştirilmiş Wilcoxon testi, Holm düzeltmesi, Cohen d_z | `analiz/istatistik.py` |
| Entegrasyon testleri | 34 pytest testi: ortam → politika → değerlendirme → istatistik → arayüz | `testler/` |

## Bu klasördeki dosyalar

- `ozet.md`, `ozet.csv`: yöntem × tür, 30 test senaryosu; ekonomik ölçütler ve karar ölçütleri
- `istatistik.md`, `istatistik_gu.csv`, `istatistik_karsilastirma.csv`: güven aralıkları ve sabit reçeteye göre anlamlılık testleri
- `karsilastirma.png`, `dagilim_net_kazanc_tl.png`, `dagilim_kwh_kg.png`: yöntem karşılaştırması
- `hasat_yaslari.png`: yapılan hasatların meyve yaşı dağılımı ve doğru hasat penceresi
- `kayiplar.png`, `egitim_ozeti.md`, `egitim_ozeti.csv`: PPO kayıp eğrileri (3 tür × 3 eğitim tohumu, 200 bin adım)
- `gecikme.md`: karar ve simülasyon adımı süreleri

**Çalıştırma ortamı (30.11.2026):** Windows, Intel 10. nesil dizüstü işlemci (CPU), Python 3.10.9, PyTorch 2.3.1,
Stable-Baselines3 2.3.2, Gymnasium 0.29.1, NumPy 1.26.4, SciPy 1.13.1. PPO eğitimi işlemcide yapıldı (her eğitim ≈6 dk).
Aynı komutlar başka bir PyTorch sürümüyle çalıştırıldığında PPO sonuçları değişebilir; kural tabanlı yöntemlerin sonuçları aynı çıkar.

## Yeniden üretmek için

```
python -m pytest                                          # 34 test (≈1 dk)
python egit.py --tur istiridye --tohum 0                  # 3 tür × tohum 0, 1, 2 (her biri ≈6 dk)
python degerlendir.py --tohum-dosyasi seeds_genis.txt --cikti degerlendirme_genis
python -m analiz.istatistik --cikti degerlendirme_genis
python -m analiz.egitim_ozeti
python -m analiz.gecikme
```

## Bulgular

**1. Ayarlanmış kural, sabit reçeteden anlamlı olarak daha iyi.** Üç türde de net kazanç farkı anlamlıdır
(Holm düzeltmeli p < 0,001). İstiridyede ortalama fark +1.469 TL (%95 GA 1.198–1.723), shiitakede +394 TL
(322–444), aslan yelesinde +315 TL (293–332). Enerji yoğunluğu da üç türde düşüyor (−0,20, −0,38 ve −0,34 kWh/kg).
7. haftada 5 senaryoyla görülen sıralama 30 senaryoda da korunuyor ve artık güven aralığıyla raporlanabiliyor.
Ayarlanmamış kural ise istiridyede sabit reçeteden kötü (−1.923 TL); shiitake ve aslan yelesinde fark anlamlı değil.

**2. PPO istiridyede sabit reçetenin gerisinde.** Net kazanç 14.928 TL (%95 GA 14.339–15.483), sabit reçeteye
göre fark −2.425 TL (−2.926 ile −1.964; p < 0,001; d_z = −1,75). Hasat 12 kg daha az, kalite 0,92, enerji yoğunluğu
0,21 kWh/kg daha yüksek. Karar ölçütleri farkın kaynağını gösteriyor: dalgaların %83'ü doğru pencerede hasat ediliyor
(F1 = 0,83), ortalama zamanlama hatası 0,65 gün; hasatlar optimum yaşın iki yanına yayılıyor (bkz. `hasat_yaslari.png`).
PPO ayrıca bölüm başına ortalama 17 erken şok veriyor (kurallarda 1,7).

**3. PPO shiitake ve aslan yelesinde hasat ve şok kararlarını öğrenemedi.** İki türde de net kazanç negatif
(−4.030 ve −4.171 TL), hasat doğruluğu ve F1 = 0. Shiitakede 90 bölümün 84'ünde hiç hasat yok: ajan şoku, hazır
olduktan ortalama 1.870 saat (≈78 gün) sonra veriyor, yani neredeyse hiç vermiyor ve bölüm 200 günlük süre sınırında
bitiyor. Aslan yelesinde 90 bölümün 28'inde hasat yok; şok ≈15 gün gecikiyor ve oluşan dalgalar büyüme başlar başlamaz
(meyve yaşı ≈0 gün, zamanlama hatası ≈8 gün) hasat ediliyor. Sebep: şok ve hasat kararları sürekli bir çıktının sıfırla
eşiklenmesiyle veriliyor (`ajanlar/sarmalayici.py`). Örneklemeli politika, 7–8 gün (42–48 karar adımı) boyunca art
arda "bekle" deyip ardından hasat etmeyi keşfedemiyor.

**4. Kayıp eğrileri bu yerel optimumu doğruluyor.** Shiitake ve aslan yelesinde bölüm ödülü −43 ile −56 arasında
düzleşiyor, değer kaybı sıfıra iniyor ve açıklanan varyans 1'e yaklaşıyor: critic kötü politikanın getirisini çok iyi
tahmin ediyor, yani ajan yakınsamış ama yanlış yere. Shiitakede açıklanan varyans 0,53–0,90 arasında dalgalanıyor ve bir
tohumda KL ıraksaması bir güncellemede ≈0,54'e sıçrıyor. İstiridyede ödül 200 bin adımın sonunda hâlâ artıyor (111–144);
değer kaybındaki sıçramalar ajanın daha yüksek getirili davranışlar bulduğu dönemlere denk geliyor.

**5. Gecikme ihmal edilebilir.** Kural yöntemleri bir kararı ≈0,02 ms'de, PPO ≈0,33 ms'de (en kötü durumda 2,2 ms)
veriyor; bir simülasyon adımı ≈0,45 ms. Karar aralığı 4 saat olduğundan gerçek zaman kısıtı yok; PPO politikası küçük
bir gömülü cihazda çalıştırılabilecek boyutta.

**6. Ek gözlemler.**
- Kural yöntemleri de istiridyede bölüm başına ≈1,7, aslan yelesinde ≈4 erken şok veriyor: kolonizasyonu gürültülü
  gözledikleri için eşik gerçekte geçilmeden şok veriyorlar. Ölçüt, gözlem gürültüsünün etkisini görünür kıldı.
- PPO'nun nem izleme hatası (istiridyede RMSE ≈ %15) kural yöntemlerinden (%2,4–3,3) çok yüksek. Bu alt katmanın hatası
  değil: ajan odanın ulaşamayacağı nem ayar noktaları istiyor.
- PPO'nun üç eğitim tohumu arasında istiridyede net kazanç farkı ≈850 TL (std 449 TL), aslan yelesinde ≈1.270 TL.
  Tek tohumla rapor vermek yanıltıcı olur.
- Aynı kod bulutta (PyTorch 2.15) çalıştırıldığında kural sonuçları birebir aynı çıktı; PPO'da sayılar değişti
  (istiridye 13.906 TL, shiitakede şok erteleme yerine hemen hasat) ama başarısızlık nedeni aynıydı.
- Shiitakede bazı karar ölçütleri yalnız dalga oluşan az sayıdaki senaryoda hesaplanabildiği için `istatistik.md`
  bu satırları "yetersiz örnek (n < 6)" diye işaretler.

## Sonraki adımlar (10. hafta ve sonrası)

1. Ayrık kararlar için ayrı çıktı: hasat ve şoku sürekli eşik yerine Bernoulli/MultiDiscrete başla vermek,
   başlangıç olasılığını "bekle" yönünde ayarlamak.
2. Karşılaştırma deneyi: yalnız iklimi öğrenen PPO + kurala dayalı şok ve hasat. Böylece iklim kontrolünün katkısı
   karar sorunundan ayrılır.
3. İstiridyede daha uzun eğitim (ödül hâlâ artıyor).
4. Fiyat parametresinin (config.yaml → ekonomi.mantar_tl_kg = 60, geçici) hal verisine göre güncellenmesi.
