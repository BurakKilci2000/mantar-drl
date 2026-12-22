| Tür | Yöntem | Net kazanç (TL) | Hasat (kg) | BV | Kalite | kWh/kg | Su (L/kg) | İhlal oranı | Döngü (gün) | n |
|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 853 ± 253 | 32.6 ± 2.5 | 0.06 ± 0.00 | 0.83 ± 0.00 | 18.3 ± 1.9 | 1.73 ± 0.22 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ayarlanmis_kural | 15896 ± 2020 | 168 ± 19 | 0.33 ± 0.04 | 0.90 ± 0.00 | 3.40 ± 0.50 | 0.30 ± 0.05 | 0.00 ± 0.00 | 50.2 ± 0.2 | 30 |
| istiridye | ppo_iklim_belirlenimci | 32420 ± 4517 | 305 ± 40 | 0.60 ± 0.08 | 0.95 ± 0.00 | 1.95 ± 0.37 | 0.69 ± 0.11 | 0.00 ± 0.00 | 50.2 ± 0.2 | 90 |
| istiridye | ppo_ayrik_belirlenimci | 29627 ± 4024 | 313 ± 27 | 0.61 ± 0.05 | 0.85 ± 0.06 | 1.92 ± 0.22 | 0.57 ± 0.22 | 0.00 ± 0.00 | 51.7 ± 0.9 | 90 |

Ortalama ± standart sapma; n = bölüm sayısı (ppo için eğitim tohumu × test tohumu).

**Karar ölçütleri**

| Tür | Yöntem | Hasat doğruluğu | Kesinlik | Duyarlılık | F1 | Hasat zamanlama hatası (gün) | Erken şok | Şok gecikmesi (saat) | Sıcaklık izleme RMSE (°C) | Nem izleme RMSE (%) | Karar süresi (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| istiridye | sabit_recete | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.10 ± 0.00 | 3.30 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ayarlanmis_kural | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.73 ± 0.91 | 3.96 ± 1.55 | 0.11 ± 0.00 | 2.41 ± 0.14 | 0.02 ± 0.00 |
| istiridye | ppo_iklim_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 ± 0.00 | 1.52 ± 0.90 | 4.01 ± 1.54 | 0.11 ± 0.00 | 11.2 ± 1.4 | 1.22 ± 0.04 |
| istiridye | ppo_ayrik_belirlenimci | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 ± 0.21 | 1.54 ± 1.00 | 3.87 ± 1.43 | 0.11 ± 0.00 | 11.9 ± 3.3 | 1.81 ± 0.11 |

Hasat ölçütleri dalga bazlıdır ve bütün bölümlerin TP/FP/FN toplamından hesaplanır (doğru pencere: optimum hasat yaşı ± config.yaml → analiz.hasat_pencere_gun). Tanımlar: analiz/karar_metrikleri.py.
