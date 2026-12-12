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
"""

import math

import gymnasium as gym
import numpy as np
import torch
from gymnasium import spaces

from mantar_ortami.ortam import gozlemi_coz
from rakipler.sabit_recete import SabitRecete

MODLAR = ("ayrik", "iklim")
VARSAYILAN_KADEME = 21
VARSAYILAN_OLASILIK = {"sok": 0.2, "hasat": 0.02}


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

    def __init__(self, ortam, kademe: int = VARSAYILAN_KADEME, mod: str = "ayrik"):
        if mod not in MODLAR:
            raise ValueError(f"mod {MODLAR} içinden olmalı: {mod}")
        self.ortam, self.kademe, self.mod = ortam, kademe, mod
        self.tur_ayarlari = ortam.tur_ayarlari
        self.kural = SabitRecete(ortam) if mod == "iklim" else None

    def uzay(self) -> spaces.MultiDiscrete:
        boyutlar = [self.kademe] * 3 + ([2, 2] if self.mod == "ayrik" else [])
        return spaces.MultiDiscrete(boyutlar)

    def maske(self, gozlem) -> np.ndarray:
        iklim = np.ones(3 * self.kademe, dtype=bool)
        if self.mod == "iklim":
            return iklim
        g = gozlemi_coz(gozlem)
        return np.concatenate([iklim, [True, sok_gecerli(g, self.tur_ayarlari)], [True, hasat_gecerli(g)]])

    def coz(self, eylem, gozlem) -> dict:
        eylem = np.asarray(eylem, dtype=np.int64)
        ayar = kademe_degeri(eylem[:3], self.kademe)
        if self.mod == "ayrik":
            karar = eylem[3:5].astype(int)
        else:
            karar = np.asarray(self.kural.eylem_sec(gozlem)["karar"], dtype=int)
        return {"ayar": ayar, "karar": karar}


class AyrikEylem(gym.Wrapper):
    """Eğitim sarmalayıcısı: eylem uzayı MultiDiscrete; MaskablePPO maskeyi action_masks() ile alır."""

    def __init__(self, ortam, kademe: int = VARSAYILAN_KADEME, mod: str = "ayrik"):
        super().__init__(ortam)
        self.cozucu = EylemCozucu(ortam.unwrapped, kademe, mod)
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
