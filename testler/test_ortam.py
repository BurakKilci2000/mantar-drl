"""Simülasyon ortamı (K1): Gymnasium arayüzü, belirlenimcilik ve ödül tutarlılığı."""

import numpy as np
import pytest
from gymnasium.utils.env_checker import check_env

from conftest import bolumu_calistir
from mantar_ortami.ortam import GOZLEM_ANAHTARLARI, TURLER, MantarOrtami, gozlemi_coz
from rakipler.sabit_recete import SabitRecete


@pytest.mark.parametrize("tur", TURLER)
def test_gymnasium_arayuzu(ayarlar, tur):
    """Gymnasium'un kendi denetleyicisi: uzaylar, reset/step imzaları, tohumla tekrarlanabilirlik."""
    check_env(MantarOrtami(ayarlar, tur=tur), skip_render_check=True)


@pytest.mark.parametrize("tur", TURLER)
def test_gozlem_bicimi(ayarlar, tur):
    ortam = MantarOrtami(ayarlar, tur=tur)
    gozlem, bilgi = ortam.reset(seed=0)
    assert gozlem.shape == (len(GOZLEM_ANAHTARLARI),)
    assert np.isfinite(gozlem).all()
    assert ortam.observation_space.contains(gozlem)
    assert set(bilgi["gozlem"]) == set(GOZLEM_ANAHTARLARI)
    assert gozlemi_coz(gozlem)[f"tur_{tur}"] == 1.0


def test_ayni_tohum_ayni_sonuc(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    _, odul1, b1 = bolumu_calistir(ortam, SabitRecete(ortam), tohum=3)
    _, odul2, b2 = bolumu_calistir(ortam, SabitRecete(ortam), tohum=3)
    assert odul1 == pytest.approx(odul2)
    assert b1["ozet"]["hasat_kg"] == pytest.approx(b2["ozet"]["hasat_kg"])


def test_farkli_tohum_farkli_senaryo(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="shiitake")
    _, _, b1 = bolumu_calistir(ortam, SabitRecete(ortam), tohum=0)
    _, _, b2 = bolumu_calistir(ortam, SabitRecete(ortam), tohum=1)
    assert b1["ozet"]["potansiyel_bv"] != b2["ozet"]["potansiyel_bv"]


@pytest.mark.parametrize("tur", TURLER)
def test_odul_net_kazanca_esit(ayarlar, tur):
    """Adım ödüllerinin TL toplamı = hasat değeri − enerji maliyeti − su maliyeti (öneri formu 3.2)."""
    ortam = MantarOrtami(ayarlar, tur=tur)
    adim, odul_tl, bilgi = bolumu_calistir(ortam, SabitRecete(ortam))
    eko, z = ayarlar["ekonomi"], bilgi["ozet"]
    beklenen = (ortam.biyoloji.hasat_deger_kg * eko["mantar_tl_kg"]
                - z["enerji_kwh"] * eko["elektrik_tl_kwh"] - z["su_l"] * eko["su_tl_litre"])
    assert odul_tl == pytest.approx(beklenen, rel=1e-6, abs=1e-6)
    assert adim <= ortam.maks_adim


@pytest.mark.parametrize("tur", TURLER)
def test_ayar_noktasi_donusumu(ayarlar, tur):
    """Fiziksel ayar → [-1, 1] → fiziksel dönüşümü kayıpsızdır (sınırlar içinde)."""
    ortam = MantarOrtami(ayarlar, tur=tur)
    for t, bn, co2 in [(15.0, 85.0, 1000.0), (8.0, 60.0, 500.0), (30.0, 98.0, 8000.0)]:
        geri = ortam.ayar_noktalarina_cevir(ortam.ayar_noktalarini_olcekle(t, bn, co2))
        assert geri == pytest.approx((t, bn, co2), rel=1e-5)


def test_kaynak_sayaclari_artar(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    politika = SabitRecete(ortam)
    gozlem, _ = ortam.reset(seed=0)
    enerji, su = 0.0, 0.0
    for _ in range(50):
        gozlem, _, terminated, truncated, bilgi = ortam.step(politika.eylem_sec(gozlem))
        assert bilgi["enerji_kwh"] >= 0.0 and bilgi["su_l"] >= 0.0
        assert ortam.sayac.enerji_kwh >= enerji and ortam.sayac.su_l >= su
        enerji, su = ortam.sayac.enerji_kwh, ortam.sayac.su_l
