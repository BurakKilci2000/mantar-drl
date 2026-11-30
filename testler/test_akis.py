"""Sistem entegrasyon testleri: ortam → politika → değerlendirme → istatistik → arayüz zinciri.

Hızlı testler birkaç saniye sürer. "yavas" işaretli olanlar küçük bir PPO eğitimi yapar ya da
Streamlit arayüzünü başlatır (her biri yaklaşık 10–60 saniye).
"""

import os
from pathlib import Path

import pandas as pd
import pytest

import degerlendir
from analiz import gecikme, istatistik
from mantar_ortami.ortam import MantarOrtami
from raporlama.bolum_kaydi import bolum_kaydi
from rakipler.sabit_recete import SabitRecete

KURAL_YONTEMLERI = ["sabit_recete", "kural_tabanli", "ayarlanmis_kural"]


def runs() -> Path:
    return Path(os.environ["MANTAR_RUNS_DIR"])


@pytest.fixture
def iki_tohum(tmp_path):
    yol = tmp_path / "tohumlar.txt"
    yol.write_text("0\n1\n", encoding="utf-8")
    return str(yol)


def test_degerlendirme_akisi(iki_tohum):
    df = degerlendir.calistir(KURAL_YONTEMLERI, ["istiridye", "aslan_yelesi"], iki_tohum, "deneme")
    assert len(df) == 3 * 2 * 2
    klasor = runs() / "deneme"
    for dosya in ["sonuclar.csv", "ozet.csv", "ozet.md", "karsilastirma.png"]:
        assert (klasor / dosya).exists(), dosya
    sutunlar = set(pd.read_csv(klasor / "sonuclar.csv").columns)
    assert {"net_kazanc_tl", "hasat_f1", "zamanlama_mae_gun", "sok_gecikme_saat", "karar_ms"} <= sutunlar
    assert "Karar ölçütleri" in (klasor / "ozet.md").read_text(encoding="utf-8")


def test_istatistik_akisi(iki_tohum):
    degerlendir.calistir(KURAL_YONTEMLERI, ["istiridye"], iki_tohum, "deneme")
    istatistik.calistir("deneme", "sabit_recete")
    klasor = runs() / "deneme"
    for dosya in ["istatistik_gu.csv", "istatistik_karsilastirma.csv", "istatistik.md", "dagilim_net_kazanc_tl.png"]:
        assert (klasor / dosya).exists(), dosya
    kars = pd.read_csv(klasor / "istatistik_karsilastirma.csv")
    assert set(kars["yontem"]) == {"kural_tabanli", "ayarlanmis_kural"}


def test_eksik_ppo_modeli_atlanir(iki_tohum):
    """PPO modeli yoksa değerlendirme durmaz, yöntem uyarıyla atlanır."""
    df = degerlendir.calistir(["sabit_recete", "ppo"], ["istiridye"], iki_tohum, "deneme")
    assert set(df["yontem"]) == {"sabit_recete"}


def test_bolum_kaydi_arayuz_verisi(ayarlar):
    ortam = MantarOrtami(ayarlar, tur="istiridye")
    tablo, ozet = bolum_kaydi(ortam, SabitRecete(ortam), tohum=0)
    assert len(tablo) == ortam.adim_sayisi
    assert tablo["toplam_hasat_kg"].iloc[-1] == pytest.approx(ozet["hasat_kg"])
    assert tablo["gun"].is_monotonic_increasing


def test_gecikme_olcumu():
    df = gecikme.calistir(["sabit_recete"], ["istiridye"])
    assert (runs() / "gecikme" / "gecikme.md").exists()
    assert df.loc[0, "karar_ms_medyan"] < 50.0


@pytest.mark.yavas
def test_ppo_egit_kaydet_yukle_degerlendir(iki_tohum):
    """Küçük bir PPO eğitimi → model.zip ve kayıp kaydı → değerlendirmede aynı arayüzle kullanım."""
    pytest.importorskip("stable_baselines3")
    import egit
    from ajanlar.ppo_ajani import PPOAjani

    model_yolu = egit.egit("istiridye", 0, adim=4096)   # iki güncelleme: kayıplar ikincide yazılır
    klasor = model_yolu.parent
    assert model_yolu.exists()
    ilerleme = pd.read_csv(klasor / "progress.csv")
    assert "train/value_loss" in ilerleme.columns
    assert (klasor / "kayip_egrileri.png").exists()

    df = degerlendir.calistir(["ppo"], ["istiridye"], iki_tohum, "deneme")
    assert len(df) == 2 and (df["yontem"] == "ppo").all()

    # aynı tohum → aynı örneklemeli eylemler → aynı sonuç
    ortam = degerlendir.MantarOrtami(degerlendir.yaml.safe_load(open("config.yaml", encoding="utf-8")), "istiridye")
    a = degerlendir.bolum_calistir(ortam, PPOAjani(model_yolu), 5)
    b = degerlendir.bolum_calistir(ortam, PPOAjani(model_yolu), 5)
    assert a["net_kazanc_tl"] == pytest.approx(b["net_kazanc_tl"])


@pytest.mark.yavas
def test_streamlit_arayuzu_acilir():
    """Arayüz hata vermeden açılır ve ilk sekmede bir döngü çizer."""
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(Path.cwd() / "arayuz" / "uygulama.py"), default_timeout=120).run()
    assert not at.exception, at.exception
    assert len(at.tabs) >= 4
