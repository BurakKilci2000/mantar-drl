## Ortalama ve %95 güven aralığı

Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.

| Tür | Yöntem | n | Net kazanç (TL) | Hasat (kg) | kWh/kg | Kalite | Hasat doğruluğu | Hasat zamanlama hatası (gün) |
|---|---|---|---|---|---|---|---|---|
| shiitake | sabit_recete | 30 | 29041 [25597, 32518] | 303 [274, 331] | 5.22 [4.64, 5.94] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ayarlanmis_kural | 30 | 29373 [25845, 32893] | 301 [273, 330] | 4.84 [4.30, 5.50] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.18 [0.16, 0.21] |
| shiitake | ppo_iklim_belirlenimci | 30 | 25452 [22212, 28801] | 274 [246, 302] | 5.05 [4.48, 5.73] | 0.92 [0.90, 0.94] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_iklim_uzun | 30 | 20391 [17753, 23004] | 250 [226, 275] | 6.00 [5.30, 6.80] | 0.85 [0.83, 0.86] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_iklim_uzun_belirlenimci | 30 | 22673 [19932, 25573] | 262 [237, 288] | 5.03 [4.51, 5.66] | 0.87 [0.85, 0.88] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |

## Referansa (sabit_recete) göre eşleştirilmiş karşılaştırma

Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. Sonuç sütunundaki yön medyan farka göredir.

| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| shiitake | ayarlanmis_kural | Net kazanç (TL) | 30 | 332 [183, 434] | 435 | < 0.001 | < 0.001 | 0.92 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Hasat (kg) | 30 | -1.45 [-2.83, -0.37] | -0.09 | < 0.001 | < 0.001 | -0.41 | anlamlı, daha kötü |
| shiitake | ayarlanmis_kural | kWh/kg | 30 | -0.38 [-0.43, -0.34] | -0.36 | < 0.001 | < 0.001 | -2.78 | anlamlı, daha iyi |
| shiitake | ayarlanmis_kural | Kalite | 30 | 0.00 [0.00, 0.00] | 0.00 | 0.065 | 0.065 | 0.36 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ayarlanmis_kural | Hasat zamanlama hatası (gün) | 30 | 0.01 [-0.00, 0.04] | 0.00 | 0.465 | 1.000 | 0.23 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -3588 [-4542, -2716] | -2608 | < 0.001 | < 0.001 | -1.41 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -29.1 [-36.4, -22.3] | -22.5 | < 0.001 | < 0.001 | -1.45 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | kWh/kg | 30 | -0.17 [-0.34, 0.01] | -0.32 | 0.022 | 0.022 | -0.34 | anlamlı, daha iyi |
| shiitake | ppo_iklim_belirlenimci | Kalite | 30 | -0.03 [-0.04, -0.03] | -0.03 | < 0.001 | < 0.001 | -2.32 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun | Net kazanç (TL) | 30 | -8649 [-9828, -7602] | -8343 | < 0.001 | < 0.001 | -2.75 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Hasat (kg) | 30 | -52.7 [-59.8, -46.3] | -53.1 | < 0.001 | < 0.001 | -2.74 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | kWh/kg | 30 | 0.77 [0.61, 0.99] | 0.61 | < 0.001 | < 0.001 | 1.42 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Kalite | 30 | -0.11 [-0.11, -0.10] | -0.11 | < 0.001 | < 0.001 | -5.69 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun_belirlenimci | Net kazanç (TL) | 30 | -6367 [-7186, -5545] | -5947 | < 0.001 | < 0.001 | -2.70 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat (kg) | 30 | -40.6 [-45.9, -35.4] | -38.9 | < 0.001 | < 0.001 | -2.73 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | kWh/kg | 30 | -0.19 [-0.29, -0.09] | -0.20 | < 0.001 | 0.001 | -0.67 | anlamlı, daha iyi |
| shiitake | ppo_iklim_uzun_belirlenimci | Kalite | 30 | -0.09 [-0.09, -0.09] | -0.09 | < 0.001 | < 0.001 | -7.99 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat zamanlama hatası (gün) | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |

## PPO eğitim tohumu sağlamlığı (net kazanç, TL)

| Tür | Yöntem | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |
|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_belirlenimci | 3 | 25452 | 24066 | 27540 | 1840 |
| shiitake | ppo_iklim_uzun | 3 | 20391 | 15581 | 26606 | 5645 |
| shiitake | ppo_iklim_uzun_belirlenimci | 3 | 22673 | 19301 | 27848 | 4549 |
