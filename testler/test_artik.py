"""13. hafta: artık (residual) PPO. Orta kademe sabit reçetenin kendisi olmalı."""

import numpy as np
import pytest
import yaml

from ajanlar.ayrik import AyrikEylem, EylemCozucu, artik_dagilimini_baslat
from degerlendir import bolum_calistir
from mantar_ortami.ortam import MantarOrtami, gozlemi_coz
from rakipler.politika import Politika
from rakipler.sabit_recete import SabitRecete

ORTA = [10, 10, 10]      # 21 kademede düzeltme yok


def _ortam(tur):
    with open("config.yaml", encoding="utf-8") as f:
        return MantarOrtami(yaml.safe_load(f), tur=tur)


@pytest.mark.parametrize("tur", ["istiridye", "shiitake", "aslan_yelesi"])
def test_orta_kademe_recetenin_kendisi(tur):
    ortam = _ortam(tur)
    recete, cozucu = SabitRecete(ortam), EylemCozucu(ortam, 21, "artik")
    gozlem, _ = ortam.reset(seed=3)
    evreler = set()
    for _ in range(2000):                        # bölüm sonuna kadar: bütün evrelerden geçer
        r, a = recete.eylem_sec(gozlem), cozucu.coz(ORTA, gozlem)
        np.testing.assert_array_equal(a["ayar"], r["ayar"])
        np.testing.assert_array_equal(a["karar"], r["karar"])
        evreler.add(max((k for k in gozlemi_coz(gozlem) if k.startswith("evre_") and k != "evre_gun"),
                        key=lambda k: gozlemi_coz(gozlem)[k]))
        gozlem, _, bitti, kesildi, _ = ortam.step(r)
        if bitti or kesildi:
            break
    assert len(evreler) >= 3


def test_uc_kademeler_duzeltme_kadar_kayar():
    ortam = _ortam("shiitake")
    recete, cozucu = SabitRecete(ortam), EylemCozucu(ortam, 21, "artik")
    gozlem, _ = ortam.reset(seed=0)
    t, bn, co2 = recete.ayar_fiziksel(gozlemi_coz(gozlem))
    alt = ortam.ayar_noktalarina_cevir(cozucu.coz([0, 0, 0], gozlem)["ayar"])
    ust = ortam.ayar_noktalarina_cevir(cozucu.coz([20, 20, 20], gozlem)["ayar"])
    lo, hi = ortam.ayarlar["eylem_sinirlari"]["sicaklik_c"]
    assert alt[0] == pytest.approx(max(lo, t - 3.0), abs=1e-4)
    assert ust[0] == pytest.approx(min(hi, t + 3.0), abs=1e-4)
    assert alt[2] == pytest.approx(max(500.0, co2 * 0.5), rel=1e-4)
    assert ust[2] == pytest.approx(min(8000.0, co2 * 1.5), rel=1e-4)


def test_cift_kademe_reddedilir():
    with pytest.raises(ValueError):
        EylemCozucu(_ortam("istiridye"), 20, "artik")


class _EgitimsizAjan(Politika):
    ad = "egitimsiz_artik"

    def __init__(self, model, cozucu):
        self.model, self.cozucu = model, cozucu

    def eylem_sec(self, gozlem):
        eylem, _ = self.model.predict(gozlem, action_masks=self.cozucu.maske(gozlem), deterministic=True)
        return self.cozucu.coz(eylem, gozlem)


def test_egitimsiz_belirlenimci_politika_recetedir():
    from sb3_contrib import MaskablePPO
    ortam = _ortam("istiridye")
    sarmal = AyrikEylem(_ortam("istiridye"), 21, "artik")
    model = MaskablePPO("MlpPolicy", sarmal, seed=0, device="cpu", n_steps=64, batch_size=32)
    artik_dagilimini_baslat(model, 21)
    ajan = _EgitimsizAjan(model, EylemCozucu(ortam, 21, "artik"))
    a = bolum_calistir(ortam, ajan, 100)
    b = bolum_calistir(ortam, SabitRecete(ortam), 100)
    assert a["net_kazanc_tl"] == pytest.approx(b["net_kazanc_tl"])
