"""Fiyat senaryoları (10. hafta): yeniden hesaplanan katkı, ortamın topladığı net kazançla aynı olmalı."""

import pandas as pd
import pytest
import yaml

import degerlendir
from analiz import fiyat_senaryolari


@pytest.fixture
def tek_tohum(tmp_path):
    yol = tmp_path / "tohumlar.txt"
    yol.write_text("0\n", encoding="utf-8")
    return str(yol)


def test_egitim_fiyatinda_katki_net_kazanca_esit(tek_tohum):
    df = degerlendir.calistir(["sabit_recete"], ["istiridye"], tek_tohum, "deneme")
    with open("config.yaml", encoding="utf-8") as f:
        ekonomi = yaml.safe_load(f)["ekonomi"]
    assert fiyat_senaryolari.tutarlilik_denetimi(df, ekonomi) < 0.01


def test_senaryolar_fiyatla_monoton(tek_tohum):
    df = degerlendir.calistir(["sabit_recete"], ["istiridye"], tek_tohum, "deneme")
    with open("config.yaml", encoding="utf-8") as f:
        ekonomi = yaml.safe_load(f)["ekonomi"]
    s = ekonomi["fiyat_senaryolari"]
    katki = {ad: float(fiyat_senaryolari.ekonomik_katki(df, fiyat, ekonomi).iloc[0]) for ad, fiyat in s.items()}
    assert katki["dusuk"] < katki["orta"] < katki["yuksek"]


def test_senaryo_tablosu_uretilir(tek_tohum, tmp_path):
    iki = tmp_path / "iki.txt"
    iki.write_text("0\n1\n", encoding="utf-8")
    degerlendir.calistir(["sabit_recete", "kural_tabanli"], ["istiridye"], str(iki), "deneme")
    tablo = fiyat_senaryolari.calistir("deneme", "sabit_recete")
    assert set(tablo["senaryo"]) == {"dusuk", "orta", "yuksek"}
    assert isinstance(tablo, pd.DataFrame) and len(tablo) == 3 * 2
