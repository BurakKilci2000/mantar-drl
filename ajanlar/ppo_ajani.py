"""Eğitilmiş PPO modelini, karşılaştırma yöntemleriyle aynı Politika arayüzünden çağırır.

Eylem biçimi modelin yanındaki ayarlar.yaml'dan okunur (egit.py yazar):
    surekli : 9. hafta; Box(5), şok ve hasat sürekli çıktının eşiklenmesiyle (sarmalayici.py)
    ayrik   : 10. hafta; MultiDiscrete + eylem maskesi, MaskablePPO (ayrik.py)
    iklim   : 10. hafta; yalnız iklim ajanda, şok ve hasat sabit reçetenin kuralıyla (ayrik.py)
    artik   : 13. hafta; reçetenin ayar noktasına düzeltme, şok ve hasat reçeteyle (ayrik.py)
"""

from pathlib import Path

import yaml
from stable_baselines3.common.utils import set_random_seed

from rakipler.politika import Politika
from .sarmalayici import duz_eylemi_coz


def eylem_bilgisi(model_yolu: Path) -> dict:
    yol = Path(model_yolu).parent / "ayarlar.yaml"
    if not yol.exists():
        return {"eylem": "surekli"}
    with open(yol, encoding="utf-8") as f:
        a = yaml.safe_load(f) or {}
    return {"eylem": a.get("eylem", "surekli"), "iklim_kademe": a.get("iklim_kademe"),
            "artik_aralik": a.get("artik_aralik")}


class PPOAjani(Politika):
    """belirlenimci=False varsayılandır. Sürekli (eşiklemeli) modelde dağılımın ortalaması eşiği hiç
    geçmeyebilir; 7. hafta ön denemesinde bir tohumun belirlenimci politikası hiç hasat etmedi.
    Ayrık modellerde de aynı ayar kullanılır ki iki tasarım aynı biçimde değerlendirilsin."""
    ad = "ppo"

    def __init__(self, model_yolu: str | Path, ortam=None, belirlenimci: bool = False):
        bilgi = eylem_bilgisi(Path(model_yolu))
        self.eylem = bilgi["eylem"]
        self.belirlenimci = belirlenimci
        if self.eylem == "surekli":
            from stable_baselines3 import PPO
            self.model = PPO.load(str(model_yolu), device="cpu")
            self.cozucu = None
        else:
            from sb3_contrib import MaskablePPO
            from .ayrik import EylemCozucu
            if ortam is None:
                raise ValueError("Ayrık eylemli model için ortam verilmeli (eylem maskesi türün ayarlarına bağlı).")
            self.model = MaskablePPO.load(str(model_yolu), device="cpu")
            self.cozucu = EylemCozucu(ortam.unwrapped, bilgi["iklim_kademe"], self.eylem, bilgi["artik_aralik"])

    def sifirla(self, tohum: int) -> None:
        set_random_seed(tohum)          # örneklemeli eylemler her çalıştırmada aynı olsun

    def eylem_sec(self, gozlem):
        if self.cozucu is None:
            eylem, _ = self.model.predict(gozlem, deterministic=self.belirlenimci)
            return duz_eylemi_coz(eylem)
        eylem, _ = self.model.predict(gozlem, action_masks=self.cozucu.maske(gozlem),
                                      deterministic=self.belirlenimci)
        return self.cozucu.coz(eylem, gozlem)
