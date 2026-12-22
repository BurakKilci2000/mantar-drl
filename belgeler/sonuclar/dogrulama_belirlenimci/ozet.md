| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | ppo_ayrik | 38427 ± 3514 | 348 ± 29 | 0.68 ± 0.06 | 0.98 ± 0.02 | 1.91 ± 0.23 | 0.64 ± 0.15 | 0.01 ± 0.01 | 50.3 ± 0.8 | 30 |
| istiridye | ppo_iklim | 39653 ± 3251 | 354 ± 27 | 0.69 ± 0.05 | 1.00 ± 0.00 | 2.03 ± 0.24 | 0.75 ± 0.13 | 0.01 ± 0.01 | 50.2 ± 0.2 | 30 |
| istiridye | ppo_ayrik_belirlenimci | 41168 ± 864 | 369 ± 7 | 0.72 ± 0.01 | 0.98 ± 0.01 | 1.57 ± 0.10 | 0.47 ± 0.18 | 0.00 ± 0.00 | 50.5 ± 0.7 | 30 |
| istiridye | ppo_iklim_belirlenimci | 41087 ± 3550 | 362 ± 29 | 0.71 ± 0.06 | 1.00 ± 0.00 | 1.61 ± 0.21 | 0.56 ± 0.07 | 0.00 ± 0.00 | 50.1 ± 0.1 | 30 |
| shiitake | ppo_ayrik | 1481 ± 8938 | 72.9 ± 113.6 | 0.14 ± 0.22 | 0.56 ± 0.43 | 129 ± 142 | 21.0 ± 19.5 | 0.00 ± 0.00 | 165 ± 27 | 30 |
| shiitake | ppo_iklim | 16955 ± 10627 | 237 ± 105 | 0.46 ± 0.21 | 0.83 ± 0.02 | 8.66 ± 4.56 | 8.59 ± 4.98 | 0.01 ± 0.00 | 158 ± 0 | 30 |
| shiitake | ppo_ayrik_belirlenimci | 2744 ± 10314 | 89.6 ± 137.9 | 0.18 ± 0.27 | 0.55 ± 0.42 | 126 ± 140 | 10.5 ± 11.0 | 0.00 ± 0.00 | 166 ± 27 | 30 |
| shiitake | ppo_iklim_belirlenimci | 27203 ± 11322 | 285 ± 100 | 0.56 ± 0.20 | 0.94 ± 0.02 | 4.99 ± 1.87 | 6.58 ± 3.47 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| aslan_yelesi | ppo_ayrik | -2594 ± 424 | 0.79 ± 0.61 | 0.00 ± 0.00 | 0.66 ± 0.47 | 586 ± 178 | 112 ± 49 | 0.03 ± 0.04 | 99.7 ± 15.0 | 30 |
| aslan_yelesi | ppo_iklim | 3900 ± 2073 | 70.5 ± 20.6 | 0.14 ± 0.04 | 0.84 ± 0.02 | 12.5 ± 4.4 | 6.57 ± 2.81 | 0.00 ± 0.00 | 100 ± 0 | 30 |
| aslan_yelesi | ppo_ayrik_belirlenimci | -3423 ± 983 | 0.26 ± 0.40 | 0.00 ± 0.00 | 0.33 ± 0.48 | 1062 ± 442 | 258 ± 108 | 0.00 ± 0.00 | 120 ± 0 | 30 |
| aslan_yelesi | ppo_iklim_belirlenimci | 5993 ± 2273 | 82.3 ± 21.3 | 0.16 ± 0.04 | 0.90 ± 0.01 | 9.39 ± 2.86 | 4.01 ± 2.02 | 0.00 ± 0.00 | 100 ± 0 | 30 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).
shiitake / ppo_ayrik: 10 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
shiitake / ppo_ayrik_belirlenimci: 10 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo_ayrik: 10 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo_ayrik_belirlenimci: 20 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | ppo_ayrik | 1.00 | 1.00 | 1.00 | 1.00 | 0.22 ± 0.11 | 1.63 ± 0.81 | 3.24 ± 0.83 | 0.11 ± 0.00 | 12.2 ± 0.9 | 2.06 ± 0.08 |
| istiridye | ppo_iklim | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.47 ± 0.94 | 3.02 ± 0.69 | 0.11 ± 0.00 | 11.1 ± 1.1 | 1.40 ± 0.07 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.16 ± 0.06 | 1.57 ± 0.82 | 3.16 ± 0.74 | 0.11 ± 0.00 | 11.8 ± 3.4 | 1.80 ± 0.09 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.47 ± 0.57 | 3.16 ± 0.65 | 0.11 ± 0.00 | 11.3 ± 1.4 | 1.23 ± 0.05 |
| shiitake | ppo_ayrik | 0.28 | 0.28 | 0.28 | 0.28 | 4.04 ± 3.05 | 0.00 ± 0.00 | 0.13 ± 0.41 | 0.11 ± 0.00 | 6.93 ± 1.68 | 2.06 ± 0.04 |
| shiitake | ppo_iklim | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 5.51 ± 0.61 | 1.39 ± 0.03 |
| shiitake | ppo_ayrik_belirlenimci | 0.00 | 0.00 | 0.00 | 0.00 | 4.29 ± 2.78 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.25 ± 2.00 | 1.77 ± 0.02 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.75 ± 1.14 | 1.22 ± 0.02 |
| aslan_yelesi | ppo_ayrik | 0.00 | 0.00 | 0.00 | 0.00 | 7.99 ± 0.03 | 0.27 ± 0.52 | 54.8 ± 62.7 | 0.10 ± 0.00 | 9.42 ± 4.00 | 2.06 ± 0.04 |
| aslan_yelesi | ppo_iklim | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.17 ± 1.60 | 2.00 ± 1.89 | 0.11 ± 0.00 | 11.2 ± 0.9 | 1.40 ± 0.05 |
| aslan_yelesi | ppo_ayrik_belirlenimci | 0.00 | 0.00 | 0.00 | 0.00 | 8.00 ± 0.00 | 0.00 ± 0.00 | 474 ± 10 | 0.11 ± 0.00 | 5.41 ± 3.09 | 1.79 ± 0.07 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.30 ± 1.88 | 2.60 ± 1.59 | 0.11 ± 0.00 | 11.2 ± 3.3 | 1.54 ± 0.51 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
