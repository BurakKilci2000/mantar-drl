"""Analiz modülleri (9. hafta): karar ölçütleri ve istatistik fonksiyonları."""

import math

import numpy as np
import pandas as pd
import pytest

from analiz.istatistik import analiz_et, eslestirilmis_test, holm
from analiz.karar_metrikleri import KararIzleyici, siniflandirma_olcutleri
from mantar_ortami.ortam import MantarOrtami, gozlemi_coz
from rakipler.politika import Politika
from rakipler.sabit_recete import SabitRecete


class HasatYasi(Politika):
    """Sabit reçetenin iklimini kullanır ama hasadı verilen meyve yaşında yapar (None: hiç hasat yok)."""

    def __init__(self, ortam, yas):
        self.temel, self.yas = SabitRecete(ortam), yas

    def eylem_sec(self, gozlem):
        e = self.temel.eylem_sec(gozlem)
        g = gozlemi_coz(gozlem)
        hasat = self.yas is not None and g["evre_buyume"] > 0.5 and g["meyve_yas_gun"] >= self.yas
        e["karar"] = np.array([e["karar"][0], int(hasat)])
        return e


def izle(ortam, politika, tohum=0):
    politika.sifirla(tohum)
    gozlem, _ = ortam.reset(seed=tohum)
    iz, bitti = KararIzleyici(ortam), False
    while not bitti:
        eylem = politika.eylem_sec(gozlem)
        iz.once(eylem)
        gozlem, _, terminated, truncated, bilgi = ortam.step(eylem)
        iz.sonra(bilgi)
        bitti = terminated or truncated
    return iz.ozet()


def test_siniflandirma_olcutleri():
    o = siniflandirma_olcutleri(tp=6, fp=2, fn=4, dalga=10)
    assert o["hasat_kesinlik"] == pytest.approx(0.75)
    assert o["hasat_duyarlilik"] == pytest.approx(0.6)
    assert o["hasat_dogruluk"] == pytest.approx(0.6)
    assert o["hasat_f1"] == pytest.approx(2 * 0.75 * 0.6 / 1.35)
    assert siniflandirma_olcutleri(0, 0, 3, 3)["hasat_f1"] == 0.0
    assert math.isnan(siniflandirma_olcutleri(0, 0, 0, 0)["hasat_f1"])


def test_sabit_recete_zamaninda_hasat(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    o = izle(ortam, SabitRecete(ortam))
    assert o["dalga_sayisi"] == len(ayarlar["turler"]["istiridye"]["biyoloji"]["dalga_paylari"])
    assert o["hasat_dogruluk"] == 1.0 and o["hasat_f1"] == 1.0
    assert o["sicaklik_rmse_c"] < 1.0


def test_erken_hasat_yanlis_pozitif(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    o = izle(ortam, HasatYasi(ortam, yas=1.0))
    assert o["hasat_erken"] == o["dalga_sayisi"] > 0
    assert o["hasat_kesinlik"] == 0.0 and o["hasat_f1"] == 0.0
    assert o["zamanlama_mae_gun"] == pytest.approx(4.0, abs=0.2)


def test_hasat_yapmayan_politika_hepsini_kacirir(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    o = izle(ortam, HasatYasi(ortam, yas=None))
    assert o["dalga_sayisi"] > 0 and o["hasat_kacirildi"] == o["dalga_sayisi"]
    assert o["hasat_duyarlilik"] == 0.0 and math.isnan(o["zamanlama_mae_gun"])


def test_holm():
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    sonuc = holm([0.2, float("nan")])
    assert sonuc[0] == pytest.approx(0.2) and math.isnan(sonuc[1])


def test_eslestirilmis_test():
    assert eslestirilmis_test(np.zeros(10))["p_wilcoxon"] == 1.0
    r = eslestirilmis_test(np.linspace(1, 3, 30))
    assert r["p_wilcoxon"] < 0.001 and r["d_z"] > 0


def test_analiz_esit_yontemler_anlamsiz_farkli_yontem_anlamli():
    rng = np.random.default_rng(0)
    satirlar = []
    for t in range(30):
        temel = rng.normal(1000, 100)
        for yontem, kayma in [("sabit_recete", 0.0), ("ayni", 0.0), ("iyi", 50.0)]:
            satirlar.append({"tur": "istiridye", "yontem": yontem, "egitim_tohumu": -1, "test_tohumu": t,
                             "net_kazanc_tl": temel + kayma + rng.normal(0, 5), "hasat_kg": 300.0,
                             "kwh_kg": 2.0, "ortalama_kalite": 1.0, "hasat_tp": 3, "dalga_sayisi": 3,
                             "zamanlama_mae_gun": 0.0})
    _, gu, kars = analiz_et(pd.DataFrame(satirlar), "sabit_recete")
    k = kars[kars["olcut"] == "net_kazanc_tl"].set_index("yontem")
    assert not k.loc["ayni", "anlamli"]
    assert k.loc["iyi", "anlamli"] and k.loc["iyi", "gu_alt"] > 0
    ort = gu[(gu["yontem"] == "iyi") & (gu["olcut"] == "net_kazanc_tl")].iloc[0]
    assert ort["gu_alt"] < ort["ortalama"] < ort["gu_ust"]


def test_az_ornekli_karsilastirma_isaretlenir():
    """Yalnız 3 eşleşen senaryo varsa sonuç 'yetersiz örnek' olmalı, 'anlamlı fark yok' değil."""
    from analiz.istatistik import markdown, ppo_tohum_sagligi
    satirlar = [{"tur": "shiitake", "yontem": y, "egitim_tohumu": -1, "test_tohumu": t,
                 "net_kazanc_tl": 100.0 * t + (5 if y == "x" else 0), "hasat_kg": 1.0, "kwh_kg": 1.0,
                 "ortalama_kalite": 1.0, "hasat_tp": 1, "dalga_sayisi": 1, "zamanlama_mae_gun": 0.0}
                for t in range(3) for y in ["sabit_recete", "x"]]
    df = pd.DataFrame(satirlar)
    _, gu, kars = analiz_et(df, "sabit_recete")
    assert "yetersiz örnek" in markdown(gu, kars, ppo_tohum_sagligi(df), "sabit_recete")
