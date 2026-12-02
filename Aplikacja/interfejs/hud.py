import math
import pygame
import ustawienia


def inicjalizuj_czcionki():
    return {
        "tytul": pygame.font.SysFont("segoeui", 19, bold=True),
        "naglowek": pygame.font.SysFont("segoeui", 13, bold=True),
        "tekst": pygame.font.SysFont("segoeui", 14),
        "liczba": pygame.font.SysFont("segoeui", 17, bold=True),
        "maly": pygame.font.SysFont("segoeui", 12),
        "klawisz": pygame.font.SysFont("consolas", 11, bold=True),
        "koniec": pygame.font.SysFont("segoeui", 34, bold=True),
    }


def _etykieta_trybu(stan):
    if stan["tryb_manualny"]:
        return f"Manualny ({stan['tryb_bota'].upper()})"
    nazwy = {
        "tsk2": "TSK Typ 2 (Nie-Tan)",
        "tsk1": "TSK Typ 1 (T1FS)",
        "closest": "Klasyczny (najbliższy)",
    }
    return nazwy[stan["tryb_bota"]]


def _rysuj_karte(ekran, rect):
    pygame.draw.rect(ekran, ustawienia.KOLORY["hud_karta"], rect, border_radius=4)
    pygame.draw.rect(ekran, ustawienia.KOLORY["hud_ramka"], rect, 1, border_radius=4)


def _rysuj_wiersz_klucz_wartosc(ekran, x, y, szer, etykieta, wartosc, czcionki, kolor_wart=None):
    lbl = czcionki["maly"].render(etykieta, True, ustawienia.KOLORY["tekst_stonowany"])
    val = czcionki["tekst"].render(
        str(wartosc),
        True,
        kolor_wart if kolor_wart is not None else ustawienia.KOLORY["tekst"],
    )
    ekran.blit(lbl, (x, y + 2))
    ekran.blit(val, (x + szer - val.get_width(), y))


def _rysuj_przycisk(ekran, rect, tekst, aktywny, czcionka):
    tlo = (42, 68, 94) if aktywny else ustawienia.KOLORY["hud_karta"]
    ramka = ustawienia.KOLORY["akcent"] if aktywny else ustawienia.KOLORY["hud_ramka"]
    pygame.draw.rect(ekran, tlo, rect, border_radius=4)
    pygame.draw.rect(ekran, ramka, rect, 1, border_radius=4)
    napis = czcionka.render(tekst, True, ustawienia.KOLORY["tekst"])
    ekran.blit(napis, napis.get_rect(center=rect.center))


def _rysuj_ikone_wroga(ekran, nazwa, cx, cy):
    kolor = ustawienia.KOLORY["wrogowie"][nazwa]
    r = 6
    if nazwa == "Scout":
        punkty = [(cx + r, cy), (cx - r + 1, cy - r + 1), (cx - r + 1, cy + r - 1)]
    elif nazwa == "Grunt":
        punkty = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    else:
        punkty = [(cx + math.cos(i * math.pi / 3.0) * r, cy + math.sin(i * math.pi / 3.0) * r) for i in range(6)]
    pygame.draw.polygon(ekran, kolor, punkty)


def rysuj_hud(ekran, baza, wiezyczka, generator, lista_wrogow, zabici, wynik_pkt, klatka, stan, czcionki):
    panel_x = ustawienia.SZEROKOSC_ARENY
    pygame.draw.rect(
        ekran,
        ustawienia.KOLORY["hud_tlo"],
        (panel_x, 0, ustawienia.SZEROKOSC_HUD, ustawienia.WYSOKOSC_OKNA),
    )
    pygame.draw.line(ekran, ustawienia.KOLORY["hud_ramka"], (panel_x, 0), (panel_x, ustawienia.WYSOKOSC_OKNA), 1)

    x0 = panel_x + 16
    szer = ustawienia.SZEROKOSC_HUD - 32
    y = 14

    ekran.blit(czcionki["tytul"].render("Obrona Bazy", True, ustawienia.KOLORY["tekst"]), (x0, y))
    if stan["pauza"] and not stan["koniec_gry"]:
        pauza_napis = czcionki["naglowek"].render("PAUZA", True, (240, 195, 75))
        ekran.blit(pauza_napis, (x0 + szer - pauza_napis.get_width(), y + 4))
    y += 24
    ekran.blit(czcionki["maly"].render(_etykieta_trybu(stan), True, ustawienia.KOLORY["akcent"]), (x0, y))
    y += 26

    # Karta stanu bazy: HP + Tarcza
    karta_bazy = pygame.Rect(x0, y, szer, 92)
    _rysuj_karte(ekran, karta_bazy)
    bx, bw = x0 + 10, szer - 20
    by = y + 8

    _rysuj_wiersz_klucz_wartosc(ekran, bx, by, bw, "Zdrowie bazy", f"{baza.hp} / {baza.hp_max}", czcionki)
    by += 21
    pygame.draw.rect(ekran, ustawienia.KOLORY["hp_tlo"], (bx, by, bw, 11), border_radius=3)
    ulamek = max(0.0, min(1.0, baza.hp / baza.hp_max))
    kolor_hp = ustawienia.KOLORY["hp_ok"] if ulamek > 0.4 else ustawienia.KOLORY["hp_niskie"]
    if ulamek > 0:
        pygame.draw.rect(ekran, kolor_hp, (bx, by, int(bw * ulamek), 11), border_radius=3)
    by += 20

    _rysuj_wiersz_klucz_wartosc(
        ekran,
        bx,
        by,
        bw,
        "Tarcza (max 50%)",
        f"{baza.tarcza} / {baza.tarcza_max}",
        czcionki,
        kolor_wart=ustawienia.KOLORY["tarcza"],
    )
    by += 21
    pygame.draw.rect(ekran, ustawienia.KOLORY["tarcza_tlo"], (bx, by, bw, 8), border_radius=2)
    ulamek_tarczy = max(0.0, min(1.0, baza.tarcza / baza.tarcza_max)) if baza.tarcza_max > 0 else 0.0
    if ulamek_tarczy > 0:
        pygame.draw.rect(ekran, ustawienia.KOLORY["tarcza"], (bx, by, max(2, int(bw * ulamek_tarczy)), 8), border_radius=2)
    y += 102

    # Siatka 2x2 najważniejszych wskaźników przebiegu gry
    fala_max = f"/{generator.liczba_fal}" if generator.liczba_fal else "/∞"
    kafelki = [
        ("FALA", f"{generator.biezaca_fala}{fala_max}"),
        ("CZAS", f"{klatka / ustawienia.FPS:.1f} s"),
        ("PUNKTY", str(wynik_pkt)),
        ("POKONANI", str(zabici)),
    ]
    szer_k = (szer - 8) // 2
    wys_k = 46
    for idx, (tyt, val) in enumerate(kafelki):
        kx = x0 + (idx % 2) * (szer_k + 8)
        ky = y + (idx // 2) * (wys_k + 8)
        _rysuj_karte(ekran, pygame.Rect(kx, ky, szer_k, wys_k))
        ekran.blit(czcionki["maly"].render(tyt, True, ustawienia.KOLORY["tekst_stonowany"]), (kx + 9, ky + 6))
        ekran.blit(czcionki["liczba"].render(val, True, ustawienia.KOLORY["tekst"]), (kx + 9, ky + 20))
    y += 2 * wys_k + 18

    # Szczegóły symulacji wyrównane w dwóch kolumnach
    wys_detali = 114 if stan["debug"] else 94
    _rysuj_karte(ekran, pygame.Rect(x0, y, szer, wys_detali))
    dy = y + 8
    dps = ustawienia.OBRAZENIA_WIEZYCZKI * (ustawienia.FPS / ustawienia.COOLDOWN_STRZALU)
    detale = [
        ("Wrogowie na mapie", len(lista_wrogow)),
        ("Zmiany celu", wiezyczka.przelaczenia_celu),
        ("Działko", f"{ustawienia.OBRAZENIA_WIEZYCZKI} dmg ({dps:.0f}/s)"),
        ("Seed  /  Tempo", f"{stan['seed']}   •   {stan['mnoznik_tempa']}x"),
    ]
    for etykieta, wart in detale:
        _rysuj_wiersz_klucz_wartosc(ekran, bx, dy, bw, etykieta, wart, czcionki)
        dy += 20
    if stan["debug"]:
        ekran.blit(czcionki["maly"].render("Debug [D]: P = priorytet, d = dystans [px]", True, (240, 195, 75)), (bx, dy + 2))
    y += wys_detali + 10

    # Dwa główne przełączniki widoku i trybu fal
    przycisk_fale = pygame.Rect(x0, y, szer, 28)
    tekst_fale = "Fale: bez limitu  [L]" if stan["bez_limitu_fal"] else f"Limit fal: {ustawienia.LICZBA_FAL}  [L]"
    _rysuj_przycisk(ekran, przycisk_fale, tekst_fale, stan["bez_limitu_fal"], czcionki["maly"])

    przycisk_ekran = pygame.Rect(x0, y + 34, szer, 28)
    tekst_ekran = "Okno: pełny ekran  [F11]" if stan["pelny_ekran"] else "Okno: standardowe  [F11]"
    _rysuj_przycisk(ekran, przycisk_ekran, tekst_ekran, stan["pelny_ekran"], czcionki["maly"])

    stan["przyciski_hud"] = {
        "bez_limitu": przycisk_fale,
        "pelny_ekran": przycisk_ekran,
    }
    y += 74

    # Jednostki z kształtami dopasowanymi do planszy
    _rysuj_karte(ekran, pygame.Rect(x0, y, szer, 92))
    ekran.blit(czcionki["naglowek"].render("Jednostki", True, ustawienia.KOLORY["tekst"]), (bx, y + 6))
    jy = y + 26
    for nazwa in ("Scout", "Grunt", "Tank"):
        stat = ustawienia.STATYSTYKI_WROGOW[nazwa]
        heal = ustawienia.LECZENIE_ZA_ZABICIE.get(nazwa, 0)
        _rysuj_ikone_wroga(ekran, nazwa, bx + 6, jy + 8)
        ekran.blit(czcionki["maly"].render(nazwa, True, ustawienia.KOLORY["tekst"]), (bx + 18, jy))
        opis = czcionki["maly"].render(
            f"HP {stat['hp']}   v{stat['predkosc']}   +{heal}",
            True,
            ustawienia.KOLORY["tekst_stonowany"],
        )
        ekran.blit(opis, (bx + bw - opis.get_width(), jy))
        jy += 20
    y += 102

    # Kompaktowa legenda klawiszy w 2 kolumnach
    ekran.blit(czcionki["naglowek"].render("Sterowanie", True, ustawienia.KOLORY["tekst"]), (x0, y))
    y += 20
    klawisze = [
        ("SPACJA", "Pauza"),
        ("B", "Zmiana bota"),
        ("M", "Manualny"),
        ("D", "Debug"),
        ("1-3", "Tempo"),
        ("L", "Bez limitu"),
        ("F11", "Pełny ekran"),
        ("R", "Restart"),
    ]
    szer_kol = (szer - 6) // 2
    for idx, (kl, opis) in enumerate(klawisze):
        kx = x0 + (idx % 2) * (szer_kol + 6)
        ky = y + (idx // 2) * 23
        badge = czcionki["klawisz"].render(kl, True, ustawienia.KOLORY["tekst"])
        ramka_k = pygame.Rect(kx, ky, badge.get_width() + 10, 18)
        pygame.draw.rect(ekran, ustawienia.KOLORY["hud_klawisz"], ramka_k, border_radius=3)
        pygame.draw.rect(ekran, ustawienia.KOLORY["hud_ramka"], ramka_k, 1, border_radius=3)
        ekran.blit(badge, badge.get_rect(center=ramka_k.center))
        ekran.blit(czcionki["maly"].render(opis, True, ustawienia.KOLORY["tekst_stonowany"]), (ramka_k.right + 6, ky + 1))

    if stan["koniec_gry"]:
        tekst = "Wygrana! Obroniono bazę" if stan["wygrana"] else "Przegrana — baza zniszczona"
        kolor = ustawienia.KOLORY["hp_ok"] if stan["wygrana"] else ustawienia.KOLORY["hp_niskie"]
        napis = czcionki["koniec"].render(tekst, True, kolor)
        rect = napis.get_rect(center=(ustawienia.SZEROKOSC_ARENY / 2, ustawienia.WYSOKOSC_ARENY / 2 - 70))
        tlo_banera = rect.inflate(32, 20)
        pygame.draw.rect(ekran, (16, 19, 24), tlo_banera, border_radius=5)
        pygame.draw.rect(ekran, kolor, tlo_banera, 2, border_radius=5)
        ekran.blit(napis, rect)
