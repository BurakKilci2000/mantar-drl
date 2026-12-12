# Üçüncü taraf yazılım ve veri lisansları

mantar-drl'in kendi kodu MIT lisansıyla yayımlanır (`LICENSE`). Kullanılan kitaplıklar depoya kopyalanmaz;
`pip` ile kendi kaynaklarından kurulur ve kendi lisanslarıyla dağıtılır. Aşağıdaki lisansların hepsi
serbest (permissive) lisanslardır ve MIT ile uyumludur; hiçbiri türetilen kodun aynı lisansla açılmasını
zorunlu kılmaz.

## Python kitaplıkları

| Kitaplık | Sürüm | Lisans | Kullanım |
|---|---|---|---|
| NumPy | 1.26.4 | BSD-3-Clause | Sayısal hesap |
| pandas | 2.2.2 | BSD-3-Clause | Sonuç tabloları |
| SciPy | 1.13.1 | BSD-3-Clause | Wilcoxon testi |
| Matplotlib | 3.9.0 | Matplotlib lisansı (PSF tabanlı) | Grafikler |
| Gymnasium | 0.29.1 | MIT | Simülasyon ortamı arayüzü |
| Stable-Baselines3 | 2.3.2 | MIT | PPO |
| sb3-contrib | 2.3.0 | MIT | MaskablePPO |
| PyTorch | 2.3.1 | BSD-3-Clause | Sinir ağı |
| Streamlit | 1.36.0 | Apache-2.0 | Arayüz |
| PyYAML | 6.0.1 | MIT | config.yaml okuma |
| openpyxl | 3.1.5 | MIT | Duman verisindeki Excel dosyalarını okuma |
| pytest | 8.2.2 | MIT | Testler |

Docker görüntüsü `python:3.10-slim` resmî görüntüsüne dayanır (Python: PSF lisansı; Debian paketleri: kendi lisansları).

## Veri

**Duman ve diğ. (2024), istiridye serası verisi.** Duman S., Elewi A., Hajhamed A., Khankan R., Souag A.,
Ahmed A., *Annotated oyster mushroom images*, Sürüm 1, Mendeley Data, https://doi.org/10.17632/hf55tkx489.1.
Lisans: CC BY 4.0. Veri depoya eklenmez; `veri/duman2024.py` ve `betikler/` altındaki betikler veriyi
kullanıcının indirdiği klasörden okur. Lisansın gerektirdiği atıf raporda ve bu dosyada yapılmıştır.
Veriden türetilen evre takvimi ve iklim değerleri (rapor Tablo 2.6) kaynağıyla birlikte verilmiştir.

**Kocaeli Büyükşehir Belediyesi Merkez Sebze Meyve Hali fiyatları.** Kamuya açık listelerden yalnız üç fiyat
değeri (75, 120, 170 TL/kg) alınmış ve `config.yaml`'a kaynağıyla yazılmıştır. Liste depoya kopyalanmaz.

**Literatür.** Model parametrelerinin kaynakları `config.yaml` ve `belgeler/parametre_kaynaklari.md`
dosyalarında makale ve sayfa numarasıyla verilmiştir. Makalelerin PDF dosyaları telif hakkı nedeniyle depoya
eklenmez.

## Depoya eklenmeyen dosyalar

`runs/` (eğitim kayıtları ve model ağırlıkları), `.env`, `.venv/` ve ham veri dosyaları `.gitignore` ile
dışarıda bırakılır.
