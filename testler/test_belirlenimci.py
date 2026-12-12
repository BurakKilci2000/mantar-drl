"""10. hafta: örneklemeli / belirlenimci PPO seçimi."""

import pandas as pd

import degerlendir
from analiz.belirlenimci_secim import sec


def test_yontem_adi_cozulur():
    assert degerlendir.ppo_ayari("ppo_iklim") == ("ppo_iklim", False)
    assert degerlendir.ppo_ayari("ppo_iklim_belirlenimci") == ("ppo_iklim", True)
    assert degerlendir.ppo_ayari("ppo_ayrik_belirlenimci") == ("ppo_ayrik", True)


def test_secim_kurali():
    satir = []
    for e in (0, 1):
        for t in (100, 101):
            satir.append({"tur": "istiridye", "yontem": "ppo_iklim", "egitim_tohumu": e, "test_tohumu": t,
                          "net_kazanc_tl": 100.0, "hasatsiz": False})
            satir.append({"tur": "istiridye", "yontem": "ppo_iklim_belirlenimci", "egitim_tohumu": e,
                          "test_tohumu": t, "net_kazanc_tl": 110.0 if t == 100 else 95.0, "hasatsiz": False})
            satir.append({"tur": "shiitake", "yontem": "ppo_iklim", "egitim_tohumu": e, "test_tohumu": t,
                          "net_kazanc_tl": 50.0, "hasatsiz": False})
            satir.append({"tur": "shiitake", "yontem": "ppo_iklim_belirlenimci", "egitim_tohumu": e,
                          "test_tohumu": t, "net_kazanc_tl": 50.0, "hasatsiz": True})
    s = sec(pd.DataFrame(satir)).set_index("tur")
    assert s.loc["istiridye", "secim"] == "belirlenimci"          # ortalama 102,5 > 100
    assert s.loc["istiridye", "belirlenimci_iyi_cift"] == 2 and s.loc["istiridye", "cift"] == 4
    assert s.loc["shiitake", "secim"] == "orneklemeli"            # eşitlikte varsayılan kalır
    assert s.loc["shiitake", "hasatsiz_belirlenimci"] == 4


def test_uzun_egitim_klasoru():
    import egit
    assert egit.klasor_adi("iklim") == "ppo_iklim"
    assert egit.klasor_adi("iklim", "uzun") == "ppo_iklim_uzun"
    assert degerlendir.ppo_ayari("ppo_iklim_uzun_belirlenimci") == ("ppo_iklim_uzun", True)
