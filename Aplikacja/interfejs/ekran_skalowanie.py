import pygame
import ustawienia


def oblicz_prostokat_docelowy(ekran):
    szer_okna, wys_okna = ekran.get_size()
    skala = min(
        szer_okna / ustawienia.SZEROKOSC_OKNA,
        wys_okna / ustawienia.WYSOKOSC_OKNA,
    )
    szer_doc = max(1, int(round(ustawienia.SZEROKOSC_OKNA * skala)))
    wys_doc = max(1, int(round(ustawienia.WYSOKOSC_OKNA * skala)))
    offset_x = (szer_okna - szer_doc) // 2
    offset_y = (wys_okna - wys_doc) // 2
    return skala, offset_x, offset_y, szer_doc, wys_doc


def przelicz_pozycje_myszy(ekran, pozycja_fizyczna):
    skala, offset_x, offset_y, _, _ = oblicz_prostokat_docelowy(ekran)
    if skala <= 0.0:
        return (0.0, 0.0)
    lx = (pozycja_fizyczna[0] - offset_x) / skala
    ly = (pozycja_fizyczna[1] - offset_y) / skala
    lx = max(0.0, min(float(ustawienia.SZEROKOSC_OKNA - 1), lx))
    ly = max(0.0, min(float(ustawienia.WYSOKOSC_OKNA - 1), ly))
    return (lx, ly)


def przelacz_okno(pelny_ekran):
    if pelny_ekran:
        return pygame.display.set_mode((0, 0), pygame.FULLSCREEN | pygame.DOUBLEBUF)
    return pygame.display.set_mode(
        (ustawienia.SZEROKOSC_OKNA, ustawienia.WYSOKOSC_OKNA),
        pygame.RESIZABLE | pygame.DOUBLEBUF,
    )


def wyrenderuj_na_ekran(ekran, powierzchnia_logiczna):
    szer_okna, wys_okna = ekran.get_size()
    if szer_okna == ustawienia.SZEROKOSC_OKNA and wys_okna == ustawienia.WYSOKOSC_OKNA:
        ekran.blit(powierzchnia_logiczna, (0, 0))
        return

    _, offset_x, offset_y, szer_doc, wys_doc = oblicz_prostokat_docelowy(ekran)
    ekran.fill((8, 10, 16))
    przeskalowana = pygame.transform.smoothscale(powierzchnia_logiczna, (szer_doc, wys_doc))
    ekran.blit(przeskalowana, (offset_x, offset_y))
