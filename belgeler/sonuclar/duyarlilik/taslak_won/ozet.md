| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 36649 ± 2840 | 332 ± 22 | 0.65 ± 0.04 | 0.99 ± 0.02 | 2.04 ± 0.19 | 0.17 ± 0.02 | 0.00 ± 0.00 | 56.7 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 39732 ± 2873 | 357 ± 24 | 0.70 ± 0.05 | 0.98 ± 0.00 | 1.72 ± 0.16 | 0.14 ± 0.02 | 0.00 ± 0.00 | 54.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 40168 ± 3676 | 364 ± 29 | 0.71 ± 0.06 | 0.98 ± 0.02 | 1.78 ± 0.21 | 0.58 ± 0.08 | 0.00 ± 0.00 | 56.8 ± 1.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 39898 ± 3085 | 361 ± 25 | 0.71 ± 0.05 | 0.98 ± 0.02 | 1.82 ± 0.22 | 0.52 ± 0.20 | 0.00 ± 0.00 | 57.2 ± 1.6 | 90 |
| shiitake | sabit_recete | 29122 ± 9965 | 301 ± 80 | 0.59 ± 0.16 | 0.96 ± 0.05 | 5.25 ± 1.84 | 7.83 ± 2.72 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ayarlanmis_kural | 29445 ± 9979 | 300 ± 80 | 0.59 ± 0.16 | 0.96 ± 0.05 | 4.86 ± 1.71 | 7.94 ± 2.76 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo_iklim_belirlenimci | 22973 ± 8971 | 269 ± 81 | 0.53 ± 0.16 | 0.87 ± 0.05 | 5.25 ± 2.01 | 6.88 ± 3.76 | 0.00 ± 0.00 | 159 ± 0 | 90 |
| shiitake | ppo_ayrik_belirlenimci | 2524 ± 9712 | 89.0 ± 131.0 | 0.17 ± 0.26 | 0.50 ± 0.36 | 131 ± 142 | 10.2 ± 10.4 | 0.00 ± 0.00 | 169 ± 24 | 90 |
| aslan_yelesi | sabit_recete | 6267 ± 2755 | 100 ± 23 | 0.20 ± 0.04 | 0.99 ± 0.04 | 14.3 ± 3.8 | 34.9 ± 9.3 | 0.00 ± 0.00 | 97.1 ± 0.2 | 30 |
| aslan_yelesi | ayarlanmis_kural | 6831 ± 2570 | 91.6 ± 21.3 | 0.18 ± 0.04 | 0.99 ± 0.04 | 11.4 ± 3.1 | 17.9 ± 4.8 | 0.00 ± 0.00 | 97.1 ± 0.2 | 30 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1728 ± 1223 | 52.1 ± 12.6 | 0.10 ± 0.02 | 0.79 ± 0.04 | 16.3 ± 4.7 | 3.97 ± 1.71 | 0.00 ± 0.00 | 120 ± 0 | 90 |
| aslan_yelesi | ppo_ayrik_belirlenimci | -3431 ± 949 | 0.24 ± 0.36 | 0.00 ± 0.00 | 0.26 ± 0.37 | 1052 ± 268 | 265 ± 70 | 0.02 ± 0.02 | 120 ± 0 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).
shiitake / ppo_ayrik_belirlenimci: 30 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo_ayrik_belirlenimci: 60 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.06 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.32 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.11 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.13 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.11 ± 0.03 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.8 ± 1.8 | 1.24 ± 0.03 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.08 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.8 ± 3.1 | 1.86 ± 0.07 |
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.14 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.45 ± 0.12 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.16 ± 0.06 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.75 ± 0.14 | 0.02 ± 0.00 |
| shiitake | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.09 ± 0.02 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 4.71 ± 1.14 | 1.27 ± 0.05 |
| shiitake | ppo_ayrik_belirlenimci | 0.03 | 0.03 | 0.03 | 0.03 | 4.21 ± 2.72 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.11 ± 0.00 | 7.39 ± 1.96 | 1.83 ± 0.07 |
| aslan_yelesi | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.04 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.14 ± 0.00 | 1.40 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.04 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.13 ± 0.00 | 1.07 ± 0.09 | 0.02 ± 0.00 |
| aslan_yelesi | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.09 ± 0.05 | 4.00 ± 1.68 | 2.40 ± 3.18 | 0.10 ± 0.00 | 13.5 ± 5.0 | 1.25 ± 0.04 |
| aslan_yelesi | ppo_ayrik_belirlenimci | 0.00 | 0.00 | 0.00 | 0.00 | 7.91 ± 0.06 | 0.00 ± 0.00 | 539 ± 181 | 0.11 ± 0.00 | 5.83 ± 3.67 | 1.81 ± 0.03 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
