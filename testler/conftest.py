"""Ortak test hazırlıkları (9. hafta · sistem entegrasyon testleri).

Çalıştırma (proje kök klasöründen):
    python -m pytest                 # bütün testler
    python -m pytest -m "not yavas"  # PPO eğitimi ve arayüz testleri hariç (birkaç saniye)
    python -m pytest -v testler/test_akis.py

Testler proje kökünde çalışır (config.yaml ve seeds.txt oradan okunur) ve bütün kayıtları geçici bir
klasöre yazar; runs/ klasörüne dokunmaz.
"""

import sys
from pathlib import Path

import pytest
import yaml

KOK = Path(__file__).resolve().parents[1]
if str(KOK) not in sys.path:
    sys.path.insert(0, str(KOK))


@pytest.fixture(autouse=True)
def proje_kokunde(monkeypatch, tmp_path):
    monkeypatch.chdir(KOK)
    monkeypatch.setenv("MANTAR_RUNS_DIR", str(tmp_path / "runs"))
    monkeypatch.setenv("MANTAR_DEVICE", "cpu")
    yield


@pytest.fixture(scope="session")
def ayarlar():
    with open(KOK / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def bolumu_calistir(ortam, politika, tohum=0):
    """Bölümü sonuna kadar çalıştırır; (adım sayısı, toplam ödül TL, son bilgi) döndürür."""
    politika.sifirla(tohum)
    gozlem, _ = ortam.reset(seed=tohum)
    adim, odul_tl, bitti = 0, 0.0, False
    while not bitti:
        gozlem, _, terminated, truncated, bilgi = ortam.step(politika.eylem_sec(gozlem))
        odul_tl += bilgi["odul_tl"]
        adim += 1
        bitti = terminated or truncated
    return adim, odul_tl, bilgi
