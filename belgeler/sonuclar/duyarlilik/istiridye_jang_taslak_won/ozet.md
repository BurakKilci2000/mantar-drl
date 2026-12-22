| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 30638 ± 2612 | 281 ± 21 | 0.55 ± 0.04 | 0.99 ± 0.02 | 2.41 ± 0.23 | 0.21 ± 0.03 | 0.00 ± 0.00 | 56.7 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 35487 ± 3043 | 321 ± 26 | 0.63 ± 0.05 | 0.98 ± 0.00 | 1.91 ± 0.20 | 0.16 ± 0.02 | 0.00 ± 0.00 | 54.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 37161 ± 4122 | 338 ± 34 | 0.66 ± 0.07 | 0.98 ± 0.02 | 1.92 ± 0.28 | 0.63 ± 0.08 | 0.00 ± 0.00 | 56.8 ± 1.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 36948 ± 3071 | 344 ± 24 | 0.67 ± 0.05 | 0.96 ± 0.02 | 1.94 ± 0.23 | 0.54 ± 0.21 | 0.00 ± 0.00 | 57.8 ± 1.5 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.06 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.32 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.11 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.11 ± 0.03 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.8 ± 1.8 | 1.22 ± 0.04 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.25 ± 0.13 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.7 ± 3.1 | 1.78 ± 0.05 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
