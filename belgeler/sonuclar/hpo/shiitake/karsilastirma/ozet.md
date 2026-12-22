| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_belirlenimci | 27203 ± 11322 | 285 ± 100 | 0.56 ± 0.20 | 0.94 ± 0.02 | 4.99 ± 1.87 | 6.58 ± 3.47 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_iklim_hpo_belirlenimci | 24336 ± 11995 | 272 ± 104 | 0.53 ± 0.20 | 0.91 ± 0.05 | 6.04 ± 3.61 | 4.61 ± 2.49 | 0.00 ± 0.00 | 161 ± 5 | 30 |
| shiitake | ppo_iklim_kontrol_belirlenimci | 16053 ± 10298 | 214 ± 98 | 0.42 ± 0.19 | 0.83 ± 0.06 | 8.19 ± 4.65 | 5.98 ± 2.80 | 0.02 ± 0.03 | 157 ± 0 | 30 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.75 ± 1.14 | 1.24 ± 0.06 |
| shiitake | ppo_iklim_hpo_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 5.95 ± 2.49 | 1.24 ± 0.06 |
| shiitake | ppo_iklim_kontrol_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.01 | 3.46 ± 0.86 | 1.27 ± 0.17 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
