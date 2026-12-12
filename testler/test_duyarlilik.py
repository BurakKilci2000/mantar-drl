"""10. hafta: duyarlılık analizi (CO2 eğrisi, taslak gecikmesi, biyoloji CO2 sınırı)."""

import numpy as np
import pytest
import yaml

from analiz.duyarlilik import SENARYOLAR, birlestir, calistir, senaryo_ayarlari
from mantar_ortami.biyoloji import BUYUME, PIN, Biyoloji
from mantar_ortami.stres import co2_buyume, co2_buyume_duzlesen, taslak_hizi


@pytest.fixture
def ayarlar():
    with open("config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_duzlesen_egri():
    taban = co2_buyume(1000, 420, 1000, 0.2)
    assert co2_buyume_duzlesen(800, 420, 1000, 0.2, 0.25, 0.35) == co2_buyume(800, 420, 1000, 0.2)
    assert co2_buyume_duzlesen(2000, 420, 1000, 0.2, 0.25, 0.35) == pytest.approx(taban * 0.75)
    assert co2_buyume_duzlesen(3000, 420, 1000, 0.2, 0.25, 0.35) == pytest.approx(taban * 0.65)
    assert co2_buyume_duzlesen(9000, 420, 1000, 0.2, 0.25, 0.35) == pytest.approx(taban * 0.65)   # düzleşme


def test_taslak_hizi():
    assert taslak_hizi(900, 1000, 0.5, 1.0) == 1.0
    assert taslak_hizi(2000, 1000, 0.5, 1.0) == pytest.approx(1 / 1.5)
    assert taslak_hizi(9000, 1000, 0.5, 1.0) == pytest.approx(0.5)       # en çok +%100
    assert taslak_hizi(1000, 800, 4.0, 1.0) == pytest.approx(1 / 1.8)


def _taslak_suresi(ayarlar, tur, co2):
    ta = ayarlar["turler"][tur]
    b = Biyoloji(ta, 10.0, ayarlar["co2_buyume"], 420.0)
    b.sifirla(np.random.default_rng(0), False, False)
    b._gec(PIN)
    saat = 0.0
    while b.evre == PIN:
        b.alt_adim(0.25, 15.0, 90.0, co2, 1.0, 1.0)
        saat += 0.25
    assert b.evre == BUYUME
    return saat / 24.0


def test_taslak_gecikmesi_kapaliyken_degismez(ayarlar):
    pin = ayarlar["turler"]["istiridye"]["biyoloji"]["pin_gun"]
    assert _taslak_suresi(ayarlar, "istiridye", 2500) == pytest.approx(pin, abs=0.01)
    acik = senaryo_ayarlari(ayarlar, "taslak_won")
    assert _taslak_suresi(acik, "istiridye", 800) == pytest.approx(pin, abs=0.01)
    assert _taslak_suresi(acik, "istiridye", 2000) == pytest.approx(1.5 * pin, abs=0.01)


def test_senaryolar_tabani_degistirmez(ayarlar):
    once = yaml.safe_dump(ayarlar)
    for ad in SENARYOLAR:
        senaryo_ayarlari(ayarlar, ad)
    assert yaml.safe_dump(ayarlar) == once
    s = senaryo_ayarlari(ayarlar, "ppo_aleyhine")
    assert s["co2_buyume"]["egri"] == "duzlesen" and s["co2_buyume"]["taslak_gecikmesi"]["acik"]
    assert s["co2_buyume"]["erken_etki"] == ayarlar["co2_buyume"]["erken_etki"]
    s = senaryo_ayarlari(ayarlar, "shiitake_3000")
    m = s["turler"]["shiitake"]["meyvelenme"]
    assert m["co2_biyoloji_iyi_maks_ppm"] == 3000.0 and m["co2_iyi_maks_ppm"] == 1000.0   # kurallar eski sınırda
    s = senaryo_ayarlari(ayarlar, "istiridye_1000_taslak_won")
    assert s["turler"]["istiridye"]["meyvelenme"]["co2_biyoloji_iyi_maks_ppm"] == 1000.0
    assert s["turler"]["istiridye"]["meyvelenme"]["co2_iyi_maks_ppm"] == 3000.0
    assert s["co2_buyume"]["taslak_gecikmesi"]["esik_ppm"] == 1000.0
    assert birlestir({"a": {"b": 1, "c": 2}}, {"a": {"b": 3}}) == {"a": {"b": 3, "c": 2}}


def test_duyarlilik_kurallarla(tmp_path, monkeypatch):
    monkeypatch.setenv("MANTAR_RUNS_DIR", str(tmp_path))
    tohum = tmp_path / "t.txt"
    tohum.write_text("0\n1\n2\n3\n4\n5\n", encoding="utf-8")
    ozet = calistir(["taslak_chi", "co2_sert"], ["istiridye"], str(tohum),
                    yontemler=["sabit_recete", "ayarlanmis_kural", "kural_tabanli"])
    assert set(ozet["senaryo"]) == {"taslak_chi", "co2_sert"}
    assert (tmp_path / "duyarlilik" / "ozet.md").exists()
    # kurallar CO2'yi ≤ 1.000 ppm'de tuttuğu için taslak gecikmesi onları etkilemez
    import pandas as pd
    a = pd.read_csv(tmp_path / "duyarlilik" / "taslak_chi" / "sonuclar.csv")
    assert (a["hasat_kg"] > 0).all()


def test_jang_tablosu(ayarlar):
    s = senaryo_ayarlari(ayarlar, "istiridye_jang")
    b = Biyoloji(s["turler"]["istiridye"], 10.0, s["co2_buyume"], 420.0)
    assert b._co2_carpani(300, 3000) == pytest.approx(1.0)
    assert b._co2_carpani(3000, 3000) == pytest.approx(201 / 289)
    assert b._co2_carpani(2000, 3000) == pytest.approx((251 + 201) / 2 / 289)
    assert b._co2_carpani(9000, 3000) == pytest.approx(53 / 289)
    t = Biyoloji(ayarlar["turler"]["istiridye"], 10.0, ayarlar["co2_buyume"], 420.0)   # temel: tablo yok
    assert t._co2_carpani(3000, 3000) == pytest.approx(0.8)
