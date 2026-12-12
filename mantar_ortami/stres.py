"""Stres çarpanları: bir değişkenin uygun aralıkta olup olmadığını 0–1 arasında bir sayıya çevirir.

Aralığın içinde çarpan 1'dir; aralığın dışına çıkıldıkça Gauss biçiminde azalır.
Büyüme, bu çarpanların çarpımıyla modellenir (öneri formu, 3.1):
    dB/dt = mu_max · f(T) · g(RH) · h(CO2) · k(substrat nemi) · ...
"""

import math


def bant(x: float, alt: float, ust: float, tolerans: float) -> float:
    """x, [alt, ust] aralığındaysa 1; dışındaysa uzaklığa göre Gauss biçiminde azalır.

    tolerans: aralığın dışında çarpanın yaklaşık 0,61'e düştüğü uzaklık (1 standart sapma).
    """
    if alt <= x <= ust:
        return 1.0
    uzaklik = (alt - x) if x < alt else (x - ust)
    return math.exp(-0.5 * (uzaklik / tolerans) ** 2)


def ust_sinir(x: float, sinir: float, tolerans: float) -> float:
    """x, sınırın altındaysa 1; üstüne çıktıkça Gauss biçiminde azalır (ör. CO2)."""
    if x <= sinir:
        return 1.0
    return math.exp(-0.5 * ((x - sinir) / tolerans) ** 2)


def parcali_kalite(co2_ppm: float, iyi_maks: float, kalite_esigi: float, sekil_bozulma: float) -> float:
    """CO2'ye bağlı kalite katsayısı (meyvelenme evresi).

    iyi_maks altında 1; kalite_esigi'nde 0,5; sekil_bozulma ve üstünde 0,1.
    Ara değerler doğrusal olarak hesaplanır.
    """
    if co2_ppm <= iyi_maks:
        return 1.0
    if co2_ppm <= kalite_esigi:
        return 1.0 - 0.5 * (co2_ppm - iyi_maks) / (kalite_esigi - iyi_maks)
    if co2_ppm <= sekil_bozulma:
        return 0.5 - 0.4 * (co2_ppm - kalite_esigi) / (sekil_bozulma - kalite_esigi)
    return 0.1


def co2_buyume(co2_ppm: float, dis_ppm: float, iyi_maks: float, erken_etki: float) -> float:
    """CO2'nin büyümeye etkisi.

    Dış hava düzeyinden iyi_maks'a kadar doğrusal olarak (1 − erken_etki)'ye iner;
    iyi_maks'ın üstünde Gauss biçiminde hızla düşer. Zhang vd. 2023: CO2 %0,04'ten %0,31'e
    çıkarken bile şapka küçülüyor.
    """
    if co2_ppm <= dis_ppm:
        return 1.0
    if co2_ppm <= iyi_maks:
        return 1.0 - erken_etki * (co2_ppm - dis_ppm) / (iyi_maks - dis_ppm)
    return (1.0 - erken_etki) * math.exp(-0.5 * ((co2_ppm - iyi_maks) / iyi_maks) ** 2)


def co2_buyume_duzlesen(co2_ppm: float, dis_ppm: float, iyi_maks: float, erken_etki: float,
                        kayip_2kat: float, kayip_3kat: float) -> float:
    """Duyarlılık analizi için literatüre uyarlanmış CO2 eğrisi (10. hafta; varsayılan model co2_buyume'dir).

    iyi_maks'a kadar co2_buyume ile aynı. Üstünde, iyi_maks düzeyindeki değere göre doğrusal azalır:
    2 × iyi_maks'ta kayip_2kat, 3 × iyi_maks ve üstünde kayip_3kat kadar kayıp (düzleşme).
    Dayanak: Won vd. 2010 (P. ferulae, 1.000 → 2.000 ppm verim −%27, günlük verim −%42–46);
    Kinugawa vd. 1994 (P. ostreatus, 3.000–9.000 ppm verim −%26–40, düzleşiyor).
    """
    if co2_ppm <= iyi_maks:
        return co2_buyume(co2_ppm, dis_ppm, iyi_maks, erken_etki)
    x = co2_ppm / iyi_maks
    kayip = kayip_2kat * (x - 1.0) if x <= 2.0 else kayip_2kat + (kayip_3kat - kayip_2kat) * min(1.0, x - 2.0)
    return (1.0 - erken_etki) * (1.0 - kayip)


def taslak_hizi(co2_ppm: float, esik_ppm: float, egim_1000ppm: float, maks_uzama: float) -> float:
    """Taslak (pin) evresinin ilerleme hızı; 1 = gecikme yok (duyarlılık analizi, 10. hafta).

    Eşiğin üstünde taslak süresi 1 + min(maks_uzama, egim · (CO2 − eşik) / 1000) katına uzar.
    Dayanak: Won vd. 2010 (ilk taslak 6 / 6 / 8 / 9 gün, 500–2.000 ppm);
    Chi vd. 2009 (6 / 6 / 11 / 12 gün, 500–1.500 ppm).
    """
    if co2_ppm <= esik_ppm:
        return 1.0
    return 1.0 / (1.0 + min(maks_uzama, egim_1000ppm * (co2_ppm - esik_ppm) / 1000.0))
