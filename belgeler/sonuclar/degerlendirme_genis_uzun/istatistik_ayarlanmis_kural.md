## Ortalama ve %95 güven aralığı

Her hücre: ortalama [%95 GA alt, üst]. Birim: test senaryosu; PPO için eğitim tohumlarının ortalaması.

| Tür | Yöntem | n | Net kazanç (TL) | Hasat (kg) | kWh/kg | Kalite | Hasat doğruluğu | Hasat zamanlama hatası (gün) |
|---|---|---|---|---|---|---|---|---|
| shiitake | sabit_recete | 30 | 29041 [25597, 32518] | 303 [274, 331] | 5.22 [4.64, 5.94] | 0.96 [0.93, 0.97] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ayarlanmis_kural | 30 | 29373 [25845, 32893] | 301 [273, 330] | 4.84 [4.30, 5.50] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | 0.18 [0.16, 0.21] |
| shiitake | ppo_iklim_belirlenimci | 30 | 25452 [22212, 28801] | 274 [246, 302] | 5.05 [4.48, 5.73] | 0.92 [0.90, 0.94] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_iklim_uzun | 30 | 20391 [17753, 23004] | 250 [226, 275] | 6.00 [5.30, 6.80] | 0.85 [0.83, 0.86] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |
| shiitake | ppo_iklim_uzun_belirlenimci | 30 | 22673 [19932, 25573] | 262 [237, 288] | 5.03 [4.51, 5.66] | 0.87 [0.85, 0.88] | 1.00 [1.00, 1.00] | 0.17 [0.17, 0.17] |

## Referansa (ayarlanmis_kural) göre eşleştirilmiş karşılaştırma

Fark = yöntem − referans (aynı test senaryosunda). p: Wilcoxon işaretli sıra testi; p (Holm): aynı tür ve ölçütteki karşılaştırmalar için düzeltilmiş. d_z: Cohen etki büyüklüğü. Sonuç sütunundaki yön medyan farka göredir.

| Tür | Yöntem | Ölçüt | n | Ortalama fark [%95 GA] | Medyan fark | p | p (Holm) | d_z | Sonuç |
|---|---|---|---|---|---|---|---|---|---|
| shiitake | sabit_recete | Net kazanç (TL) | 30 | -332 [-434, -183] | -435 | < 0.001 | < 0.001 | -0.92 | anlamlı, daha kötü |
| shiitake | sabit_recete | Hasat (kg) | 30 | 1.45 [0.37, 2.83] | 0.09 | < 0.001 | < 0.001 | 0.41 | anlamlı, daha iyi |
| shiitake | sabit_recete | kWh/kg | 30 | 0.38 [0.34, 0.43] | 0.36 | < 0.001 | < 0.001 | 2.78 | anlamlı, daha kötü |
| shiitake | sabit_recete | Kalite | 30 | -0.00 [-0.00, -0.00] | 0.00 | 0.065 | 0.065 | -0.36 | anlamlı fark yok |
| shiitake | sabit_recete | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | sabit_recete | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Net kazanç (TL) | 30 | -3920 [-4896, -3018] | -2957 | < 0.001 | < 0.001 | -1.49 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat (kg) | 30 | -27.7 [-35.4, -20.4] | -20.4 | < 0.001 | < 0.001 | -1.30 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | kWh/kg | 30 | 0.21 [0.05, 0.39] | 0.03 | 0.077 | 0.077 | 0.43 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Kalite | 30 | -0.04 [-0.04, -0.03] | -0.03 | < 0.001 | < 0.001 | -2.43 | anlamlı, daha kötü |
| shiitake | ppo_iklim_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_belirlenimci | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun | Net kazanç (TL) | 30 | -8982 [-10169, -7947] | -8586 | < 0.001 | < 0.001 | -2.87 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Hasat (kg) | 30 | -51.3 [-58.4, -44.9] | -50.8 | < 0.001 | < 0.001 | -2.67 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | kWh/kg | 30 | 1.16 [0.97, 1.39] | 1.00 | < 0.001 | < 0.001 | 1.90 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Kalite | 30 | -0.11 [-0.11, -0.10] | -0.11 | < 0.001 | < 0.001 | -6.24 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun_belirlenimci | Net kazanç (TL) | 30 | -6699 [-7501, -5897] | -6332 | < 0.001 | < 0.001 | -2.90 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat (kg) | 30 | -39.2 [-44.3, -33.9] | -37.6 | < 0.001 | < 0.001 | -2.68 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | kWh/kg | 30 | 0.19 [0.12, 0.27] | 0.17 | < 0.001 | < 0.001 | 0.92 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | Kalite | 30 | -0.09 [-0.10, -0.09] | -0.09 | < 0.001 | < 0.001 | -9.04 | anlamlı, daha kötü |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat doğruluğu | 30 | 0.00 [0.00, 0.00] | 0.00 | 1.000 | 1.000 | 0.00 | anlamlı fark yok |
| shiitake | ppo_iklim_uzun_belirlenimci | Hasat zamanlama hatası (gün) | 30 | -0.01 [-0.04, 0.00] | 0.00 | 0.465 | 1.000 | -0.23 | anlamlı fark yok |

## PPO eğitim tohumu sağlamlığı (net kazanç, TL)

| Tür | Yöntem | Eğitim tohumu sayısı | Ortalama | En kötü tohum | En iyi tohum | Tohumlar arası std |
|---|---|---|---|---|---|---|
| shiitake | ppo_iklim_belirlenimci | 3 | 25452 | 24066 | 27540 | 1840 |
| shiitake | ppo_iklim_uzun | 3 | 20391 | 15581 | 26606 | 5645 |
| shiitake | ppo_iklim_uzun_belirlenimci | 3 | 22673 | 19301 | 27848 | 4549 |
