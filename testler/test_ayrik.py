"""Ayrık eylemli PPO (10. hafta): eylem çözme, maske, başlangıç olasılığı, eğit-değerlendir akışı."""

import numpy as np
import pytest

from ajanlar.ayrik import AyrikEylem, EylemCozucu, kademe_degeri, karar_olasiliklarini_baslat
from mantar_ortami.ortam import MantarOrtami, gozlemi_coz
from rakipler.sabit_recete import SabitRecete

TURLER = ["istiridye", "shiitake", "aslan_yelesi"]


def test_kademe_degerleri_uclari_kapsar():
    d = kademe_degeri(np.arange(21), 21)
    assert d[0] == pytest.approx(-1.0) and d[-1] == pytest.approx(1.0) and d[10] == pytest.approx(0.0)


@pytest.mark.parametrize("tur", TURLER)
def test_maske_gecersiz_kararlari_kapatir(ayarlar, tur):
    """Bölüm boyunca maske: hasat yalnız büyüme evresinde, şok yalnız sabit reçetenin şok verdiği koşulda açık."""
    ortam = MantarOrtami(ayarlar, tur=tur)
    cozucu = EylemCozucu(ortam, 21, "ayrik")
    kural = SabitRecete(ortam)
    gozlem, _ = ortam.reset(seed=0)
    bitti, adim = False, 0
    while not bitti:
        g = gozlemi_coz(gozlem)
        m = cozucu.maske(gozlem)
        assert m.shape == (3 * 21 + 4,) and m[:63].all() and m[63] and m[65]
        assert m[66] == (g["evre_buyume"] > 0.5)
        e = kural.eylem_sec(gozlem)
        assert m[64] == bool(e["karar"][0])      # kural şok veriyorsa maske açık, vermiyorsa kapalı
        gozlem, _, t, k, _ = ortam.step(e)
        bitti, adim = t or k, adim + 1
    assert adim > 10


def test_iklim_modu_kurali_kullanir(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    cozucu = EylemCozucu(ortam, 21, "iklim")
    assert list(cozucu.uzay().nvec) == [21, 21, 21]
    gozlem, _ = ortam.reset(seed=0)
    e = cozucu.coz(np.array([10, 10, 10]), gozlem)
    assert np.allclose(e["ayar"], 0.0)
    assert list(e["karar"]) == list(SabitRecete(ortam).eylem_sec(gozlem)["karar"])


def test_baslangic_olasiligi(ayarlar):
    pytest.importorskip("sb3_contrib")
    import torch
    from sb3_contrib import MaskablePPO
    ortam = AyrikEylem(MantarOrtami(ayarlar, tur="istiridye"), 21, "ayrik")
    ortam.reset(seed=0)
    model = MaskablePPO("MlpPolicy", ortam, n_steps=64, batch_size=32, seed=0, device="cpu")
    karar_olasiliklarini_baslat(model, 21, 0.2, 0.02)
    gozlem = torch.as_tensor(ortam.observation_space.sample()[None], dtype=torch.float32)
    dagilim = model.policy.get_distribution(gozlem).distributions
    p_sok = dagilim[3].probs[0, 1].item()
    p_hasat = dagilim[4].probs[0, 1].item()
    assert p_sok == pytest.approx(0.2, abs=0.03) and p_hasat == pytest.approx(0.02, abs=0.01)


@pytest.mark.yavas
@pytest.mark.parametrize("eylem", ["ayrik", "iklim"])
def test_ayrik_egit_degerlendir(eylem, tmp_path):
    pytest.importorskip("sb3_contrib")
    import degerlendir
    import egit
    tohumlar = tmp_path / "t.txt"
    tohumlar.write_text("0\n1\n", encoding="utf-8")
    model_yolu = egit.egit("istiridye", 0, adim=4096, eylem=eylem)
    assert model_yolu.exists() and f"ppo_{eylem}" in str(model_yolu)
    df = degerlendir.calistir([f"ppo_{eylem}"], ["istiridye"], str(tohumlar), "deneme")
    assert len(df) == 2 and (df["yontem"] == f"ppo_{eylem}").all()
    # aynı tohum → aynı sonuç
    from ajanlar.ppo_ajani import PPOAjani
    ortam = MantarOrtami(degerlendir.yaml.safe_load(open("config.yaml", encoding="utf-8")), "istiridye")
    a = degerlendir.bolum_calistir(ortam, PPOAjani(model_yolu, ortam), 5)
    b = degerlendir.bolum_calistir(ortam, PPOAjani(model_yolu, ortam), 5)
    assert a["net_kazanc_tl"] == pytest.approx(b["net_kazanc_tl"])
    # belirlenimci biçim aynı modeli kullanır
    df_b = degerlendir.calistir([f"ppo_{eylem}_belirlenimci"], ["istiridye"], str(tohumlar), "deneme_b")
    assert len(df_b) == 2 and (df_b["egitim_tohumu"] == 0).all()
