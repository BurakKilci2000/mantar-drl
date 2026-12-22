| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_uzun | 21858 ± 11753 | 261 ± 104 | 0.51 ± 0.20 | 0.86 ± 0.08 | 6.45 ± 3.63 | 4.78 ± 2.79 | 0.01 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_iklim_uzun_belirlenimci | 24690 ± 10804 | 278 ± 96 | 0.54 ± 0.19 | 0.89 ± 0.07 | 5.03 ± 2.10 | 3.34 ± 1.46 | 0.00 ± 0.00 | 157 ± 0 | 30 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_uzun | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.35 ± 1.06 | 1.49 ± 0.22 |
| shiitake | ppo_iklim_uzun_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 6.91 ± 1.21 | 1.24 ± 0.02 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
