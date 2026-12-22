## Fiyat senaryoları: enerji ve su giderleri sonrası ekonomik katkı (TL/döngü)

Senaryolar: dusuk 75 TL/kg, orta 120 TL/kg, yuksek 170 TL/kg. Elektrik 4 TL/kWh, su 0.05 TL/L. Politikalar 120 TL/kg ile eğitildi.
Fark: aynı test senaryosunda yöntem − ayarlanmis_kural; [%95 GA]; p: Holm düzeltmeli Wilcoxon.

### istiridye

| Yöntem | Senaryo | Katkı | Fark | %95 GA | p (Holm) |
|---|---|---:|---:|---|---:|
| sabit_recete | dusuk | 22.286 | -1.806 | -2.125 … -1.467 | 9.31e-08 |
| kural_tabanli | dusuk | 19.794 | -4.298 | -5.187 … -3.562 | 1.3e-08 |
| ayarlanmis_kural | dusuk | 24.091 | – | – | – |
| ppo | dusuk | 18.695 | -5.396 | -6.031 … -4.801 | 1.3e-08 |
| ppo_ayrik | dusuk | 23.608 | -484 | -787 … -116 | 0.00473 |
| ppo_iklim | dusuk | 23.744 | -347 | -752 … 57 | 0.012 |
| ppo_ayrik_belirlenimci | dusuk | 24.495 | 403 | 58 … 775 | 0.00239 |
| ppo_iklim_belirlenimci | dusuk | 24.794 | 702 | 352 … 1.045 | 0.00167 |
| sabit_recete | orta | 37.082 | -2.815 | -3.326 … -2.274 | 1.3e-07 |
| kural_tabanli | orta | 32.885 | -7.013 | -8.436 … -5.836 | 1.3e-08 |
| ayarlanmis_kural | orta | 39.898 | – | – | – |
| ppo | orta | 31.612 | -8.286 | -9.310 … -7.324 | 1.3e-08 |
| ppo_ayrik | orta | 39.355 | -543 | -1.028 … 47 | 0.0108 |
| ppo_iklim | orta | 39.717 | -181 | -831 … 468 | 0.984 |
| ppo_ayrik_belirlenimci | orta | 40.591 | 694 | 139 … 1.290 | 0.00166 |
| ppo_iklim_belirlenimci | orta | 41.067 | 1.170 | 610 … 1.718 | 0.00152 |
| sabit_recete | yuksek | 53.523 | -3.937 | -4.660 … -3.170 | 1.3e-07 |
| kural_tabanli | yuksek | 47.430 | -10.030 | -12.046 … -8.363 | 1.3e-08 |
| ayarlanmis_kural | yuksek | 57.460 | – | – | – |
| ppo | yuksek | 45.964 | -11.496 | -12.954 … -10.128 | 1.3e-08 |
| ppo_ayrik | yuksek | 56.852 | -608 | -1.297 … 225 | 0.0199 |
| ppo_iklim | yuksek | 57.464 | 4 | -918 … 923 | 0.67 |
| ppo_ayrik_belirlenimci | yuksek | 58.476 | 1.016 | 230 … 1.862 | 0.00138 |
| ppo_iklim_belirlenimci | yuksek | 59.149 | 1.689 | 895 … 2.465 | 0.00138 |

Farkın işareti senaryoya göre değişen yöntemler: ppo_iklim

### shiitake

| Yöntem | Senaryo | Katkı | Fark | %95 GA | p (Holm) |
|---|---|---:|---:|---|---:|
| sabit_recete | dusuk | 15.930 | -379 | -440 … -287 | 4.42e-06 |
| kural_tabanli | dusuk | 15.106 | -1.203 | -2.010 … -583 | 4.1e-07 |
| ayarlanmis_kural | dusuk | 16.309 | – | – | – |
| ppo | dusuk | -3.224 | -19.533 | -21.690 … -17.383 | 1.3e-08 |
| ppo_ayrik | dusuk | -798 | -17.107 | -18.852 … -15.238 | 1.3e-08 |
| ppo_iklim | dusuk | 7.178 | -9.132 | -10.336 … -8.066 | 1.3e-08 |
| ppo_ayrik_belirlenimci | dusuk | 63 | -16.247 | -17.984 … -14.490 | 1.3e-08 |
| ppo_iklim_belirlenimci | dusuk | 14.010 | -2.299 | -2.892 … -1.732 | 1.3e-08 |
| sabit_recete | orta | 29.041 | -332 | -432 … -185 | 7.99e-06 |
| kural_tabanli | orta | 27.164 | -2.209 | -3.501 … -1.215 | 1.3e-08 |
| ayarlanmis_kural | orta | 29.373 | – | – | – |
| ppo | orta | -3.076 | -32.449 | -35.896 … -29.001 | 1.3e-08 |
| ppo_ayrik | orta | 1.534 | -27.838 | -30.632 … -24.849 | 1.3e-08 |
| ppo_iklim | orta | 15.416 | -13.957 | -15.877 … -12.247 | 1.3e-08 |
| ppo_ayrik_belirlenimci | orta | 2.654 | -26.719 | -29.501 … -23.905 | 1.3e-08 |
| ppo_iklim_belirlenimci | orta | 25.452 | -3.920 | -4.873 … -3.012 | 1.3e-08 |
| sabit_recete | yuksek | 43.608 | -280 | -424 … -71 | 0.000209 |
| kural_tabanli | yuksek | 40.562 | -3.326 | -5.158 … -1.917 | 1.3e-08 |
| ayarlanmis_kural | yuksek | 43.888 | – | – | – |
| ppo | yuksek | -2.911 | -46.799 | -51.685 … -41.913 | 1.3e-08 |
| ppo_ayrik | yuksek | 4.126 | -39.762 | -43.714 … -35.533 | 1.3e-08 |
| ppo_iklim | yuksek | 24.569 | -19.319 | -22.045 … -16.896 | 1.3e-08 |
| ppo_ayrik_belirlenimci | yuksek | 5.534 | -38.354 | -42.296 … -34.365 | 1.3e-08 |
| ppo_iklim_belirlenimci | yuksek | 38.166 | -5.722 | -7.072 … -4.435 | 1.3e-08 |

Farkın işareti senaryoya göre değişen yöntemler: yok

### aslan_yelesi

| Yöntem | Senaryo | Katkı | Fark | %95 GA | p (Holm) |
|---|---|---:|---:|---|---:|
| sabit_recete | dusuk | 1.863 | -911 | -983 … -832 | 1.3e-08 |
| kural_tabanli | dusuk | 2.348 | -427 | -682 … -220 | 7.08e-08 |
| ayarlanmis_kural | dusuk | 2.774 | – | – | – |
| ppo | dusuk | -3.843 | -6.617 | -7.176 … -6.050 | 1.3e-08 |
| ppo_ayrik | dusuk | -2.622 | -5.396 | -5.946 … -4.845 | 1.3e-08 |
| ppo_iklim | dusuk | 1.145 | -1.629 | -1.862 … -1.396 | 1.3e-08 |
| ppo_ayrik_belirlenimci | dusuk | -3.429 | -6.204 | -6.773 … -5.641 | 1.3e-08 |
| ppo_iklim_belirlenimci | dusuk | 2.463 | -311 | -452 … -167 | 0.000345 |
| sabit_recete | orta | 6.309 | -530 | -645 … -404 | 1.38e-06 |
| kural_tabanli | orta | 6.403 | -436 | -844 … -106 | 0.339 |
| ayarlanmis_kural | orta | 6.839 | – | – | – |
| ppo | orta | -3.809 | -10.648 | -11.541 … -9.740 | 1.3e-08 |
| ppo_ayrik | orta | -2.588 | -9.427 | -10.311 … -8.547 | 1.3e-08 |
| ppo_iklim | orta | 3.766 | -3.073 | -3.444 … -2.700 | 1.3e-08 |
| ppo_ayrik_belirlenimci | orta | -3.418 | -10.257 | -11.167 … -9.358 | 1.3e-08 |
| ppo_iklim_belirlenimci | orta | 5.681 | -1.158 | -1.381 … -930 | 1.3e-08 |
| sabit_recete | yuksek | 11.249 | -107 | -271 … 72 | 0.127 |
| kural_tabanli | yuksek | 10.910 | -446 | -1.022 … 21 | 0.887 |
| ayarlanmis_kural | yuksek | 11.356 | – | – | – |
| ppo | yuksek | -3.771 | -15.127 | -16.393 … -13.844 | 1.3e-08 |
| ppo_ayrik | yuksek | -2.550 | -13.906 | -15.159 … -12.662 | 1.3e-08 |
| ppo_iklim | yuksek | 6.678 | -4.678 | -5.203 … -4.150 | 1.3e-08 |
| ppo_ayrik_belirlenimci | yuksek | -3.405 | -14.761 | -16.046 … -13.487 | 1.3e-08 |
| ppo_iklim_belirlenimci | yuksek | 9.258 | -2.099 | -2.412 … -1.775 | 1.3e-08 |

Farkın işareti senaryoya göre değişen yöntemler: yok

