| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 570 ± 266 | 33.5 ± 2.6 | 0.07 ± 0.01 | 0.81 ± 0.02 | 20.3 ± 2.1 | 1.74 ± 0.21 | 0.00 ± 0.00 | 56.7 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 16367 ± 2094 | 177 ± 20 | 0.35 ± 0.04 | 0.89 ± 0.00 | 3.50 ± 0.52 | 0.29 ± 0.05 | 0.00 ± 0.00 | 54.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 27203 ± 4390 | 305 ± 40 | 0.60 ± 0.08 | 0.81 ± 0.04 | 2.14 ± 0.41 | 0.70 ± 0.11 | 0.00 ± 0.00 | 56.7 ± 1.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 25574 ± 4477 | 300 ± 28 | 0.59 ± 0.06 | 0.78 ± 0.07 | 2.24 ± 0.30 | 0.62 ± 0.23 | 0.00 ± 0.00 | 58.0 ± 1.9 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.06 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.32 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.11 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.10 ± 0.03 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.7 ± 1.9 | 1.22 ± 0.03 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.36 ± 0.21 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 12.0 ± 3.3 | 1.78 ± 0.05 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
