## Ortalama ve %95 güven aralığı

Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.

| Tür | Yöntem | n | Net kazanç (TL) | Hasat (kg) | kWh/kg | Kalite | Hasat doğruluğu | Hasat zamanlama hatası (gün) |
|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 30 | 17353 [16846, 17717] | 329 [320, 335] | 1.81 [1.77, 1.88] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | kural_tabanli | 30 | 15430 [14372, 16342] | 291 [274, 306] | 1.80 [1.67, 1.97] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ayarlanmis_kural | 30 | 18823 [18249, 19268] | 351 [342, 359] | 1.61 [1.57, 1.67] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| istiridye | ppo | 30 | 14928 [14339, 15483] | 317 [305, 328] | 2.02 [1.95, 2.11] | 0.92 [0.91, 0.93] | 0.83 [0.77, 0.88] | 0.65 [0.58, 0.72] |
| shiitake | sabit_recete | 30 | 11560 [9807, 13318] | 303 [274, 332] | 5.22 [4.65, 5.92] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | kural_tabanli | 30 | 11087 [9254, 12911] | 278 [248, 309] | 4.90 [4.30, 5.58] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ayarlanmis_kural | 30 | 11955 [10199, 13714] | 301 [273, 330] | 4.84 [4.30, 5.49] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.18 [0.16, 0.21] |
| shiitake | ppo | 30 | -4030 [-4035, -4025] | 0.09 [0.00, 0.21] | 717 [624, 849] | 0.07 [0.00, 0.16] | 0.00 [0.00, 0.00] | 7.00 [7.00, 7.00] |
| aslan_yelesi | sabit_recete | 30 | 9321 [7905, 10732] | 250 [226, 273] | 5.85 [5.23, 6.54] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | kural_tabanli | 30 | 9169 [7640, 10696] | 228 [202, 253] | 5.27 [4.60, 5.99] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] |
| aslan_yelesi | ayarlanmis_kural | 30 | 9636 [8208, 11060] | 249 [226, 273] | 5.51 [4.93, 6.17] | 0.99 [0.98, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.01] |
| aslan_yelesi | ppo | 30 | -4171 [-4216, -4127] | 1.75 [1.57, 1.93] | 434 [387, 482] | 0.67 [0.65, 0.70] | 0.00 [0.00, 0.00] | 7.98 [7.97, 7.99] |

## Referansa (sabit_recete) göre eşleştirilmiş karşılaştırma

Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. Sonuç sütunundaki yön medyan farka göredir.

| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| istiridye | kural_tabanli | Net kazanç (TL) | 30 | -1923 [-2839, -1107] | -950 | < 0.001 | < 0.001 | -0.77 | anlamlı, daha kötü |
| istiridye | kural_tabanli | Hasat (kg) | 30 | -37.9 [-53.7, -24.6] | -21.6 | < 0.001 | < 0.001 | -0.92 | anlamlı, daha kötü |
| istiridye | kural_tabanli | kWh/kg | 30 | -0.01 [-0.13, 0.14] | -0.16 | 0.025 | 0.025 | -0.03 | anlamlı, daha iyi |
| istiridye | kural_tabanli | Kalite | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ayarlanmis_kural | Net kazanç (TL) | 30 | 1469 [1198, 1723] | 1501 | < 0.001 | < 0.001 | 1.97 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | Hasat (kg) | 30 | 22.4 [17.9, 26.7] | 23.0 | < 0.001 | < 0.001 | 1.80 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | kWh/kg | 30 | -0.20 [-0.23, -0.18] | -0.20 | < 0.001 | < 0.001 | -2.92 | anlamlı, daha iyi |
| istiridye | ayarlanmis_kural | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| istiridye | ppo | Net kazanç (TL) | 30 | -2425 [-2926, -1964] | -1999 | < 0.001 | < 0.001 | -1.75 | anlamlı, daha kötü |
| istiridye | ppo | Hasat (kg) | 30 | -12.1 [-22.1, -2.85] | -8.40 | 0.045 | 0.045 | -0.43 | anlamlı, daha kötü |
| istiridye | ppo | kWh/kg | 30 | 0.21 [0.15, 0.27] | 0.17 | < 0.001 | < 0.001 | 1.14 | anlamlı, daha kötü |
| istiridye | ppo | Kalite | 30 | -0.08 [-0.09, -0.07] | -0.08 | < 0.001 | < 0.001 | -2.33 | anlamlı, daha kötü |
| istiridye | ppo | Hasat doğruluğu | 30 | -0.17 [-0.23, -0.12] | -0.11 | < 0.001 | < 0.001 | -1.15 | anlamlı, daha kötü |
| istiridye | ppo | Hasat zamanlama hatası (gün) | 30 | 0.65 [0.57, 0.72] | 0.59 | < 0.001 | < 0.001 | 3.09 | anlamlı, daha kötü |
| shiitake | kural_tabanli | Net kazanç (TL) | 30 | -474 [-1201, 69.8] | 223 | 0.952 | 0.952 | -0.26 | anlamlı fark yok |
| shiitake | kural_tabanli | Hasat (kg) | 30 | -24.4 [-36.8, -14.7] | -12.0 | < 0.001 | < 0.001 | -0.77 | anlamlı, daha kötü |
| shiitake | kural_tabanli | kWh/kg | 30 | -0.32 [-0.59, -0.01] | -0.52 | 0.009 | 0.017 | -0.40 | anlamlı, daha iyi |
| shiitake | kural_tabanli | Kalite | 30 | -0.00 [-0.00, -0.00] | 0.00 | 0.041 | 0.082 | -0.23 | anlamlı fark yok |
| shiitake | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Net kazanç (TL) | 30 | 394 [322, 444] | 439 | < 0.001 | < 0.001 | 2.22 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Hasat (kg) | 30 | -1.45 [-2.85, -0.38] | -0.09 | < 0.001 | < 0.001 | -0.41 | anlamlı, daha kötü |
| shiitake | ayarlanmis_kural | kWh/kg | 30 | -0.38 [-0.44, -0.34] | -0.36 | < 0.001 | < 0.001 | -2.78 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Kalite | 30 | 0.00 [0.00, 0.00] | 0.00 | 0.065 | 0.082 | 0.36 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.01 [-0.00, 0.04] | 0.00 | 0.465 | 0.930 | 0.23 | anlamlı fark yok |
| shiitake | ppo | Net kazanç (TL) | 30 | -15590 [-17341, -13855] | -15770 | < 0.001 | < 0.001 | -3.13 | anlamlı, daha kötü |
| shiitake | ppo | Hasat (kg) | 30 | -303 [-331, -274] | -302 | < 0.001 | < 0.001 | -3.75 | anlamlı, daha kötü |
| shiitake | ppo | kWh/kg | 3 | 711 [618, 841] | 672 | 0.250 | 0.250 | 6.11 | yetersiz örnek (n < 6) |
| shiitake | ppo | Kalite | 30 | -0.89 [-0.96, -0.79] | -0.97 | < 0.001 | < 0.001 | -3.60 | anlamlı, daha kötü |
| shiitake | ppo | Hasat doğruluğu | 4 | -1.00 [-1.00, -1.00] | -1.00 | 0.125 | 0.375 | – | yetersiz örnek (n < 6) |
| shiitake | ppo | Hasat zamanlama hatası (gün) | 3 | 6.83 [6.83, 6.83] | 6.83 | 0.250 | 0.750 | – | yetersiz örnek (n < 6) |
| aslan_yelesi | kural_tabanli | Net kazanç (TL) | 30 | -152 [-759, 333] | 437 | 0.205 | 0.205 | -0.10 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat (kg) | 30 | -21.5 [-31.7, -13.4] | -11.4 | < 0.001 | < 0.001 | -0.82 | anlamlı, daha kötü |
| aslan_yelesi | kural_tabanli | kWh/kg | 30 | -0.59 [-0.90, -0.21] | -0.78 | 0.001 | 0.001 | -0.60 | anlamlı, daha iyi |
| aslan_yelesi | kural_tabanli | Kalite | 30 | -0.00 [-0.00, 0.00] | 0.00 | 0.845 | 1.000 | -0.18 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | kural_tabanli | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Net kazanç (TL) | 30 | 315 [293, 332] | 327 | < 0.001 | < 0.001 | 5.66 | anlamlı, daha iyi |
| aslan_yelesi | ayarlanmis_kural | Hasat (kg) | 30 | -0.27 [-0.62, -0.01] | -0.03 | < 0.001 | < 0.001 | -0.31 | anlamlı, daha kötü |
| aslan_yelesi | ayarlanmis_kural | kWh/kg | 30 | -0.34 [-0.38, -0.30] | -0.32 | < 0.001 | < 0.001 | -2.91 | anlamlı, daha iyi |
| aslan_yelesi | ayarlanmis_kural | Kalite | 30 | 0.00 [-0.00, 0.00] | 0.00 | 0.685 | 1.000 | 0.18 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| aslan_yelesi | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.01] | 0.00 | 0.317 | 0.635 | 0.18 | anlamlı fark yok |
| aslan_yelesi | ppo | Net kazanç (TL) | 30 | -13492 [-14936, -12077] | -13228 | < 0.001 | < 0.001 | -3.29 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat (kg) | 30 | -248 [-272, -224] | -250 | < 0.001 | < 0.001 | -3.69 | anlamlı, daha kötü |
| aslan_yelesi | ppo | kWh/kg | 30 | 428 [382, 477] | 411 | < 0.001 | < 0.001 | 3.16 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Kalite | 30 | -0.32 [-0.35, -0.29] | -0.33 | < 0.001 | < 0.001 | -3.98 | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat doğruluğu | 30 | -1.00 [-1.00, -1.00] | -1.00 | < 0.001 | < 0.001 | – | anlamlı, daha kötü |
| aslan_yelesi | ppo | Hasat zamanlama hatası (gün) | 30 | 7.98 [7.96, 7.99] | 8.00 | < 0.001 | < 0.001 | 228.44 | anlamlı, daha kötü |

## PPO eğitim tohumu sağlamlığı (net kazanç, TL)

| Tür | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |
|---|---|---|---|---|---|
| aslan_yelesi | 3 | -4171 | -4781 | -3512 | 636 |
| istiridye | 3 | 14928 | 14417 | 15260 | 449 |
| shiitake | 3 | -4030 | -4055 | -4012 | 22.7 |
