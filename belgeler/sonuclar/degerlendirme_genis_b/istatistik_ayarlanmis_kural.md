## Ortalama ve %95 güven aralığı

Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.

| Tür | Yöntem | n | Net kazanç (TL) | Hasat (kg) | kWh/kg | Kalite | Hasat doğruluğu | Hasat zamanlama hatası (gün) |
|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 30 | 37082 [36071, 37809] | 329 [320, 335] | 1.81 [1.77, 1.88] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | kural_tabanli | 30 | 32885 [30771, 34704] | 291 [274, 306] | 1.80 [1.67, 1.97] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ayarlanmis_kural | 30 | 39898 [38757, 40787] | 351 [342, 359] | 1.61 [1.57, 1.67] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ppo | 30 | 31612 [30348, 32824] | 323 [310, 335] | 2.24 [2.14, 2.34] | 0.89 [0.88, 0.91] | 0.76 [0.70, 0.82] | 0.82 [0.75, 0.90] |
| istiridye | ppo_ayrik | 30 | 39355 [38327, 40023] | 355 [346, 360] | 1.86 [1.82, 1.92] | 0.99 [0.98, 0.99] | 1.00 [1.00, 1.00] | 0.19 [0.17, 0.20] |
| istiridye | ppo_iklim | 30 | 39717 [38573, 40599] | 355 [345, 362] | 2.03 [1.98, 2.12] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ppo_ayrik_belirlenimci | 30 | 40591 [39555, 41302] | 363 [354, 369] | 1.61 [1.57, 1.66] | 0.98 [0.98, 0.99] | 1.00 [1.00, 1.00] | 0.15 [0.14, 0.16] |
| istiridye | ppo_iklim_belirlenimci | 30 | 41067 [39906, 41922] | 362 [352, 369] | 1.62 [1.57, 1.68] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| shiitake | sabit_recete | 30 | 29041 [25567, 32593] | 303 [274, 332] | 5.22 [4.65, 5.91] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | kural_tabanli | 30 | 27164 [23488, 30913] | 278 [248, 308] | 4.90 [4.29, 5.58] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ayarlanmis_kural | 30 | 29373 [25884, 32815] | 301 [273, 330] | 4.84 [4.31, 5.52] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.18 [0.16, 0.21] |
| shiitake | ppo | 30 | -3076 [-3133, -3020] | 3.39 [3.07, 3.71] | 279 [248, 319] | 0.97 [0.96, 0.98] | 0.00 [0.00, 0.00] | 6.98 [6.97, 6.98] |
| shiitake | ppo_ayrik | 30 | 1534 [833, 2248] | 76.0 [68.2, 83.9] | 127 [115, 141] | 0.56 [0.55, 0.56] | 0.25 [0.20, 0.30] | 4.02 [3.98, 4.07] |
| shiitake | ppo_iklim | 30 | 15416 [13240, 17720] | 224 [203, 246] | 8.23 [7.31, 9.40] | 0.81 [0.80, 0.82] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_ayrik_belirlenimci | 30 | 2654 [1936, 3378] | 88.5 [79.8, 97.7] | 124 [112, 138] | 0.55 [0.54, 0.55] | 0.03 [0.01, 0.06] | 4.26 [4.23, 4.29] |
| shiitake | ppo_iklim_belirlenimci | 30 | 25452 [22153, 28815] | 274 [247, 302] | 5.05 [4.49, 5.70] | 0.92 [0.90, 0.94] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| aslan_yelesi | sabit_recete | 30 | 6309 [5336, 7296] | 99.5 [91.4, 108] | 14.3 [13.1, 15.7] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | kural_tabanli | 30 | 6403 [5334, 7477] | 90.8 [82.0, 99.6] | 12.9 [11.4, 14.4] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ayarlanmis_kural | 30 | 6839 [5921, 7744] | 91.0 [83.5, 98.5] | 11.4 [10.4, 12.5] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ppo | 30 | -3809 [-3837, -3782] | 0.77 [0.71, 0.83] | 829 [750, 915] | 0.67 [0.66, 0.69] | 0.00 [0.00, 0.00] | 7.99 [7.99, 8.00] |
| aslan_yelesi | ppo_ayrik | 30 | -2588 [-2610, -2565] | 0.76 [0.70, 0.82] | 610 [557, 669] | 0.66 [0.66, 0.67] | 0.00 [0.00, 0.00] | 7.99 [7.99, 8.00] |
| aslan_yelesi | ppo_iklim | 30 | 3766 [3162, 4371] | 69.9 [64.1, 75.8] | 12.3 [11.2, 13.5] | 0.83 [0.82, 0.84] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ppo_ayrik_belirlenimci | 30 | -3418 [-3433, -3404] | 0.26 [0.23, 0.29] | 1002 [900, 1111] | 0.33 [0.33, 0.33] | 0.00 [0.00, 0.00] | 8.00 [8.00, 8.00] |
| aslan_yelesi | ppo_iklim_belirlenimci | 30 | 5681 [4971, 6396] | 80.0 [73.4, 86.8] | 9.60 [8.73, 10.6] | 0.89 [0.88, 0.90] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |

## Referansa (ayarlanmis_kural) göre eşleştirilmiş karşılaştırma

Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. Sonuç sütunundaki yön medyan farka göredir.

| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | Net kazanç (TL) | 30 | -2815 [-3326, -2274] | -2879 | < 0.001 | < 0.001 | -1.88 | anlamlı, daha kötü |
| istiridye | sabit_recete | Hasat (kg) | 30 | -22.4 [-26.8, -17.9] | -23.0 | < 0.001 | < 0.001 | -1.80 | anlamlı, daha kötü |
| istiridye | sabit_recete | kWh/kg | 30 | 0.20 [0.18, 0.23] | 0.20 | < 0.001 | < 0.001 | 2.92 | anlamlı, daha kötü |
| istiridye | sabit_recete | Kalite | 30 | -0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | sabit_recete | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | sabit_recete | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | kural_tabanli | Net kazanç (TL) | 30 | -7013 [-8436, -5836] | -5358 | < 0.001 | < 0.001 | -1.91 | anlamlı, daha kötü |
| istiridye | kural_tabanli | Hasat (kg) | 30 | -60.3 [-71.6, -50.4] | -46.5 | < 0.001 | < 0.001 | -1.97 | anlamlı, daha kötü |
| istiridye | kural_tabanli | kWh/kg | 30 | 0.19 [0.09, 0.32] | 0.05 | < 0.001 | < 0.001 | 0.57 | anlamlı, daha kötü |
| istiridye | kural_tabanli | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo | Net kazanç (TL) | 30 | -8286 [-9310, -7324] | -7703 | < 0.001 | < 0.001 | -2.94 | anlamlı, daha kötü |
| istiridye | ppo | Hasat (kg) | 30 | -28.2 [-40.0, -17.0] | -22.7 | < 0.001 | < 0.001 | -0.86 | anlamlı, daha kötü |
| istiridye | ppo | kWh/kg | 30 | 0.63 [0.54, 0.71] | 0.52 | < 0.001 | < 0.001 | 2.63 | anlamlı, daha kötü |
| istiridye | ppo | Kalite | 30 | -0.11 [-0.12, -0.09] | -0.10 | < 0.001 | < 0.001 | -2.63 | anlamlı, daha kötü |
| istiridye | ppo | Hasat doğruluğu | 30 | -0.24 [-0.30, -0.18] | -0.22 | < 0.001 | < 0.001 | -1.49 | anlamlı, daha kötü |
| istiridye | ppo | Hasat zamanlama hatası (gün) | 30 | 0.82 [0.75, 0.90] | 0.78 | < 0.001 | < 0.001 | 3.89 | anlamlı, daha kötü |
| istiridye | ppo_ayrik | Net kazanç (TL) | 30 | -543 [-1028, 46.5] | -930 | 0.005 | 0.011 | -0.35 | anlamlı, daha kötü |
| istiridye | ppo_ayrik | Hasat (kg) | 30 | 3.25 [-1.27, 8.71] | -0.89 | 0.935 | 0.935 | 0.23 | anlamlı fark yok |
| istiridye | ppo_ayrik | kWh/kg | 30 | 0.25 [0.22, 0.27] | 0.26 | < 0.001 | < 0.001 | 3.32 | anlamlı, daha kötü |
| istiridye | ppo_ayrik | Kalite | 30 | -0.01 [-0.02, -0.01] | -0.01 | < 0.001 | < 0.001 | -1.60 | anlamlı, daha kötü |
| istiridye | ppo_ayrik | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_ayrik | Hasat zamanlama hatası (gün) | 30 | 0.19 [0.17, 0.20] | 0.19 | < 0.001 | < 0.001 | 3.75 | anlamlı, daha kötü |
| istiridye | ppo_iklim | Net kazanç (TL) | 30 | -181 [-831, 468] | 133 | 0.984 | 0.984 | -0.10 | anlamlı fark yok |
| istiridye | ppo_iklim | Hasat (kg) | 30 | 3.69 [-1.80, 9.08] | 6.25 | 0.092 | 0.184 | 0.24 | anlamlı fark yok |
| istiridye | ppo_iklim | kWh/kg | 30 | 0.42 [0.39, 0.46] | 0.40 | < 0.001 | < 0.001 | 3.91 | anlamlı, daha kötü |
| istiridye | ppo_iklim | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_ayrik_belirlenimci | Net kazanç (TL) | 30 | 694 [139, 1290] | 420 | < 0.001 | 0.002 | 0.43 | anlamlı, daha iyi |
| istiridye | ppo_ayrik_belirlenimci | Hasat (kg) | 30 | 12.0 [7.26, 17.4] | 9.50 | < 0.001 | < 0.001 | 0.83 | anlamlı, daha iyi |
| istiridye | ppo_ayrik_belirlenimci | kWh/kg | 30 | -0.00 [-0.03, 0.02] | 0.01 | 0.124 | 0.248 | -0.05 | anlamlı fark yok |
| istiridye | ppo_ayrik_belirlenimci | Kalite | 30 | -0.02 [-0.02, -0.01] | -0.02 | < 0.001 | < 0.001 | -2.39 | anlamlı, daha kötü |
| istiridye | ppo_ayrik_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_ayrik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.15 [0.14, 0.16] | 0.15 | < 0.001 | < 0.001 | 4.77 | anlamlı, daha kötü |
| istiridye | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | 1170 [610, 1718] | 1422 | < 0.001 | 0.002 | 0.75 | anlamlı, daha iyi |
| istiridye | ppo_iklim_belirlenimci | Hasat (kg) | 30 | 10.4 [5.68, 14.9] | 12.5 | < 0.001 | < 0.001 | 0.80 | anlamlı, daha iyi |
| istiridye | ppo_iklim_belirlenimci | kWh/kg | 30 | 0.01 [-0.02, 0.03] | -0.00 | 1.000 | 1.000 | 0.09 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | sabit_recete | Net kazanç (TL) | 30 | -332 [-432, -185] | -435 | < 0.001 | < 0.001 | -0.92 | anlamlı, daha kötü |
| shiitake | sabit_recete | Hasat (kg) | 30 | 1.45 [0.37, 2.85] | 0.09 | < 0.001 | < 0.001 | 0.41 | anlamlı, daha iyi |
| shiitake | sabit_recete | kWh/kg | 30 | 0.38 [0.34, 0.43] | 0.36 | < 0.001 | < 0.001 | 2.78 | anlamlı, daha kötü |
| shiitake | sabit_recete | Kalite | 30 | -0.00 [-0.00, -0.00] | 0.00 | 0.065 | 0.140 | -0.36 | anlamlı fark yok |
| shiitake | sabit_recete | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | sabit_recete | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | kural_tabanli | Net kazanç (TL) | 30 | -2209 [-3501, -1215] | -860 | < 0.001 | < 0.001 | -0.67 | anlamlı, daha kötü |
| shiitake | kural_tabanli | Hasat (kg) | 30 | -22.9 [-34.5, -14.4] | -11.4 | < 0.001 | < 0.001 | -0.80 | anlamlı, daha kötü |
| shiitake | kural_tabanli | kWh/kg | 30 | 0.06 [-0.17, 0.35] | -0.21 | 0.035 | 0.069 | 0.08 | anlamlı fark yok |
| shiitake | kural_tabanli | Kalite | 30 | -0.00 [-0.00, -0.00] | 0.00 | 0.047 | 0.140 | -0.35 | anlamlı fark yok |
| shiitake | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | ppo | Net kazanç (TL) | 30 | -32449 [-35896, -29001] | -32920 | < 0.001 | < 0.001 | -3.30 | anlamlı, daha kötü |
| shiitake | ppo | Hasat (kg) | 30 | -298 [-326, -270] | -299 | < 0.001 | < 0.001 | -3.72 | anlamlı, daha kötü |
| shiitake | ppo | kWh/kg | 30 | 275 [244, 313] | 251 | < 0.001 | < 0.001 | 2.75 | anlamlı, daha kötü |
| shiitake | ppo | Kalite | 30 | 0.01 [-0.01, 0.04] | 0.01 | 0.393 | 0.393 | 0.24 | anlamlı fark yok |
| shiitake | ppo | Hasat doğruluğu | 30 | -1.00 [-1.00, -1.00] | -1.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| shiitake | ppo | Hasat zamanlama hatası (gün) | 30 | 6.80 [6.77, 6.82] | 6.81 | < 0.001 | < 0.001 | 99.44 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | Net kazanç (TL) | 30 | -27838 [-30632, -24849] | -27954 | < 0.001 | < 0.001 | -3.44 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | Hasat (kg) | 30 | -225 [-247, -204] | -220 | < 0.001 | < 0.001 | -3.67 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | kWh/kg | 30 | 122 [110, 136] | 116 | < 0.001 | < 0.001 | 3.37 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | Kalite | 30 | -0.40 [-0.42, -0.39] | -0.41 | < 0.001 | < 0.001 | -8.93 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | Hasat doğruluğu | 30 | -0.75 [-0.80, -0.71] | -0.67 | < 0.001 | < 0.001 | -5.49 | anlamlı, daha kötü |
| shiitake | ppo_ayrik | Hasat zamanlama hatası (gün) | 30 | 3.84 [3.79, 3.89] | 3.81 | < 0.001 | < 0.001 | 24.77 | anlamlı, daha kötü |
| shiitake | ppo_iklim | Net kazanç (TL) | 30 | -13957 [-15877, -12247] | -13896 | < 0.001 | < 0.001 | -2.71 | anlamlı, daha kötü |
| shiitake | ppo_iklim | Hasat (kg) | 30 | -76.8 [-90.4, -64.8] | -75.4 | < 0.001 | < 0.001 | -2.09 | anlamlı, daha kötü |
| shiitake | ppo_iklim | kWh/kg | 30 | 3.39 [2.87, 4.02] | 3.01 | < 0.001 | < 0.001 | 2.10 | anlamlı, daha kötü |
| shiitake | ppo_iklim | Kalite | 30 | -0.15 [-0.15, -0.14] | -0.15 | < 0.001 | < 0.001 | -8.25 | anlamlı, daha kötü |
| shiitake | ppo_iklim | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | ppo_ayrik_belirlenimci | Net kazanç (TL) | 30 | -26719 [-29501, -23905] | -27045 | < 0.001 | < 0.001 | -3.36 | anlamlı, daha kötü |
| shiitake | ppo_ayrik_belirlenimci | Hasat (kg) | 30 | -213 [-233, -193] | -212 | < 0.001 | < 0.001 | -3.78 | anlamlı, daha kötü |
| shiitake | ppo_ayrik_belirlenimci | kWh/kg | 30 | 119 [108, 132] | 113 | < 0.001 | < 0.001 | 3.37 | anlamlı, daha kötü |
| shiitake | ppo_ayrik_belirlenimci | Kalite | 30 | -0.41 [-0.42, -0.39] | -0.42 | < 0.001 | < 0.001 | -9.68 | anlamlı, daha kötü |
| shiitake | ppo_ayrik_belirlenimci | Hasat doğruluğu | 30 | -0.97 [-0.99, -0.94] | -1.00 | < 0.001 | < 0.001 | -14.26 | anlamlı, daha kötü |
| shiitake | ppo_ayrik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 4.08 [4.04, 4.11] | 4.08 | < 0.001 | < 0.001 | 35.51 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -3920 [-4873, -3012] | -2957 | < 0.001 | < 0.001 | -1.49 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -27.7 [-35.4, -20.6] | -20.4 | < 0.001 | < 0.001 | -1.30 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | kWh/kg | 30 | 0.21 [0.05, 0.39] | 0.03 | 0.077 | 0.077 | 0.43 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Kalite | 30 | -0.04 [-0.04, -0.03] | -0.03 | < 0.001 | < 0.001 | -2.43 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| aslan_yelesi | sabit_recete | Net kazanç (TL) | 30 | -530 [-645, -404] | -596 | < 0.001 | < 0.001 | -1.56 | anlamlı, daha kötü |
| aslan_yelesi | sabit_recete | Hasat (kg) | 30 | 8.50 [7.59, 9.55] | 7.82 | < 0.001 | < 0.001 | 3.02 | anlamlı, daha iyi |
| aslan_yelesi | sabit_recete | kWh/kg | 30 | 2.89 [2.61, 3.19] | 2.85 | < 0.001 | < 0.001 | 3.48 | anlamlı, daha kötü |
| aslan_yelesi | sabit_recete | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 0.816 | 0.816 | 0.18 | anlamlı fark yok |
| aslan_yelesi | sabit_recete | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | sabit_recete | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Net kazanç (TL) | 30 | -436 [-844, -106] | 16.7 | 0.339 | 0.339 | -0.42 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat (kg) | 30 | -0.19 [-3.52, 2.57] | 3.58 | 0.129 | 0.129 | -0.02 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | kWh/kg | 30 | 1.43 [0.78, 2.22] | 0.54 | < 0.001 | < 0.001 | 0.68 | anlamlı, daha kötü |
| aslan_yelesi | kural_tabanli | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 0.251 | 0.503 | 0.18 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo | Net kazanç (TL) | 30 | -10648 [-11541, -9740] | -10404 | < 0.001 | < 0.001 | -4.18 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat (kg) | 30 | -90.2 [-97.7, -82.7] | -88.6 | < 0.001 | < 0.001 | -4.29 | anlamlı, daha kötü |
| aslan_yelesi | ppo | kWh/kg | 30 | 817 [739, 905] | 776 | < 0.001 | < 0.001 | 3.48 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Kalite | 30 | -0.32 [-0.34, -0.30] | -0.33 | < 0.001 | < 0.001 | -5.34 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat doğruluğu | 30 | -1.00 [-1.00, -1.00] | -1.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat zamanlama hatası (gün) | 30 | 7.99 [7.99, 8.00] | 8.00 | < 0.001 | < 0.001 | 507.05 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | Net kazanç (TL) | 30 | -9427 [-10311, -8547] | -9214 | < 0.001 | < 0.001 | -3.70 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | Hasat (kg) | 30 | -90.2 [-97.5, -82.8] | -88.6 | < 0.001 | < 0.001 | -4.29 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | kWh/kg | 30 | 599 [547, 657] | 577 | < 0.001 | < 0.001 | 3.81 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | Kalite | 30 | -0.33 [-0.34, -0.32] | -0.33 | < 0.001 | < 0.001 | -8.56 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | Hasat doğruluğu | 30 | -1.00 [-1.00, -1.00] | -1.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik | Hasat zamanlama hatası (gün) | 30 | 7.99 [7.99, 8.00] | 8.00 | < 0.001 | < 0.001 | 506.09 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim | Net kazanç (TL) | 30 | -3073 [-3444, -2700] | -2908 | < 0.001 | < 0.001 | -2.95 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim | Hasat (kg) | 30 | -21.1 [-23.3, -18.8] | -19.8 | < 0.001 | < 0.001 | -3.30 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim | kWh/kg | 30 | 0.82 [0.54, 1.15] | 0.69 | < 0.001 | < 0.001 | 0.95 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim | Kalite | 30 | -0.16 [-0.17, -0.15] | -0.16 | < 0.001 | < 0.001 | -8.63 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_iklim | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_ayrik_belirlenimci | Net kazanç (TL) | 30 | -10257 [-11167, -9358] | -10092 | < 0.001 | < 0.001 | -3.99 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik_belirlenimci | Hasat (kg) | 30 | -90.7 [-98.1, -83.2] | -89.1 | < 0.001 | < 0.001 | -4.29 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik_belirlenimci | kWh/kg | 30 | 991 [888, 1103] | 978 | < 0.001 | < 0.001 | 3.27 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik_belirlenimci | Kalite | 30 | -0.66 [-0.67, -0.65] | -0.67 | < 0.001 | < 0.001 | -18.09 | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik_belirlenimci | Hasat doğruluğu | 30 | -1.00 [-1.00, -1.00] | -1.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| aslan_yelesi | ppo_ayrik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 8.00 [8.00, 8.00] | 8.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -1158 [-1381, -930] | -1058 | < 0.001 | < 0.001 | -1.82 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -10.9 [-12.2, -9.62] | -9.99 | < 0.001 | < 0.001 | -2.93 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | kWh/kg | 30 | -1.84 [-2.07, -1.62] | -1.82 | < 0.001 | < 0.001 | -2.88 | anlamlı, daha iyi |
| aslan_yelesi | ppo_iklim_belirlenimci | Kalite | 30 | -0.10 [-0.10, -0.10] | -0.10 | < 0.001 | < 0.001 | -15.97 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |

## PPO eğitim tohumu sağlamlığı (net kazanç, TL)

| Tür | Yöntem | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |
|---|---|---|---|---|---|---|
| aslan_yelesi | ppo | 3 | -3809 | -4655 | -2671 | 1024 |
| istiridye | ppo | 3 | 31612 | 31019 | 32151 | 568 |
| shiitake | ppo | 3 | -3076 | -3183 | -2945 | 121 |
| aslan_yelesi | ppo_ayrik | 3 | -2588 | -2975 | -2012 | 508 |
| istiridye | ppo_ayrik | 3 | 39355 | 39197 | 39505 | 154 |
| shiitake | ppo_ayrik | 3 | 1534 | -4920 | 12314 | 9396 |
| aslan_yelesi | ppo_ayrik_belirlenimci | 3 | -3418 | -4761 | -2714 | 1163 |
| istiridye | ppo_ayrik_belirlenimci | 3 | 40591 | 40208 | 40958 | 375 |
| shiitake | ppo_ayrik_belirlenimci | 3 | 2654 | -4693 | 15379 | 11064 |
| aslan_yelesi | ppo_iklim | 3 | 3766 | 3301 | 4201 | 451 |
| istiridye | ppo_iklim | 3 | 39717 | 38739 | 40334 | 857 |
| shiitake | ppo_iklim | 3 | 15416 | 11071 | 18233 | 3817 |
| aslan_yelesi | ppo_iklim_belirlenimci | 3 | 5681 | 5355 | 5953 | 303 |
| istiridye | ppo_iklim_belirlenimci | 3 | 41067 | 40068 | 42179 | 1060 |
| shiitake | ppo_iklim_belirlenimci | 3 | 25452 | 24066 | 27540 | 1840 |
