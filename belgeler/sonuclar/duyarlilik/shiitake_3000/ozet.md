| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 37082 ± 2562 | 329 ± 21 | 0.64 ± 0.04 | 1.00 ± 0.00 | 1.81 ± 0.17 | 0.17 ± 0.02 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 39898 ± 2945 | 351 ± 24 | 0.69 ± 0.05 | 1.00 ± 0.00 | 1.61 ± 0.15 | 0.14 ± 0.02 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 41067 ± 3575 | 362 ± 30 | 0.71 ± 0.06 | 1.00 ± 0.00 | 1.62 ± 0.20 | 0.58 ± 0.08 | 0.00 ± 0.00 | 50.2 ± 0.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 40591 ± 2826 | 363 ± 24 | 0.71 ± 0.05 | 0.98 ± 0.01 | 1.61 ± 0.18 | 0.49 ± 0.20 | 0.00 ± 0.00 | 50.5 ± 0.6 | 90 |
| shiitake | sabit_recete | 31218 ± 10601 | 321 ± 86 | 0.63 ± 0.17 | 0.96 ± 0.05 | 4.92 ± 1.75 | 7.34 ± 2.58 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ayarlanmis_kural | 31361 ± 10506 | 310 ± 83 | 0.61 ± 0.16 | 0.98 ± 0.05 | 4.63 ± 1.67 | 7.50 ± 2.65 | 0.00 ± 0.00 | 155 ± 0 | 30 |
| shiitake | ppo_iklim_belirlenimci | 29207 ± 11261 | 298 ± 91 | 0.58 ± 0.18 | 0.95 ± 0.06 | 4.66 ± 1.73 | 6.05 ± 3.15 | 0.00 ± 0.00 | 157 ± 0 | 90 |
| shiitake | ppo_ayrik_belirlenimci | 6824 ± 15941 | 106 ± 156 | 0.21 ± 0.31 | 0.62 ± 0.45 | 123 ± 130 | 10.2 ± 10.3 | 0.00 ± 0.00 | 165 ± 27 | 90 |
| aslan_yelesi | sabit_recete | 6309 ± 2762 | 99.5 ± 22.7 | 0.20 ± 0.04 | 0.99 ± 0.04 | 14.3 ± 3.8 | 35.0 ± 9.4 | 0.00 ± 0.00 | 97.0 ± 0.2 | 30 |
| aslan_yelesi | ayarlanmis_kural | 6839 ± 2572 | 91.0 ± 21.2 | 0.18 ± 0.04 | 0.99 ± 0.04 | 11.4 ± 3.1 | 18.0 ± 4.8 | 0.00 ± 0.00 | 97.0 ± 0.2 | 30 |
| aslan_yelesi | ppo_iklim_belirlenimci | 5681 ± 2041 | 80.0 ± 19.1 | 0.16 ± 0.04 | 0.89 ± 0.03 | 9.60 ± 2.67 | 3.98 ± 1.78 | 0.00 ± 0.00 | 100 ± 0 | 90 |
| aslan_yelesi | ppo_ayrik_belirlenimci | -3418 ± 957 | 0.26 ± 0.39 | 0.00 ± 0.00 | 0.33 ± 0.47 | 1002 ± 305 | 254 ± 79 | 0.00 ± 0.00 | 120 ± 0 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).
shiitake / ppo_ayrik_belirlenimci: 30 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo_ayrik_belirlenimci: 60 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.30 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.3 ± 1.4 | 1.24 ± 0.04 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.15 ± 0.07 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.8 ± 3.4 | 1.81 ± 0.04 |
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.45 ± 0.12 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 0.98 | 0.98 | 0.98 | 0.98 | 0.35 ± 0.13 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.75 ± 0.15 | 0.02 ± 0.00 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.74 ± 1.13 | 1.24 ± 0.02 |
| shiitake | ppo_ayrik_belirlenimci | 0.48 | 0.48 | 0.48 | 0.48 | 3.93 ± 3.10 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.29 ± 1.96 | 1.81 ± 0.03 |
| aslan_yelesi | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.14 ± 0.00 | 1.40 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.13 ± 0.00 | 1.07 ± 0.09 | 0.02 ± 0.00 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.00 ± 1.68 | 2.40 ± 3.18 | 0.11 ± 0.00 | 11.1 ± 3.2 | 1.25 ± 0.04 |
| aslan_yelesi | ppo_ayrik_belirlenimci | 0.00 | 0.00 | 0.00 | 0.00 | 8.00 ± 0.00 | 0.00 ± 0.00 | 473 ± 16 | 0.11 ± 0.00 | 5.39 ± 3.07 | 1.81 ± 0.03 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
