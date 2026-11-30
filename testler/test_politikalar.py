"""Karşılaştırma yöntemleri (K3): her yöntem her türde geçerli eylem üretir."""

import numpy as np
import pytest

from mantar_ortami.ortam import TURLER, MantarOrtami
from rakipler.ayarlanmis_kural import parametreleri_oku
from rakipler.kural_tabanli import KuralTabanli
from rakipler.sabit_recete import SabitRecete


def politikalar(ortam):
    p = parametreleri_oku()[ortam.tur]
    yield SabitRecete(ortam)
    yield KuralTabanli(ortam)
    yield KuralTabanli(ortam, {k: v for k, v in p.items() if k != "dogrulama_odulu"})


@pytest.mark.parametrize("tur", TURLER)
def test_eylemler_gecerli(ayarlar, tur):
    ortam = MantarOrtami(ayarlar, tur=tur)
    for politika in politikalar(ortam):
        politika.sifirla(0)
        gozlem, _ = ortam.reset(seed=0)
        for _ in range(100):
            eylem = politika.eylem_sec(gozlem)
            assert ortam.action_space.contains({"ayar": np.asarray(eylem["ayar"], dtype=np.float32),
                                                "karar": np.asarray(eylem["karar"], dtype=np.int8)})
            gozlem, _, terminated, truncated, _ = ortam.step(eylem)
            if terminated or truncated:
                break


def test_ayarlanmis_parametreler_her_tur_icin_var():
    p = parametreleri_oku()
    for tur in TURLER:
        assert {"t_daralma", "bn_daralma", "co2_orani", "hasat_esigi"} <= set(p[tur])
