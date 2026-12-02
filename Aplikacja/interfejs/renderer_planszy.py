import math
import pygame
import ustawienia
from logika_rozmyta.zbiory_i_reguly import PARAMETRY_T1

PROMIEN_RADAR_BLISKO = int(PARAMETRY_T1["dystans"]["BARDZO_BLISKO"][1][3])
PROMIEN_RADAR_SREDNIO = int(PARAMETRY_T1["dystans"]["SREDNIO"][1][2])


def _rysuj_tlo_i_radar(ekran):
    ekran.fill(ustawienia.KOLORY["tlo"])
    kolor_siatki = ustawienia.KOLORY["siatka"]
    for x in range(0, ustawienia.SZEROKOSC_ARENY + 1, 50):
        pygame.draw.line(ekran, kolor_siatki, (x, 0), (x, ustawienia.WYSOKOSC_ARENY), 1)
    for y in range(0, ustawienia.WYSOKOSC_ARENY + 1, 50):
        pygame.draw.line(ekran, kolor_siatki, (0, y), (ustawienia.SZEROKOSC_ARENY, y), 1)

    srodek = (int(ustawienia.BAZA_X), int(ustawienia.BAZA_Y))
    pygame.draw.circle(ekran, ustawienia.KOLORY["radar_blisko"], srodek, PROMIEN_RADAR_BLISKO, 1)
    pygame.draw.circle(ekran, ustawienia.KOLORY["radar_srednio"], srodek, PROMIEN_RADAR_SREDNIO, 1)


def _rysuj_baze_i_wiezyczke(ekran, baza, wiezyczka):
    srodek = (int(baza.x), int(baza.y))
    kolor_obwodki = (
        ustawienia.KOLORY["baza_trafienie"]
        if baza.licznik_trafienia > 0
        else ustawienia.KOLORY["baza_obwodka"]
    )
    grubosc = 4 if baza.licznik_trafienia > 0 else 2

    pygame.draw.circle(ekran, ustawienia.KOLORY["baza"], srodek, int(baza.promien))
    pygame.draw.circle(ekran, kolor_obwodki, srodek, int(baza.promien), grubosc)
    if baza.tarcza > 0 and baza.tarcza_max > 0:
        grubosc_tarczy = 2 if baza.tarcza < baza.tarcza_max * 0.5 else 3
        pygame.draw.circle(ekran, ustawienia.KOLORY["tarcza"], srodek, int(baza.promien) + 6, grubosc_tarczy)

    rad = math.radians(wiezyczka.kat)
    cofniecie = wiezyczka.odrzut
    start_x = wiezyczka.x - math.cos(rad) * (cofniecie * 0.5)
    start_y = wiezyczka.y - math.sin(rad) * (cofniecie * 0.5)
    dlugosc = max(14.0, ustawienia.DLUGOSC_LUFY - cofniecie)
    koniec_x = wiezyczka.x + math.cos(rad) * dlugosc
    koniec_y = wiezyczka.y + math.sin(rad) * dlugosc

    pygame.draw.line(ekran, ustawienia.KOLORY["lufa"], (start_x, start_y), (koniec_x, koniec_y), 8)
    pygame.draw.circle(ekran, (30, 44, 68), srodek, 13)
    pygame.draw.circle(ekran, ustawienia.KOLORY["akcent"], srodek, 13, 2)

    if wiezyczka.blysk_klatki > 0:
        pygame.draw.circle(ekran, (255, 240, 160), (int(koniec_x), int(koniec_y)), 7)


def _rysuj_wroga(ekran, wrog):
    kolor = ustawienia.KOLORY["wrogowie"][wrog.typ]
    cx, cy = wrog.x, wrog.y
    r = wrog.promien
    kat = math.atan2(ustawienia.BAZA_Y - cy, ustawienia.BAZA_X - cx)

    if wrog.typ == "Scout":
        punkty = [
            (cx + math.cos(kat) * (r + 3), cy + math.sin(kat) * (r + 3)),
            (cx + math.cos(kat + 2.4) * r, cy + math.sin(kat + 2.4) * r),
            (cx + math.cos(kat - 2.4) * r, cy + math.sin(kat - 2.4) * r),
        ]
        pygame.draw.polygon(ekran, kolor, punkty)
        pygame.draw.polygon(ekran, (25, 25, 32), punkty, 2)
    elif wrog.typ == "Grunt":
        punkty = [
            (cx + math.cos(kat + i * (math.pi / 2.0)) * r, cy + math.sin(kat + i * (math.pi / 2.0)) * r)
            for i in range(4)
        ]
        pygame.draw.polygon(ekran, kolor, punkty)
        pygame.draw.polygon(ekran, (25, 25, 32), punkty, 2)
    else:
        punkty = [
            (cx + math.cos(kat + i * (math.pi / 3.0)) * r, cy + math.sin(kat + i * (math.pi / 3.0)) * r)
            for i in range(6)
        ]
        pygame.draw.polygon(ekran, kolor, punkty)
        pygame.draw.polygon(ekran, (25, 25, 32), punkty, 2)

    szer = int(r * 2.1)
    wys = 4
    px = int(cx - szer / 2.0)
    py = int(cy - r - 9)
    pygame.draw.rect(ekran, ustawienia.KOLORY["hp_tlo"], (px, py, szer, wys))
    ulamek = max(0.0, min(1.0, wrog.hp / wrog.hp_max))
    kolor_hp = ustawienia.KOLORY["hp_ok"] if ulamek > 0.45 else ustawienia.KOLORY["hp_niskie"]
    pygame.draw.rect(ekran, kolor_hp, (px, py, max(1, int(szer * ulamek)), wys))


def _rysuj_pocisk(ekran, pocisk):
    pygame.draw.line(
        ekran,
        ustawienia.KOLORY["smuga_pocisku"],
        (pocisk.poprzedni_x, pocisk.poprzedni_y),
        (pocisk.x, pocisk.y),
        3,
    )
    pygame.draw.circle(ekran, ustawienia.KOLORY["pocisk"], (int(pocisk.x), int(pocisk.y)), int(pocisk.promien))


def rysuj_plansze(ekran, baza, wiezyczka, lista_wrogow, lista_pociskow):
    _rysuj_tlo_i_radar(ekran)
    for pocisk in lista_pociskow:
        _rysuj_pocisk(ekran, pocisk)
    for wrog in lista_wrogow:
        _rysuj_wroga(ekran, wrog)
    _rysuj_baze_i_wiezyczke(ekran, baza, wiezyczka)
