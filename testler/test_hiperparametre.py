"""13. hafta: yalnız iklim PPO için hiperparametre araması."""

import optuna
import pytest

import egit
from analiz import hiperparametre_arama as hpo


def test_arama_uzayi_tutarli():
    for n in hpo.UZAY["n_steps"]:
        for b in hpo.UZAY["batch_size"]:
            assert n % b == 0                           # mini yığınlar güncellemeyi tam böler
    assert set(hpo.UZAY) <= set(egit.HIPER_ANAHTARLAR)  # egit.py her anahtarı tanır


def test_bugunku_ayar_uzayin_icinde():
    b = hpo.bugunku_ayarlar()                           # deneme 0 olarak kuyruğa giren ayarlar
    alt, ust = hpo.UZAY["ogrenme_orani"]
    assert alt <= b["ogrenme_orani"] <= ust
    for ad, secenek in hpo.UZAY.items():
        if ad != "ogrenme_orani":
            assert b[ad] in secenek, ad


def test_oner_butun_anahtarlari_verir():
    sabit = {"ogrenme_orani": 1e-4, "n_steps": 1024, "batch_size": 128, "n_epochs": 5, "gamma": 0.995,
             "gae_lambda": 0.9, "clip_eps": 0.1, "ent_coef": 1e-3, "ag_genisligi": 128}
    assert hpo.oner(optuna.trial.FixedTrial(sabit)) == sabit


def test_bilinmeyen_hiperparametre_reddedilir(tmp_path):
    yol = tmp_path / "h.yaml"
    yol.write_text("hiperparametreler:\n  ogrenme_orani: 0.001\n  yanlis_ad: 3\n", encoding="utf-8")
    with pytest.raises(ValueError):
        egit.hiper_oku(yol)


@pytest.mark.yavas
def test_kisa_arama_ve_yeniden_baslatma(tmp_path, monkeypatch):
    monkeypatch.setenv("MANTAR_RUNS_DIR", str(tmp_path))
    tohum = tmp_path / "t.txt"
    tohum.write_text("100\n", encoding="utf-8")
    hpo.ara("istiridye", 1, adim=512, tohum_dosyasi=str(tohum))
    hpo.ara("istiridye", 1, adim=512, tohum_dosyasi=str(tohum))     # kaldığı yerden sürer
    df = hpo.denemeler_tablosu(hpo.calisma_ac("istiridye"))
    assert list(df["deneme"]) == [0, 1]
    assert df.loc[0, "n_steps"] == 2048                              # deneme 0 = bugünkü ayarlar
    h = egit.hiper_oku(tmp_path / "hpo" / "istiridye" / "en_iyi.yaml")
    assert set(h) == set(hpo.UZAY)
