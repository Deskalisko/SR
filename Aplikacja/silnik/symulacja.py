import math
import random

import ustawienia
from .encje import Baza, Wiezyczka
from .generator_fal import GeneratorFal
from .mechanika_celowania import (
    aktualizuj_cel_bota,
    obroc_lufe_do_kata,
    oddaj_strzal,
    roznica_kata,
    wybierz_funkcje_bota,
)


def _przesun_wrogow(lista_wrogow, baza, wiezyczka, radar_rng):
    do_usuniecia = []
    for wrog in lista_wrogow:
        dx = baza.x - wrog.x
        dy = baza.y - wrog.y
        d = math.hypot(dx, dy)
        if d <= baza.promien:
            baza.przyjmij_obrazenia(wrog.obrazenia)
            do_usuniecia.append(wrog)
            continue

        krok = wrog.predkosc * ustawienia.SKALA_RUCHU
        wrog.x += (dx / d) * krok
        wrog.y += (dy / d) * krok
        wrog.dystans_rzeczywisty = math.hypot(baza.x - wrog.x, baza.y - wrog.y)
        szum = radar_rng.uniform(ustawienia.SZUM_RADARU_MIN, ustawienia.SZUM_RADARU_MAX)
        wrog.dystans = max(0.0, min(650.0, wrog.dystans_rzeczywisty + szum))

    for wrog in do_usuniecia:
        if wrog is wiezyczka.aktualny_cel:
            wiezyczka.aktualny_cel = None
        lista_wrogow.remove(wrog)


def _odleglosc_odcinka_od_punktu(x1, y1, x2, y2, px, py):
    dx = x2 - x1
    dy = y2 - y1
    dl_kw = dx * dx + dy * dy
    if dl_kw <= 1e-9:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / dl_kw))
    rzut_x = x1 + t * dx
    rzut_y = y1 + t * dy
    return math.hypot(px - rzut_x, py - rzut_y)


def _przesun_pociski(lista_pociskow, lista_wrogow, wiezyczka, baza):
    pozostale = []
    zabici = 0
    zdobyte_punkty = 0

    for pocisk in lista_pociskow:
        pocisk.poprzedni_x = pocisk.x
        pocisk.poprzedni_y = pocisk.y
        pocisk.x += pocisk.vx
        pocisk.y += pocisk.vy

        if not (0.0 <= pocisk.x <= ustawienia.SZEROKOSC_ARENY and 0.0 <= pocisk.y <= ustawienia.WYSOKOSC_ARENY):
            continue

        trafil = False
        for wrog in lista_wrogow:
            d_kolizji = _odleglosc_odcinka_od_punktu(
                pocisk.poprzedni_x, pocisk.poprzedni_y, pocisk.x, pocisk.y, wrog.x, wrog.y
            )
            if d_kolizji <= wrog.promien + pocisk.promien:
                wrog.hp -= pocisk.obrazenia
                trafil = True
                if wrog.hp <= 0:
                    lista_wrogow.remove(wrog)
                    if wrog is wiezyczka.aktualny_cel:
                        wiezyczka.aktualny_cel = None
                    baza.ulecz_za_zabojstwo(wrog.typ)
                    zabici += 1
                    zdobyte_punkty += wrog.punkty
                break

        if not trafil:
            pozostale.append(pocisk)

    return pozostale, zabici, zdobyte_punkty


def uruchom_symulacje(
    tryb_bota="tsk2",
    seed=1,
    tryb_graficzny=True,
    max_klatek=None,
    zrzut_sciezka=None,
    start_debug=False,
    pelny_ekran=False,
    bez_limitu_fal=False,
):
    """Uruchamia pełną symulację gry w trybie wizualnym lub bezokienkowym (headless)."""
    if tryb_bota not in ("closest", "tsk1", "tsk2", "manual"):
        raise ValueError(f"Nieobsługiwany tryb: {tryb_bota}")

    stan = {
        "tryb_bota": tryb_bota if tryb_bota != "manual" else "tsk2",
        "tryb_manualny": tryb_bota == "manual",
        "seed": seed,
        "pauza": False,
        "debug": bool(start_debug),
        "mnoznik_tempa": 1,
        "dziala": True,
        "koniec_gry": False,
        "wygrana": False,
        "pozycja_myszy": (ustawienia.BAZA_X + 100.0, ustawienia.BAZA_Y),
        "strzal_manualny": False,
        "pelny_ekran": bool(pelny_ekran),
        "zmien_ekran": False,
        "bez_limitu_fal": bool(bez_limitu_fal),
        "zmien_limit_fal": False,
        "przyciski_hud": {},
    }

    ekran = powierzchnia_logiczna = zegar = czcionki = None
    if tryb_graficzny:
        import pygame
        from interfejs import (
            inicjalizuj_czcionki,
            obsluz_zdarzenia,
            przelacz_okno,
            rysuj_hud,
            rysuj_nakladke_debug,
            rysuj_obwodki_priorytetu,
            rysuj_plansze,
            wyrenderuj_na_ekran,
        )

        pygame.init()
        ekran = przelacz_okno(stan["pelny_ekran"])
        powierzchnia_logiczna = pygame.Surface((ustawienia.SZEROKOSC_OKNA, ustawienia.WYSOKOSC_OKNA))
        pygame.display.set_caption("Inteligentny System Ostrzału — Tower Defense AI (SR)")
        zegar = pygame.time.Clock()
        czcionki = inicjalizuj_czcionki()

    def _reset_stanu():
        limit = None if stan["bez_limitu_fal"] else ustawienia.LICZBA_FAL
        return (
            Baza(),
            Wiezyczka(),
            GeneratorFal(seed=stan["seed"], liczba_fal=limit),
            random.Random(stan["seed"] + 1000),
            [],
            [],
            0,
            0,
            0,
            0,
        )

    (
        baza,
        wiezyczka,
        generator,
        radar_rng,
        lista_wrogow,
        lista_pociskow,
        klatka,
        zabici,
        wynik_pkt,
        ostatnia_wyczyszczona_fala,
    ) = _reset_stanu()

    try:
        while stan["dziala"]:
            if tryb_graficzny:
                reset_zadany = obsluz_zdarzenia(stan, ekran)
                if stan["zmien_ekran"]:
                    ekran = przelacz_okno(stan["pelny_ekran"])
                    stan["zmien_ekran"] = False
                if stan["zmien_limit_fal"]:
                    generator.ustaw_tryb_bez_limitu(stan["bez_limitu_fal"])
                    if stan["bez_limitu_fal"] and stan["koniec_gry"] and baza.hp > 0:
                        stan["koniec_gry"] = False
                        stan["wygrana"] = False
                    stan["zmien_limit_fal"] = False
                if reset_zadany:
                    (
                        baza,
                        wiezyczka,
                        generator,
                        radar_rng,
                        lista_wrogow,
                        lista_pociskow,
                        klatka,
                        zabici,
                        wynik_pkt,
                        ostatnia_wyczyszczona_fala,
                    ) = _reset_stanu()
                    stan["koniec_gry"] = False
                    stan["wygrana"] = False

            kroki = 0 if stan["pauza"] or stan["koniec_gry"] else stan["mnoznik_tempa"]
            for _ in range(kroki):
                klatka += 1
                generator.aktualizuj(klatka, lista_wrogow)
                _przesun_wrogow(lista_wrogow, baza, wiezyczka, radar_rng)
                lista_pociskow, nowi_zabici, nowe_pkt = _przesun_pociski(lista_pociskow, lista_wrogow, wiezyczka, baza)
                zabici += nowi_zabici
                wynik_pkt += nowe_pkt

                if baza.licznik_trafienia > 0:
                    baza.licznik_trafienia -= 1
                if wiezyczka.cooldown > 0:
                    wiezyczka.cooldown -= 1
                if wiezyczka.odrzut > 0.0:
                    wiezyczka.odrzut = max(0.0, wiezyczka.odrzut - 1.2)
                if wiezyczka.blysk_klatki > 0:
                    wiezyczka.blysk_klatki -= 1

                if baza.hp <= 0:
                    stan["koniec_gry"] = True
                    stan["wygrana"] = False
                    break

                if generator.czy_fala_wyczyszczona(lista_wrogow) and generator.biezaca_fala > ostatnia_wyczyszczona_fala:
                    ostatnia_wyczyszczona_fala = generator.biezaca_fala
                    baza.odnow_po_fali()
                    generator.rozpocznij_przerwe(klatka)

                if generator.czy_koniec_fal(lista_wrogow):
                    stan["koniec_gry"] = True
                    stan["wygrana"] = True
                    break

                if stan["tryb_manualny"]:
                    # W trybie manualnym system rozmyty co klatkę liczy priorytet dla podpowiedzi kolorem
                    wybierz_funkcje_bota(stan["tryb_bota"])(lista_wrogow)
                    mx, my = stan["pozycja_myszy"]
                    kat_myszy = math.degrees(math.atan2(my - wiezyczka.y, mx - wiezyczka.x))
                    roznica = obroc_lufe_do_kata(wiezyczka, kat_myszy)
                    if stan["strzal_manualny"] and wiezyczka.cooldown <= 0 and roznica < ustawienia.TOLERANCJA_STRZALU_ST * 2.0:
                        oddaj_strzal(wiezyczka, lista_pociskow)
                else:
                    if lista_wrogow and (
                        klatka % ustawienia.INTERWAL_OCENY == 0
                        or wiezyczka.aktualny_cel is None
                        or wiezyczka.aktualny_cel not in lista_wrogow
                    ):
                        aktualizuj_cel_bota(wiezyczka, lista_wrogow, stan["tryb_bota"])

                    if wiezyczka.aktualny_cel is not None and wiezyczka.aktualny_cel in lista_wrogow:
                        cel = wiezyczka.aktualny_cel
                        kat_celu = math.degrees(math.atan2(cel.y - wiezyczka.y, cel.x - wiezyczka.x))
                        obroc_lufe_do_kata(wiezyczka, kat_celu)
                        if abs(roznica_kata(kat_celu, wiezyczka.kat)) < ustawienia.TOLERANCJA_STRZALU_ST and wiezyczka.cooldown <= 0:
                            oddaj_strzal(wiezyczka, lista_pociskow)

                if max_klatek is not None and klatka >= max_klatek:
                    stan["dziala"] = False
                    break

            stan["strzal_manualny"] = False

            if tryb_graficzny:
                if lista_wrogow:
                    wybierz_funkcje_bota(stan["tryb_bota"])(lista_wrogow)
                rysuj_plansze(powierzchnia_logiczna, baza, wiezyczka, lista_wrogow, lista_pociskow)
                rysuj_obwodki_priorytetu(powierzchnia_logiczna, lista_wrogow)
                if stan["debug"]:
                    rysuj_nakladke_debug(powierzchnia_logiczna, wiezyczka, lista_wrogow, czcionki["maly"])
                rysuj_hud(
                    powierzchnia_logiczna,
                    baza,
                    wiezyczka,
                    generator,
                    lista_wrogow,
                    zabici,
                    wynik_pkt,
                    klatka,
                    stan,
                    czcionki,
                )
                wyrenderuj_na_ekran(ekran, powierzchnia_logiczna)
                pygame.display.flip()
                zegar.tick(ustawienia.FPS)

            if not tryb_graficzny and stan["koniec_gry"]:
                break
            if max_klatek is not None and klatka >= max_klatek:
                break

        if tryb_graficzny and zrzut_sciezka is not None:
            pygame.image.save(powierzchnia_logiczna, str(zrzut_sciezka))
    finally:
        if tryb_graficzny:
            pygame.quit()

    return {
        "tryb_bota": stan["tryb_bota"],
        "seed": seed,
        "wygrana": stan["wygrana"],
        "czas_s": round(klatka / ustawienia.FPS, 2),
        "klatki": klatka,
        "osiagnieta_fala": generator.biezaca_fala,
        "pozostale_hp": baza.hp,
        "pozostala_tarcza": baza.tarcza,
        "pokonani_wrogowie": zabici,
        "przelaczenia_celu": wiezyczka.przelaczenia_celu,
        "punkty": wynik_pkt,
    }
