| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 17353 ± 1284 | 329 ± 21 | 0.64 ± 0.04 | 1.00 ± 0.00 | 1.81 ± 0.17 | 0.17 ± 0.02 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | kural_tabanli | 15430 ± 2812 | 291 ± 47 | 0.57 ± 0.09 | 1.00 ± 0.00 | 1.80 ± 0.43 | 0.23 ± 0.06 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 18823 ± 1476 | 351 ± 24 | 0.69 ± 0.05 | 1.00 ± 0.00 | 1.61 ± 0.15 | 0.14 ± 0.02 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ppo | 14928 ± 1910 | 317 ± 39 | 0.62 ± 0.08 | 0.92 ± 0.05 | 2.02 ± 0.27 | 0.44 ± 0.15 | 0.01 ± 0.01 | 52.2 ± 1.7 | 90 |
| shiitake | sabit_recete | 11560 ± 4978 | 303 ± 81 | 0.59 ± 0.16 | 0.96 ± 0.05 | 5.22 ± 1.83 | 7.79 ± 2.71 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | kural_tabanli | 11087 ± 5212 | 278 ± 85 | 0.55 ± 0.17 | 0.96 ± 0.05 | 4.90 ± 1.84 | 7.59 ± 2.83 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ayarlanmis_kural | 11955 ± 4976 | 301 ± 81 | 0.59 ± 0.16 | 0.96 ± 0.05 | 4.84 ± 1.71 | 7.90 ± 2.75 | 0.00 ± 0.00 | 157 ± 0 | 30 |
| shiitake | ppo | -4030 ± 27 | 0.09 ± 0.35 | 0.00 ± 0.00 | 0.07 ± 0.25 | 754 ± 106 | 11.5 ± 6.2 | 0.00 ± 0.00 | 200 ± 0 | 90 |
| aslan_yelesi | sabit_recete | 9321 ± 4078 | 250 ± 68 | 0.49 ± 0.13 | 0.99 ± 0.04 | 5.85 ± 1.87 | 14.3 ± 4.6 | 0.00 ± 0.00 | 97.0 ± 0.2 | 30 |
| aslan_yelesi | kural_tabanli | 9169 ± 4351 | 228 ± 73 | 0.45 ± 0.14 | 0.99 ± 0.04 | 5.27 ± 1.99 | 12.9 ± 4.9 | 0.00 ± 0.00 | 97.0 ± 0.2 | 30 |
| aslan_yelesi | ayarlanmis_kural | 9636 ± 4079 | 249 ± 68 | 0.49 ± 0.13 | 0.99 ± 0.04 | 5.51 ± 1.76 | 13.1 ± 4.1 | 0.00 ± 0.00 | 97.0 ± 0.2 | 30 |
| aslan_yelesi | ppo | -4171 ± 548 | 1.75 ± 1.36 | 0.00 ± 0.00 | 0.67 ± 0.46 | 441 ± 154 | 92.0 ± 38.3 | 0.00 ± 0.00 | 114 ± 7 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).
shiitake / ppo: 84 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).
aslan_yelesi / ppo: 28 bölümde hiç hasat yok (kWh/kg ve L/kg bu bölümler dışarıda bırakılarak hesaplandı).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.30 ± 0.14 | 0.02 ± 0.00 |
| istiridye | kural_tabanli | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 2.69 ± 0.11 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ppo | 0.83 | 0.83 | 0.83 | 0.83 | 0.65 ± 0.30 | 16.8 ± 6.5 | 8.58 ± 5.91 | 0.11 ± 0.00 | 14.7 ± 1.0 | 0.32 ± 0.01 |
| shiitake | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.45 ± 0.12 | 0.02 ± 0.00 |
| shiitake | kural_tabanli | 1.00 | 1.00 | 1.00 | 1.00 | 0.17 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 2.02 ± 0.15 | 0.02 ± 0.00 |
| shiitake | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.18 ± 0.07 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.12 ± 0.00 | 1.75 ± 0.14 | 0.02 ± 0.00 |
| shiitake | ppo | 0.00 | 0.00 | 0.00 | 0.00 | 7.00 ± 0.00 | 0.29 ± 0.80 | 1870 ± 428 | 0.10 ± 0.00 | 6.90 ± 0.56 | 0.32 ± 0.01 |
| aslan_yelesi | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.14 ± 0.00 | 1.40 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | kural_tabanli | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 4.00 ± 1.91 | 1.53 ± 2.08 | 0.13 ± 0.00 | 1.54 ± 0.13 | 0.02 ± 0.00 |
| aslan_yelesi | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.02 | 4.03 ± 1.99 | 1.53 ± 2.08 | 0.14 ± 0.00 | 1.41 ± 0.05 | 0.02 ± 0.00 |
| aslan_yelesi | ppo | 0.00 | 0.00 | 0.00 | 0.00 | 7.98 ± 0.05 | 0.48 ± 0.67 | 357 ± 211 | 0.10 ± 0.00 | 10.9 ± 6.1 | 0.32 ± 0.01 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
