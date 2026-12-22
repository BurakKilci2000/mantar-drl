| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 30798 ± 2425 | 276 ± 20 | 0.54 ± 0.04 | 1.00 ± 0.00 | 2.16 ± 0.21 | 0.20 ± 0.03 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 35292 ± 3093 | 313 ± 26 | 0.61 ± 0.05 | 1.00 ± 0.00 | 1.81 ± 0.20 | 0.16 ± 0.02 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 37819 ± 4152 | 335 ± 34 | 0.66 ± 0.07 | 1.00 ± 0.00 | 1.76 ± 0.27 | 0.62 ± 0.09 | 0.00 ± 0.00 | 50.2 ± 0.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 37690 ± 2733 | 347 ± 23 | 0.68 ± 0.05 | 0.96 ± 0.02 | 1.70 ± 0.19 | 0.51 ± 0.21 | 0.00 ± 0.00 | 51.1 ± 0.6 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.30 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.2 ± 1.4 | 1.23 ± 0.04 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.26 ± 0.15 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.8 ± 3.4 | 1.79 ± 0.09 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
