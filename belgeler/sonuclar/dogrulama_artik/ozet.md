| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 37165 ± 1704 | 329 ± 14 | 0.65 ± 0.03 | 1.00 ± 0.00 | 1.80 ± 0.08 | 0.16 ± 0.01 | 0.00 ± 0.00 | 50.0 ± 0.1 | 10 |
| istiridye | ayarlanmis_kural | 40807 ± 951 | 359 ± 8 | 0.70 ± 0.02 | 1.00 ± 0.00 | 1.56 ± 0.03 | 0.13 ± 0.01 | 0.00 ± 0.00 | 50.0 ± 0.1 | 10 |
| istiridye | ppo_iklim_belirlenimci | 41087 ± 3550 | 362 ± 29 | 0.71 ± 0.06 | 1.00 ± 0.00 | 1.61 ± 0.21 | 0.56 ± 0.07 | 0.00 ± 0.00 | 50.1 ± 0.1 | 30 |
| istiridye | ppo_artik_belirlenimci | 39262 ± 1870 | 347 ± 15 | 0.68 ± 0.03 | 1.00 ± 0.00 | 1.73 ± 0.10 | 0.25 ± 0.10 | 0.00 ± 0.00 | 50.0 ± 0.1 | 30 |
| shiitake | sabit_recete | 31176 ± 12739 | 317 ± 109 | 0.62 ± 0.21 | 0.97 ± 0.00 | 5.22 ± 2.11 | 7.76 ± 3.14 | 0.00 ± 0.00 | 157 ± 0 | 10 |
| shiitake | ayarlanmis_kural | 31615 ± 12739 | 317 ± 109 | 0.62 ± 0.21 | 0.97 ± 0.00 | 4.81 ± 1.95 | 7.82 ± 3.14 | 0.00 ± 0.00 | 157 ± 0 | 10 |
| shiitake | ppo_iklim_belirlenimci | 27203 ± 11322 | 285 ± 100 | 0.56 ± 0.20 | 0.94 ± 0.02 | 4.99 ± 1.87 | 6.58 ± 3.47 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_artik_belirlenimci | 30732 ± 12135 | 313 ± 104 | 0.61 ± 0.20 | 0.97 ± 0.00 | 5.20 ± 2.03 | 7.31 ± 3.07 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| aslan_yelesi | sabit_recete | 6871 ± 2924 | 103 ± 24 | 0.20 ± 0.05 | 1.00 ± 0.00 | 13.7 ± 3.6 | 33.5 ± 8.8 | 0.00 ± 0.00 | 97.0 ± 0.1 | 10 |
| aslan_yelesi | ayarlanmis_kural | 7424 ± 2700 | 95.0 ± 22.5 | 0.19 ± 0.04 | 1.00 ± 0.00 | 10.9 ± 2.8 | 17.0 ± 4.5 | 0.00 ± 0.00 | 97.0 ± 0.1 | 10 |
| aslan_yelesi | ppo_iklim_belirlenimci | 5993 ± 2273 | 82.3 ± 21.3 | 0.16 ± 0.04 | 0.90 ± 0.01 | 9.39 ± 2.86 | 4.01 ± 2.02 | 0.00 ± 0.00 | 100 ± 0 | 30 |
| aslan_yelesi | ppo_artik_belirlenimci | 6720 ± 2915 | 97.5 ± 23.8 | 0.19 ± 0.05 | 0.99 ± 0.04 | 13.0 ± 3.4 | 26.3 ± 8.0 | 0.00 ± 0.00 | 97.0 ± 0.1 | 30 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.70 ± 0.67 | 3.07 ± 0.64 | 0.10 ± 0.00 | 3.34 ± 0.07 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.70 ± 0.67 | 3.07 ± 0.64 | 0.11 ± 0.00 | 2.46 ± 0.08 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.47 ± 0.57 | 3.16 ± 0.65 | 0.11 ± 0.00 | 11.3 ± 1.4 | 1.22 ± 0.04 |
| istiridye | ppo_artik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.70 ± 0.65 | 3.07 ± 0.62 | 0.11 ± 0.00 | 3.69 ± 0.89 | 1.22 ± 0.01 |
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.47 ± 0.06 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.77 ± 0.08 | 0.02 ± 0.00 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.75 ± 1.14 | 1.22 ± 0.01 |
| shiitake | ppo_artik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 2.35 ± 0.69 | 1.24 ± 0.04 |
| aslan_yelesi | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 3.70 ± 1.57 | 1.60 ± 1.26 | 0.14 ± 0.00 | 1.40 ± 0.02 | 0.02 ± 0.00 |
| aslan_yelesi | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 3.70 ± 1.57 | 1.60 ± 1.26 | 0.13 ± 0.00 | 1.07 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.30 ± 1.88 | 2.60 ± 1.59 | 0.11 ± 0.00 | 11.2 ± 3.3 | 1.23 ± 0.02 |
| aslan_yelesi | ppo_artik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 3.70 ± 1.51 | 1.60 ± 1.22 | 0.13 ± 0.00 | 2.49 ± 0.97 | 1.23 ± 0.04 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
