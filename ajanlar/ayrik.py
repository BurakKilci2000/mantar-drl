"""Ayrık eylemli PPO (10. hafta): şok ve hasat kararlarını ajan ayrı, iki değerli çıktılarla verir.

Neden: 9. haftada şok ve hasat, sürekli bir çıktının sıfırla eşiklenmesiyle veriliyordu (sarmalayici.py).
Rastgele başlayan politika her 4 saatlik adımda yaklaşık %50 olasılıkla "hasat" der; olgunlaşma 30–48 adım
sürdüğü için ajan olgun mantarı neredeyse hiç görmez (0,5^42 ≈ 2·10^-13) ve dalgaları yaş ≈0'da hasat
etmeyi öğrenir. Çözümün üç parçası:
    1. Ayrık eylem: MultiDiscrete. İklim ayar noktaları kademeli (varsayılan 21 kademe), şok ve hasat 0/1.
    2. Düşük başlangıç olasılığı: hasat ve şok kararlarının ilk olasılığı düşük tutulur (varsayılan %2 ve
       %20). 0,98^42 ≈ 0,43: ajan olgun hasadı erken dönemde görür. Olasılığı sonra kendisi değiştirir.
    3. Eylem maskeleme (sb3-contrib MaskablePPO): geçersiz kararlar seçilemez. Hasat yalnız büyüme
       evresinde, şok yalnız kural yöntemlerinin de kullandığı hazırlık koşulunda (gözlenen kolonizasyon
       ya da kahverengileşme eşiği, dinlenmenin bitmesi) seçilebilir. Maske yalnız gözlemi kullanır.

Modlar:
    ayrik : iklim + şok + hasat ajanda (ana yöntem, "ppo_ayrik")
    iklim : yalnız iklim ajanda; şok ve hasat sabit reçetenin kuralıyla (karşılaştırma, "ppo_iklim", AS2)
    artik : 13. hafta, artık (residual) PPO. Ajan ayar noktasının kendisini değil, sabit reçetenin ayar
            noktasına eklenecek düzeltmeyi seçer; şok ve hasat sabit reçetenin kuralıyla ("ppo_artik").

Artık PPO (Silver ve diğ. 2018, Residual Policy Learning, arXiv:1812.06298; Johannink ve diğ. 2019,
ICRA, doi:10.1109/ICRA.2019.8794127). Neden: shiitakede iklim PPO, 21 kademeye yuvarlanmış reçetenin
(doğrulamada 30.555 TL/döngü) bile gerisinde kaldı; sorun ifade gücü değil, reçeteyi sıfırdan öğrenmek.
Ayarlanmış kural da reçeteden başlayıp dört parametre ayarlıyor; artık PPO aynı reçeteden başlar.
Kurallar (eğitimden önce yazıldı, 20.12.2026):
    * Düzeltme: kademe i için d = kademe_degeri(i) ∈ [−1, 1]; sıcaklık = reçete + d·3 °C,
      nem = reçete + d·10 puan, CO2 = reçete·(1 + d·0,5). Orta kademe (d = 0) reçetenin kendisidir.
      Sonuç eylem sınırlarına (config.yaml → eylem_sinirlari) kırpılır.
    * Başlangıç: politika ağının çıkış sapması orta kademe çevresinde Gauss biçiminde (σ = 3 kademe)
      ayarlanır; eğitimsiz belirlenimci politika reçetenin kendisidir, keşif reçete çevresinde başlar.
    * Eğitim: Tablo 2.3 ayarları, 200 bin adım, tohum 0, 1, 2. Değerlendirme belirlenimci.
    * Doğrulama senaryoları yalnız eğitimin çalıştığını görmek için; seçim yapılmaz.
    * Test (seeds_genis.txt) bir kez: ayarlanmış kurala göre ayrı karşılaştırma ailesi
      (sabit reçete, iklim PPO, artık PPO), Holm düzeltmesi. Sonuç ne olursa raporlanır.
"""

import math

import gymnasium as gym
import numpy as np
import torch
from gymnasium import spaces

from mantar_ortami.ortam import gozlemi_coz
from rakipler.sabit_recete import SabitRecete

MODLAR = ("ayrik", "iklim", "artik")
VARSAYILAN_KADEME = 21
VARSAYILAN_OLASILIK = {"sok": 0.2, "hasat": 0.02}
VARSAYILAN_ARTIK = {"sicaklik_c": 3.0, "bagil_nem": 10.0, "co2_oran": 0.5}   # en uç kademedeki düzeltme
VARSAYILAN_ARTIK_SIGMA = 3.0    # başlangıç dağılımının genişliği (kademe)


def kademe_degeri(i, kademe: int) -> np.ndarray:
    """0 … kademe−1 arasındaki tam sayıyı [−1, 1] aralığına çevirir."""
    return (-1.0 + 2.0 * np.asarray(i, dtype=np.float32) / (kademe - 1)).astype(np.float32)


def sok_gecerli(g: dict, tur_ayarlari: dict) -> bool:
    """Sabit reçetenin şok koşulu: ilk şok hazırlık eşiğinde, sonrakiler dinlenme bitince."""
    ink, biyo, kahve = tur_ayarlari["inkubasyon"], tur_ayarlari["biyoloji"], tur_ayarlari.get("kahverengilesme")
    if kahve is None:
        ilk = g["evre_inkubasyon"] > 0.5 and g["kolonizasyon_gozlenen"] >= ink["kolonizasyon_esigi"]
    else:
        ilk = g["evre_kahverengilesme"] > 0.5 and g["kahverengilesme_orani"] >= kahve["esik"]
    sonraki = g["evre_dinlenme"] > 0.5 and g["evre_gun"] >= biyo["dinlenme_gun"]
    return bool(ilk or sonraki)


def hasat_gecerli(g: dict) -> bool:
    return bool(g["evre_buyume"] > 0.5)


class EylemCozucu:
    """Ajanın MultiDiscrete eylemini ortamın Dict eylemine çevirir; eylem maskesini üretir.
    Eğitimde (AyrikEylem sarmalayıcısı) ve değerlendirmede (PPOAjani) aynı kod kullanılır."""

    def __init__(self, ortam, kademe: int = VARSAYILAN_KADEME, mod: str = "ayrik", artik: dict | None = None):
        if mod not in MODLAR:
            raise ValueError(f"mod {MODLAR} içinden olmalı: {mod}")
        if mod == "artik" and kademe % 2 == 0:
            raise ValueError("Artık modda kademe sayısı tek olmalı (orta kademe = düzeltme yok).")
        self.ortam, self.kademe, self.mod = ortam, kademe, mod
        self.tur_ayarlari = ortam.tur_ayarlari
        self.kural = SabitRecete(ortam) if mod in ("iklim", "artik") else None
        self.artik = {**VARSAYILAN_ARTIK, **(artik or {})}

    def uzay(self) -> spaces.MultiDiscrete:
        boyutlar = [self.kademe] * 3 + ([2, 2] if self.mod == "ayrik" else [])
        return spaces.MultiDiscrete(boyutlar)

    def maske(self, gozlem) -> np.ndarray:
        iklim = np.ones(3 * self.kademe, dtype=bool)
        if self.mod in ("iklim", "artik"):
            return iklim
        g = gozlemi_coz(gozlem)
        return np.concatenate([iklim, [True, sok_gecerli(g, self.tur_ayarlari)], [True, hasat_gecerli(g)]])

    def coz(self, eylem, gozlem) -> dict:
        eylem = np.asarray(eylem, dtype=np.int64)
        if self.mod == "artik":
            g = gozlemi_coz(gozlem)
            d = kademe_degeri(eylem[:3], self.kademe).astype(float)
            t, bn, co2 = self.kural.ayar_fiziksel(g)
            a = self.artik
            ayar = self.ortam.ayar_noktalarini_olcekle(t + d[0] * a["sicaklik_c"], bn + d[1] * a["bagil_nem"],
                                                       co2 * (1.0 + d[2] * a["co2_oran"]))
            return {"ayar": ayar, "karar": np.asarray(self.kural.karar(g), dtype=int)}
        ayar = kademe_degeri(eylem[:3], self.kademe)
        if self.mod == "ayrik":
            karar = eylem[3:5].astype(int)
        else:
            karar = np.asarray(self.kural.eylem_sec(gozlem)["karar"], dtype=int)
        return {"ayar": ayar, "karar": karar}


class AyrikEylem(gym.Wrapper):
    """Eğitim sarmalayıcısı: eylem uzayı MultiDiscrete; MaskablePPO maskeyi action_masks() ile alır."""

    def __init__(self, ortam, kademe: int = VARSAYILAN_KADEME, mod: str = "ayrik", artik: dict | None = None):
        super().__init__(ortam)
        self.cozucu = EylemCozucu(ortam.unwrapped, kademe, mod, artik)
        self.action_space = self.cozucu.uzay()
        self._gozlem = None

    def reset(self, **kwargs):
        gozlem, bilgi = self.env.reset(**kwargs)
        self._gozlem = gozlem
        return gozlem, bilgi

    def step(self, eylem):
        sonuc = self.env.step(self.cozucu.coz(eylem, self._gozlem))
        self._gozlem = sonuc[0]
        return sonuc

    def action_masks(self) -> np.ndarray:
        return self.cozucu.maske(self._gozlem)


def karar_olasiliklarini_baslat(model, kademe: int, p_sok: float, p_hasat: float) -> None:
    """Politika ağının son katmanında şok ve hasat için "1" seçeneğinin sapmasını (bias) ayarlar.
    "0" seçeneğinin sapması 0 olduğundan başlangıçta P(1) ≈ p. Ağırlıklar SB3'te küçük (kazanç 0,01)
    başlatıldığı için çıktı başta neredeyse yalnız sapmadan gelir."""
    sapma = model.policy.action_net.bias
    with torch.no_grad():
        for indeks, p in ((3 * kademe + 1, p_sok), (3 * kademe + 3, p_hasat)):
            sapma[indeks] = math.log(p / (1.0 - p))


def artik_dagilimini_baslat(model, kademe: int, sigma: float = VARSAYILAN_ARTIK_SIGMA) -> None:
    """Artık mod: üç ayar noktasının her biri için çıkış sapmasını −(i − orta)² / (2σ²) yapar.
    Ağırlıklar küçük başlatıldığı için başlangıçta en olası kademe ortadaki, yani düzeltme yok:
    eğitimsiz belirlenimci politika sabit reçetenin kendisidir."""
    orta = (kademe - 1) / 2
    sapma = model.policy.action_net.bias
    degerler = torch.tensor([-((i - orta) ** 2) / (2 * sigma ** 2) for i in range(kademe)], dtype=sapma.dtype)
    with torch.no_grad():
        for j in range(3):
            sapma[j * kademe:(j + 1) * kademe] = degerler
