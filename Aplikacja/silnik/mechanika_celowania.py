import math
import ustawienia
from logika_rozmyta import (
    wybierz_cel_najblizszy,
    wybierz_cel_tsk_typ1,
    wybierz_cel_tsk_typ2,
)
from .encje import Pocisk


def roznica_kata(kat_docelowy, kat_obecny):
    return (kat_docelowy - kat_obecny + 180.0) % 360.0 - 180.0


def wybierz_funkcje_bota(tryb_bota):
    mapa = {
        "closest": wybierz_cel_najblizszy,
        "tsk1": wybierz_cel_tsk_typ1,
        "tsk2": wybierz_cel_tsk_typ2,
    }
    if tryb_bota not in mapa:
        raise ValueError(f"Nieznany tryb bota: {tryb_bota}")
    return mapa[tryb_bota]


def aktualizuj_cel_bota(wiezyczka, lista_wrogow, tryb_bota):
    if not lista_wrogow:
        wiezyczka.aktualny_cel = None
        return None

    fn_bota = wybierz_funkcje_bota(tryb_bota)
    lider = fn_bota(lista_wrogow)

    if tryb_bota == "closest":
        if wiezyczka.aktualny_cel is not None and wiezyczka.aktualny_cel in lista_wrogow and lider is not wiezyczka.aktualny_cel:
            wiezyczka.przelaczenia_celu += 1
        wiezyczka.aktualny_cel = lider
        return lider

    # Drobny bonus kątowy ogranicza pełne obroty lufy między celami o zbliżonym priorytecie
    oceny = {}
    for wrog in lista_wrogow:
        kat_do_wroga = math.degrees(math.atan2(wrog.y - wiezyczka.y, wrog.x - wiezyczka.x))
        odchylenie = abs(roznica_kata(kat_do_wroga, wiezyczka.kat))
        bonus = ustawienia.BONUS_KATOWY * (1.0 - odchylenie / 180.0)
        oceny[id(wrog)] = wrog.priorytet + bonus

    lider = max(lista_wrogow, key=lambda w: oceny[id(w)])
    obecny = wiezyczka.aktualny_cel
    if obecny is None or obecny not in lista_wrogow:
        wiezyczka.aktualny_cel = lider
    elif lider is not obecny and oceny[id(lider)] > oceny[id(obecny)] + ustawienia.PROG_PRZELACZENIA:
        wiezyczka.przelaczenia_celu += 1
        wiezyczka.aktualny_cel = lider

    return wiezyczka.aktualny_cel


def obroc_lufe_do_kata(wiezyczka, kat_docelowy, skala_czasu=1.0):
    diff = roznica_kata(kat_docelowy, wiezyczka.kat)
    krok = ustawienia.PREDKOSC_OBROTU_LUFY * skala_czasu
    if abs(diff) <= krok:
        wiezyczka.kat = kat_docelowy
        return 0.0
    wiezyczka.kat += krok if diff > 0.0 else -krok
    return abs(roznica_kata(kat_docelowy, wiezyczka.kat))


def oddaj_strzal(wiezyczka, lista_pociskow):
    rad = math.radians(wiezyczka.kat)
    wylot_x = wiezyczka.x + math.cos(rad) * ustawienia.DLUGOSC_LUFY
    wylot_y = wiezyczka.y + math.sin(rad) * ustawienia.DLUGOSC_LUFY
    lista_pociskow.append(Pocisk(wylot_x, wylot_y, wiezyczka.kat))
    wiezyczka.cooldown = ustawienia.COOLDOWN_STRZALU
    wiezyczka.odrzut = 6.0
    wiezyczka.blysk_klatki = 3
