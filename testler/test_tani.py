"""10. hafta: tek döngü tanı grafiği."""

from analiz.tani_grafigi import calistir


def test_tani_grafigi_kural_ile(tmp_path, monkeypatch):
    monkeypatch.setenv("MANTAR_RUNS_DIR", str(tmp_path))
    kayit = calistir("istiridye", 0, ["sabit_recete", "kural_tabanli"])
    assert set(kayit) == {"sabit_recete", "kural_tabanli"}
    df = kayit["sabit_recete"]
    assert df["hasat"].sum() > 0 and df["gun"].is_monotonic_increasing
    klasor = tmp_path / "tani" / "istiridye_0"
    assert (klasor / "tani.png").exists() and (klasor / "tani.md").exists() and (klasor / "tani.csv").exists()
