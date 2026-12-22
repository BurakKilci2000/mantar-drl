| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | sabit_recete | 29041 ± 9944 | 303 ± 81 | 0.59 ± 0.16 | 0.96 ± 0.05 | 5.22 ± 1.83 | 7.79 ± 2.71 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ayarlanmis_kural | 29373 ± 9948 | 301 ± 81 | 0.59 ± 0.16 | 0.96 ± 0.05 | 4.84 ± 1.71 | 7.90 ± 2.75 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_iklim_belirlenimci | 25452 ± 9886 | 274 ± 83 | 0.54 ± 0.16 | 0.92 ± 0.06 | 5.05 ± 1.85 | 6.61 ± 3.45 | 0.00 ± 0.00 | 157 ± 0 | 90 |
| shiitake | ppo_iklim_uzun | 20391 ± 9037 | 250 ± 75 | 0.49 ± 0.15 | 0.85 ± 0.09 | 6.00 ± 2.22 | 4.37 ± 1.78 | 0.01 ± 0.00 | 157 ± 0 | 90 |
| shiitake | ppo_iklim_uzun_belirlenimci | 22673 ± 8920 | 262 ± 74 | 0.51 ± 0.15 | 0.87 ± 0.08 | 5.03 ± 1.74 | 3.21 ± 1.25 | 0.00 ± 0.00 | 157 ± 0 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.45 ± 0.12 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.18 ± 0.07 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.75 ± 0.14 | 0.02 ± 0.00 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.73 ± 1.14 | 1.32 ± 0.17 |
| shiitake | ppo_iklim_uzun | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.32 ± 1.08 | 1.39 ± 0.04 |
| shiitake | ppo_iklim_uzun_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 6.92 ± 1.20 | 1.22 ± 0.03 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
