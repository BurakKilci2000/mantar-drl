# Eğitilmiş PPO modelleri

Rapordaki PPO sonuçlarını üreten modeller. Klasör yapısı `runs/` ile aynıdır: `<yöntem>/<tür>/<eğitim tohumu>/`. Her klasörde `model.zip` (Stable-Baselines3), `ayarlar.yaml` (eylem biçimi ve eğitim ayarları), `progress.csv` (kayıplar) ve `izleme.monitor.csv` (bölüm ödülleri) vardır.

| Klasör | Yöntem | Türler | Eğitim tohumları |
|---|---|---|---|
| `ppo_iklim` | yalnız iklim PPO, ana yöntem | istiridye, shiitake, aslan_yelesi | 0, 1, 2 |
| `ppo_ayrik` | ayrık PPO | istiridye, shiitake, aslan_yelesi | 0, 1, 2 |
| `ppo_artik` | artık PPO (Bölüm 3.12) | istiridye, shiitake, aslan_yelesi | 0, 1, 2 |
| `ppo` | eşikleme, ilk tasarım (Tablo 3.2) | istiridye, shiitake, aslan_yelesi | 0, 1, 2 |
| `ppo_iklim_uzun` | yalnız iklim PPO, 600 bin adım (Bölüm 3.2) | shiitake | 0, 1, 2 |
| `ppo_iklim_hpo` | aramada bulunan ayar, tek iş parçacığı (Tablo 3.10) | shiitake | 0, 1, 2 |
| `ppo_iklim_kontrol` | Tablo 2.3 ayarları, tek iş parçacığı (Tablo 3.10) | shiitake | 0, 1, 2 |
| `ppo_iklim_tekrar` | Tablo 2.3 ayarları, çok iş parçacığı; ana modelle aynı ağırlıklar (Bölüm 3.11) | shiitake | 0 |

Panel bu klasörü `runs/` altında model yoksa kendiliğinden okur. Değerlendirme ve analiz komutları modelleri `runs/` altında arar; eğitimi atlamak için önce:

```
python -m betikler.teslim_hazirla --hazir-modeller
```

PPO sonuçları PyTorch sürümüne ve işlemcinin iş parçacığı sayısına duyarlıdır; aynı modeli yeniden eğitmek için `04_Kurulum/README.md`, Bölüm 5'e bakın.
