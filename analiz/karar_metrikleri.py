"""Ayrık kararların doğruluğu: hasat ve şok (9. hafta).

Bir bölüm boyunca ajanın kararlarını, simülasyonun gerçek iç durumuyla karşılaştırır. Politika bu
iç durumu görmez (yalnızca gözlem vektörünü görür); izleyici yalnızca ölçüm için okur.

HASAT KARARI — dalga bazlı (olay bazlı) sınıflandırma
    Her hasat dalgasının doğru hasat penceresi, türün literatürdeki optimum hasat yaşı etrafındadır:
        pencere = [hasat_opt_yas_gun − w, hasat_opt_yas_gun + w]     (w: config → analiz.hasat_pencere_gun)
    Büyüme evresine giren her dalga dört sonuçtan birine düşer:
        zamaninda   pencere içinde hasat edildi                         → doğru pozitif (TP)
        erken       pencereden önce hasat edildi                        → yanlış pozitif (FP)
        gec         pencereden sonra (ama çürümeden) hasat edildi       → yanlış pozitif (FP)
        kacirildi   hiç hasat edilmedi (çürüdü ya da bölüm bitti)       → yanlış negatif (FN)
    Ölçütler:
        doğruluk (accuracy)    = TP / dalga sayısı
        kesinlik (precision)   = TP / yapılan hasat sayısı              (TP + FP)
        duyarlılık (recall)    = TP / dalga sayısı                      (olay bazlı tanımda doğruluğa eşittir)
        F1                     = 2 · kesinlik · duyarlılık / (kesinlik + duyarlılık)
        zamanlama hatası (MAE) = |hasat yaşı − optimum yaş| ortalaması (gün), yalnız hasat edilen dalgalar
    Bölümler arası özet için TP, FP ve FN toplanır (mikro ortalama).

ŞOK KARARI
    hazır olma anı: ilk dalgada kolonizasyon eşiği (shiitake: kahverengileşme eşiği), sonraki dalgalarda
                    dinlenme süresinin dolması. Gerçek kolonizasyon kullanılır; ajan gürültülü gözlem görür.
    erken_sok       hazır olmadan verilen şok sayısı (ortam cezalandırır, etkisizdir)
    sok_gecikme_saat hazır olma anından etkili şoka kadar geçen ortalama süre
    kacan_sok       bölüm sonunda hazır olduğu hâlde verilmemiş şok

ALT KATMAN İZLEME HATASI
    Her karar adımının sonunda oda iklimi ile ajanın ayar noktası arasındaki fark:
    sicaklik_rmse_c, nem_rmse (yüzde puan). PI denetleyicilerin ayar noktasını ne kadar izlediğini gösterir.
"""

import math

import numpy as np

from mantar_ortami.biyoloji import BUYUME, DINLENME, INKUBASYON, KAHVERENGILESME

VARSAYILAN_PENCERE_GUN = 1.0


def hasat_penceresi(ortam) -> tuple:
    opt = ortam.tur_ayarlari["biyoloji"]["hasat_opt_yas_gun"]
    w = (ortam.ayarlar.get("analiz") or {}).get("hasat_pencere_gun", VARSAYILAN_PENCERE_GUN)
    return opt - w, opt + w


def sok_hazir_mi(ortam) -> bool:
    """Şok şu anda etkili olur muydu? (biyoloji.sok ile aynı koşul, durumu değiştirmeden)"""
    b, kolonizasyon = ortam.biyoloji, ortam.substrat.kolonizasyon
    if b.kahve is None:
        ilk = b.evre == INKUBASYON and kolonizasyon >= b.ink["kolonizasyon_esigi"]
    else:
        ilk = b.evre == KAHVERENGILESME and b.kahverengilesme >= b.kahve["esik"]
    sonraki = b.evre == DINLENME and b.evre_saat >= b.biyo["dinlenme_gun"] * 24.0
    return ilk or sonraki


class KararIzleyici:
    """Bölüm boyunca kararları izler. Kullanım (degerlendir.bolum_calistir):
        iz = KararIzleyici(ortam)            # ortam.reset'ten sonra
        her adımda: iz.once(eylem); ortam.step(eylem); iz.sonra(bilgi)
        sonunda:    iz.ozet()
    """

    def __init__(self, ortam):
        self.ortam = ortam
        self.alt, self.ust = hasat_penceresi(ortam)
        self.opt = ortam.tur_ayarlari["biyoloji"]["hasat_opt_yas_gun"]
        self.dalga_sonuclari = []          # her dalga için (sonuç, hasat yaşı ya da None)
        self._buyumedeki_dalga = None      # büyüme evresinde olan dalganın numarası
        self._hazir_saat = None
        self._curuyen_once = 0.0
        self.erken_sok = 0
        self.sok_gecikmeleri = []
        self.t_hatalari, self.bn_hatalari = [], []
        self._hasat_bu_adim = None

    def once(self, eylem) -> None:
        """Adımdan önce: kararlar adımın başında uygulandığı için durum burada okunur."""
        o, b = self.ortam, self.ortam.biyoloji
        if self._hazir_saat is None and sok_hazir_mi(o):
            self._hazir_saat = o.saat
        karar = np.asarray(eylem["karar"]).astype(int)
        self._sok_etkili = bool(karar[0] == 1 and sok_hazir_mi(o))
        self._sok_saat = o.saat
        self._hasat_bu_adim = None
        if karar[1] == 1 and b.evre == BUYUME and b.biyokutle > 0.0:
            self._hasat_bu_adim = (b.dalga, b.yas_gun)
        if b.evre == BUYUME:
            self._buyumedeki_dalga = b.dalga
        self._curuyen_once = b.curuyen_kg

    def sonra(self, bilgi: dict) -> None:
        o, b = self.ortam, self.ortam.biyoloji
        if bilgi.get("erken_sok"):
            self.erken_sok += 1
        if self._sok_etkili:
            if self._hazir_saat is not None:
                self.sok_gecikmeleri.append(self._sok_saat - self._hazir_saat)
            self._hazir_saat = None
        if self._hasat_bu_adim is not None:
            _, yas = self._hasat_bu_adim
            self.dalga_sonuclari.append((self._sinifla(yas), yas))
            self._buyumedeki_dalga = None
        elif b.curuyen_kg > self._curuyen_once:              # hasat edilmeden çürüdü
            self.dalga_sonuclari.append(("kacirildi", None))
            self._buyumedeki_dalga = None
        elif b.evre == BUYUME:
            self._buyumedeki_dalga = b.dalga
        ay = bilgi["ayar_noktalari"]
        d = o.iklim.durum
        self.t_hatalari.append(d.sicaklik_c - ay["sicaklik_c"])
        self.bn_hatalari.append(d.bagil_nem - ay["bagil_nem"])

    def _sinifla(self, yas: float) -> str:
        eps = 1e-6
        if yas < self.alt - eps:
            return "erken"
        if yas > self.ust + eps:
            return "gec"
        return "zamaninda"

    def ozet(self) -> dict:
        sonuclar = list(self.dalga_sonuclari)
        if self._buyumedeki_dalga is not None and self.ortam.biyoloji.evre == BUYUME:
            sonuclar.append(("kacirildi", None))            # bölüm, dalga büyürken bitti
        sayim = {k: sum(1 for s, _ in sonuclar if s == k) for k in ("zamaninda", "erken", "gec", "kacirildi")}
        tp = sayim["zamaninda"]
        fp = sayim["erken"] + sayim["gec"]
        fn = len(sonuclar) - tp
        yaslar = [y for _, y in sonuclar if y is not None]
        kacan_sok = int(sok_hazir_mi(self.ortam))
        return {
            "dalga_sayisi": len(sonuclar),
            "hasat_tp": tp, "hasat_fp": fp, "hasat_fn": fn,
            "hasat_zamaninda": tp, "hasat_erken": sayim["erken"], "hasat_gec": sayim["gec"],
            "hasat_kacirildi": sayim["kacirildi"],
            **siniflandirma_olcutleri(tp, fp, fn, len(sonuclar)),
            "zamanlama_mae_gun": float(np.mean([abs(y - self.opt) for y in yaslar])) if yaslar else float("nan"),
            "erken_sok": self.erken_sok,
            "sok_gecikme_saat": float(np.mean(self.sok_gecikmeleri)) if self.sok_gecikmeleri else float("nan"),
            "kacan_sok": kacan_sok,
            "sicaklik_rmse_c": float(np.sqrt(np.mean(np.square(self.t_hatalari)))),
            "nem_rmse": float(np.sqrt(np.mean(np.square(self.bn_hatalari)))),
            "hasat_yaslari": ";".join(f"{y:.3f}" for y in yaslar),     # grafik için (gün)
        }


def siniflandirma_olcutleri(tp: int, fp: int, fn: int, dalga: int) -> dict:
    """Doğruluk, kesinlik, duyarlılık ve F1. Paydası sıfır olan ölçüt NaN olur."""
    def bol(a, b):
        return a / b if b > 0 else float("nan")
    kesinlik = bol(tp, tp + fp)
    duyarlilik = bol(tp, tp + fn)
    if math.isnan(kesinlik) or math.isnan(duyarlilik) or kesinlik + duyarlilik == 0:
        f1 = 0.0 if (tp == 0 and (fp + fn) > 0) else float("nan")
    else:
        f1 = 2 * kesinlik * duyarlilik / (kesinlik + duyarlilik)
    return {"hasat_dogruluk": bol(tp, dalga), "hasat_kesinlik": kesinlik,
            "hasat_duyarlilik": duyarlilik, "hasat_f1": f1}


def mikro_ozet(df) -> dict:
    """Birden çok bölümün TP/FP/FN toplamından ölçüt hesaplar (mikro ortalama)."""
    tp, fp, fn = int(df["hasat_tp"].sum()), int(df["hasat_fp"].sum()), int(df["hasat_fn"].sum())
    return siniflandirma_olcutleri(tp, fp, fn, int(df["dalga_sayisi"].sum()))
