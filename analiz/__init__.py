"""9. hafta · İstatistiksel analizler ve sayısal deneyler.

    karar_metrikleri.py  ayrık kararların (hasat, şok) doğruluğu: doğruluk, kesinlik, duyarlılık, F1,
                         hasat zamanlama hatası, şok gecikmesi, ayar noktası izleme hatası
    istatistik.py        yöntemlerin test senaryolarında karşılaştırılması: %95 güven aralığı,
                         eşleştirilmiş testler (Wilcoxon, t), Holm düzeltmesi, etki büyüklüğü
    gecikme.py           karar verme ve simülasyon adımı süreleri (ms)
    egitim_ozeti.py      PPO eğitim kayıpları (değer, politika, entropi, KL, açıklanan varyans)

Sınıflandırma ölçütleri (Accuracy, F1) bu projede bir görüntü sınıflandırıcı için değil, ajanın
ayrık kararları için tanımlanmıştır; tanımlar karar_metrikleri.py'nin başındadır.
"""
