| Tür | Yöntem | Cihaz | Karar sayısı | Karar (ms, medyan) | Karar (ms, %95) | Karar (ms, en çok) | Simülasyon adımı (ms, medyan) | Bölüm (s) |
|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | cpu | 300 | 0.017 | 0.020 | 0.045 | 0.445 | 0.14 |
| istiridye | kural_tabanli | cpu | 300 | 0.020 | 0.024 | 0.059 | 0.468 | 0.15 |
| istiridye | ayarlanmis_kural | cpu | 300 | 0.018 | 0.021 | 0.045 | 0.442 | 0.14 |
| istiridye | ppo | cpu | 326 | 0.327 | 0.654 | 2.206 | 0.499 | 0.30 |
| shiitake | sabit_recete | cpu | 942 | 0.018 | 0.031 | 0.062 | 0.451 | 0.47 |
| shiitake | kural_tabanli | cpu | 942 | 0.018 | 0.025 | 0.068 | 0.453 | 0.46 |
| shiitake | ayarlanmis_kural | cpu | 942 | 0.018 | 0.022 | 0.073 | 0.427 | 0.43 |
| shiitake | ppo | cpu | 1200 | 0.320 | 0.578 | 1.016 | 0.460 | 1.07 |
| aslan_yelesi | sabit_recete | cpu | 585 | 0.017 | 0.025 | 0.125 | 0.430 | 0.27 |
| aslan_yelesi | kural_tabanli | cpu | 585 | 0.019 | 0.033 | 0.082 | 0.468 | 0.30 |
| aslan_yelesi | ayarlanmis_kural | cpu | 585 | 0.019 | 0.033 | 0.069 | 0.468 | 0.30 |
| aslan_yelesi | ppo | cpu | 688 | 0.371 | 0.624 | 0.933 | 0.528 | 0.70 |

Ölçüm ortamı: Intel64 Family 6 Model 165 Stepping 2, GenuineIntel, Python 3.10.9, Windows. Karar aralığı 4 saat = 14 400 000 ms.
