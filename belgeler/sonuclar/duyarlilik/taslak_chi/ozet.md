| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 36371 ± 2857 | 328 ± 22 | 0.64 ± 0.04 | 1.00 ± 0.02 | 2.16 ± 0.20 | 0.18 ± 0.02 | 0.00 ± 0.00 | 59.2 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 39125 ± 3286 | 350 ± 26 | 0.69 ± 0.05 | 1.00 ± 0.02 | 1.92 ± 0.19 | 0.15 ± 0.02 | 0.00 ± 0.00 | 59.1 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 40343 ± 3820 | 360 ± 30 | 0.71 ± 0.06 | 1.00 ± 0.02 | 1.87 ± 0.22 | 0.59 ± 0.08 | 0.00 ± 0.00 | 59.2 ± 0.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 39817 ± 3222 | 362 ± 25 | 0.71 ± 0.05 | 0.98 ± 0.02 | 1.89 ± 0.21 | 0.52 ± 0.20 | 0.00 ± 0.00 | 59.5 ± 0.7 | 90 |
| shiitake | sabit_recete | 29129 ± 9972 | 301 ± 80 | 0.59 ± 0.16 | 0.97 ± 0.05 | 5.26 ± 1.85 | 7.87 ± 2.74 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ayarlanmis_kural | 29450 ± 9989 | 299 ± 80 | 0.59 ± 0.16 | 0.97 ± 0.05 | 4.88 ± 1.72 | 7.98 ± 2.77 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_iklim_belirlenimci | 23626 ± 9130 | 265 ± 81 | 0.52 ± 0.16 | 0.91 ± 0.05 | 5.63 ± 2.13 | 7.44 ± 4.05 | 0.00 ± 0.00 | 166 ± 1 | 90 |
| shiitake | ppo_ayrik_belirlenimci | 2423 ± 9589 | 88.6 ± 130.7 | 0.17 ± 0.26 | 0.55 ± 0.42 | 140 ± 153 | 10.7 ± 11.0 | 0.00 ± 0.00 | 172 ± 23 | 90 |
| aslan_yelesi | sabit_recete | 6266 ± 2757 | 99.9 ± 22.8 | 0.20 ± 0.04 | 0.99 ± 0.04 | 14.3 ± 3.8 | 35.1 ± 9.4 | 0.00 ± 0.00 | 97.3 ± 0.2 | 30 |
| aslan_yelesi | ayarlanmis_kural | 2155 ± 1729 | 60.5 ± 14.6 | 0.12 ± 0.03 | 0.98 ± 0.00 | 21.5 ± 5.9 | 36.2 ± 9.9 | 0.00 ± 0.00 | 120 ± 0 | 30 |
| aslan_yelesi | ppo_iklim_belirlenimci | 2289 ± 1378 | 51.6 ± 12.6 | 0.10 ± 0.02 | 0.88 ± 0.05 | 16.4 ± 4.6 | 4.02 ± 1.75 | 0.00 ± 0.00 | 120 ± 0 | 90 |
| aslan_yelesi | ppo_ayrik_belirlenimci | -3424 ± 953 | 0.24 ± 0.35 | 0.00 ± 0.00 | 0.33 ± 0.47 | 1058 ± 267 | 267 ± 70 | 0.02 ± 0.03 | 120 ± 0 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).
shiitake / ppo_ayrik_belirlenimci: 30 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo_ayrik_belirlenimci: 60 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.33 ± 0.12 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.01 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.42 ± 0.12 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.6 ± 2.0 | 1.24 ± 0.04 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.16 ± 0.08 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.7 ± 3.0 | 1.81 ± 0.05 |
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.13 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.45 ± 0.12 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.15 ± 0.05 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.75 ± 0.14 | 0.02 ± 0.00 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.14 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.73 ± 1.26 | 1.25 ± 0.03 |
| shiitake | ppo_ayrik_belirlenimci | 0.02 | 0.02 | 0.02 | 0.02 | 4.26 ± 2.76 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.55 ± 1.99 | 1.84 ± 0.06 |
| aslan_yelesi | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.03 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.14 ± 0.00 | 1.40 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.10 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.13 ± 0.00 | 1.00 ± 0.08 | 0.02 ± 0.00 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.00 ± 1.68 | 2.40 ± 3.18 | 0.10 ± 0.00 | 13.5 ± 5.0 | 1.25 ± 0.03 |
| aslan_yelesi | ppo_ayrik_belirlenimci | 0.00 | 0.00 | 0.00 | 0.00 | 8.00 ± 0.00 | 0.00 ± 0.00 | 887 ± 179 | 0.11 ± 0.00 | 5.87 ± 3.73 | 1.81 ± 0.04 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
