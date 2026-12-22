## Ortalama ve %95 güven aralığı

Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.

| Tür | Yöntem | n | Net kazanç (TL) | Hasat (kg) | kWh/kg | Kalite | Hasat doğruluğu | Hasat zamanlama hatası (gün) |
|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 30 | 37082 [36071, 37809] | 329 [320, 335] | 1.81 [1.77, 1.88] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ayarlanmis_kural | 30 | 39898 [38745, 40796] | 351 [342, 359] | 1.61 [1.57, 1.67] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ppo_iklim_belirlenimci | 30 | 41067 [39890, 41915] | 362 [352, 369] | 1.62 [1.57, 1.68] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ppo_artik_belirlenimci | 30 | 39145 [38052, 39909] | 346 [337, 353] | 1.75 [1.70, 1.81] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| shiitake | sabit_recete | 30 | 29041 [25539, 32557] | 303 [274, 332] | 5.22 [4.65, 5.92] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ayarlanmis_kural | 30 | 29373 [25872, 32868] | 301 [273, 330] | 4.84 [4.31, 5.49] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.18 [0.16, 0.21] |
| shiitake | ppo_iklim_belirlenimci | 30 | 25452 [22187, 28807] | 274 [246, 302] | 5.05 [4.49, 5.69] | 0.92 [0.90, 0.94] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_artik_belirlenimci | 30 | 28632 [25228, 32214] | 299 [271, 327] | 5.20 [4.62, 5.89] | 0.95 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| aslan_yelesi | sabit_recete | 30 | 6309 [5356, 7286] | 99.5 [91.5, 107] | 14.3 [13.1, 15.7] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ayarlanmis_kural | 30 | 6839 [5943, 7773] | 91.0 [83.5, 98.3] | 11.4 [10.4, 12.6] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ppo_iklim_belirlenimci | 30 | 5681 [4981, 6383] | 80.0 [73.4, 86.5] | 9.60 [8.74, 10.6] | 0.89 [0.88, 0.90] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ppo_artik_belirlenimci | 30 | 6240 [5281, 7224] | 94.3 [86.4, 102] | 13.5 [12.3, 14.9] | 0.98 [0.96, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |

## Referansa (sabit_recete) göre eşleştirilmiş karşılaştırma

Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. Sonuç sütunundaki yön medyan farka göredir.

| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| istiridye | ayarlanmis_kural | Net kazanç (TL) | 30 | 2815 [2275, 3343] | 2879 | < 0.001 | < 0.001 | 1.88 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | Hasat (kg) | 30 | 22.4 [17.9, 26.9] | 23.0 | < 0.001 | < 0.001 | 1.80 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | kWh/kg | 30 | -0.20 [-0.23, -0.18] | -0.20 | < 0.001 | < 0.001 | -2.92 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | 3985 [3804, 4156] | 3984 | < 0.001 | < 0.001 | 7.87 | anlamlı, daha iyi |
| istiridye | ppo_iklim_belirlenimci | Hasat (kg) | 30 | 32.8 [31.3, 34.3] | 32.8 | < 0.001 | < 0.001 | 7.79 | anlamlı, daha iyi |
| istiridye | ppo_iklim_belirlenimci | kWh/kg | 30 | -0.20 [-0.20, -0.19] | -0.19 | < 0.001 | < 0.001 | -9.20 | anlamlı, daha iyi |
| istiridye | ppo_iklim_belirlenimci | Kalite | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_artik_belirlenimci | Net kazanç (TL) | 30 | 2063 [1977, 2143] | 2083 | < 0.001 | < 0.001 | 8.69 | anlamlı, daha iyi |
| istiridye | ppo_artik_belirlenimci | Hasat (kg) | 30 | 17.5 [16.8, 18.2] | 17.6 | < 0.001 | < 0.001 | 8.81 | anlamlı, daha iyi |
| istiridye | ppo_artik_belirlenimci | kWh/kg | 30 | -0.07 [-0.07, -0.06] | -0.07 | < 0.001 | < 0.001 | -5.39 | anlamlı, daha iyi |
| istiridye | ppo_artik_belirlenimci | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_artik_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo_artik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Net kazanç (TL) | 30 | 332 [183, 435] | 435 | < 0.001 | < 0.001 | 0.92 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Hasat (kg) | 30 | -1.45 [-2.84, -0.36] | -0.09 | < 0.001 | < 0.001 | -0.41 | anlamlı, daha kötü |
| shiitake | ayarlanmis_kural | kWh/kg | 30 | -0.38 [-0.43, -0.34] | -0.36 | < 0.001 | < 0.001 | -2.78 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Kalite | 30 | 0.00 [0.00, 0.00] | 0.00 | 0.065 | 0.065 | 0.36 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.01 [-0.00, 0.04] | 0.00 | 0.465 | 1.000 | 0.23 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -3588 [-4545, -2725] | -2608 | < 0.001 | < 0.001 | -1.41 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -29.1 [-36.5, -22.4] | -22.5 | < 0.001 | < 0.001 | -1.45 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | kWh/kg | 30 | -0.17 [-0.34, 0.01] | -0.32 | 0.022 | 0.022 | -0.34 | anlamlı, daha iyi |
| shiitake | ppo_iklim_belirlenimci | Kalite | 30 | -0.03 [-0.04, -0.03] | -0.03 | < 0.001 | < 0.001 | -2.32 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_artik_belirlenimci | Net kazanç (TL) | 30 | -409 [-462, -356] | -401 | < 0.001 | < 0.001 | -2.72 | anlamlı, daha kötü |
| shiitake | ppo_artik_belirlenimci | Hasat (kg) | 30 | -4.12 [-4.52, -3.71] | -3.99 | < 0.001 | < 0.001 | -3.59 | anlamlı, daha kötü |
| shiitake | ppo_artik_belirlenimci | kWh/kg | 30 | -0.03 [-0.03, -0.02] | -0.03 | < 0.001 | < 0.001 | -1.88 | anlamlı, daha iyi |
| shiitake | ppo_artik_belirlenimci | Kalite | 30 | -0.00 [-0.00, -0.00] | -0.00 | < 0.001 | < 0.001 | -7.08 | anlamlı, daha kötü |
| shiitake | ppo_artik_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_artik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Net kazanç (TL) | 30 | 530 [400, 644] | 596 | < 0.001 | < 0.001 | 1.56 | anlamlı, daha iyi |
| aslan_yelesi | ayarlanmis_kural | Hasat (kg) | 30 | -8.50 [-9.53, -7.58] | -7.82 | < 0.001 | < 0.001 | -3.02 | anlamlı, daha kötü |
| aslan_yelesi | ayarlanmis_kural | kWh/kg | 30 | -2.89 [-3.19, -2.61] | -2.85 | < 0.001 | < 0.001 | -3.48 | anlamlı, daha iyi |
| aslan_yelesi | ayarlanmis_kural | Kalite | 30 | -0.00 [-0.00, 0.00] | 0.00 | 0.816 | 0.816 | -0.18 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -628 [-915, -336] | -463 | < 0.001 | < 0.001 | -0.77 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -19.4 [-21.2, -17.7] | -18.9 | < 0.001 | < 0.001 | -3.92 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | kWh/kg | 30 | -4.73 [-5.21, -4.29] | -4.61 | < 0.001 | < 0.001 | -3.61 | anlamlı, daha iyi |
| aslan_yelesi | ppo_iklim_belirlenimci | Kalite | 30 | -0.10 [-0.10, -0.10] | -0.10 | < 0.001 | < 0.001 | -16.76 | anlamlı, daha kötü |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_artik_belirlenimci | Net kazanç (TL) | 30 | -69.5 [-227, 70.7] | 90.9 | 0.855 | 0.855 | -0.17 | anlamlı fark yok |
| aslan_yelesi | ppo_artik_belirlenimci | Hasat (kg) | 30 | -5.13 [-6.06, -4.30] | -4.31 | < 0.001 | < 0.001 | -2.06 | anlamlı, daha kötü |
| aslan_yelesi | ppo_artik_belirlenimci | kWh/kg | 30 | -0.80 [-0.97, -0.62] | -0.84 | < 0.001 | < 0.001 | -1.63 | anlamlı, daha iyi |
| aslan_yelesi | ppo_artik_belirlenimci | Kalite | 30 | -0.01 [-0.02, -0.00] | -0.00 | < 0.001 | < 0.001 | -0.55 | anlamlı, daha kötü |
| aslan_yelesi | ppo_artik_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ppo_artik_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |

## PPO eğitim tohumu sağlamlığı (net kazanç, TL)

| Tür | Yöntem | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |
|---|---|---|---|---|---|---|
| aslan_yelesi | ppo_artik_belirlenimci | 3 | 6240 | 5639 | 6570 | 522 |
| istiridye | ppo_artik_belirlenimci | 3 | 39145 | 38844 | 39621 | 417 |
| shiitake | ppo_artik_belirlenimci | 3 | 28632 | 28168 | 29397 | 668 |
| aslan_yelesi | ppo_iklim_belirlenimci | 3 | 5681 | 5355 | 5953 | 303 |
| istiridye | ppo_iklim_belirlenimci | 3 | 41067 | 40068 | 42179 | 1060 |
| shiitake | ppo_iklim_belirlenimci | 3 | 25452 | 24066 | 27540 | 1840 |
