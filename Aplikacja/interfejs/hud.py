import pygame
import ustawienia


def inicjalizuj_czcionki():
    return {
        "tytul": pygame.font.SysFont("segoeui", 20, bold=True),
        "naglowek": pygame.font.SysFont("segoeui", 16, bold=True),
        "tekst": pygame.font.SysFont("consolas", 15),
        "maly": pygame.font.SysFont("consolas", 13),
        "koniec": pygame.font.SysFont("segoeui", 36, bold=True),
    }


def _etykieta_trybu(stan):
    if stan["tryb_manualny"]:
        return f"MANUALNY ({stan['tryb_bota'].upper()})"
    nazwy = {
        "tsk2": "TSK TYP 2 (IT2FS)",
        "tsk1": "TSK TYP 1 (T1FS)",
        "closest": "KLASYCZNY (NAJBLIŻSZY)",
    }
    return nazwy[stan["tryb_bota"]]


def _rysuj_przycisk(ekran, rect, tekst, aktywny, czcionka):
    tlo = (34, 78, 118) if aktywny else (30, 38, 56)
    ramka = ustawienia.KOLORY["akcent"] if aktywny else ustawienia.KOLORY["hud_ramka"]
    pygame.draw.rect(ekran, tlo, rect, border_radius=5)
    pygame.draw.rect(ekran, ramka, rect, 1, border_radius=5)
    napis = czcionka.render(tekst, True, ustawienia.KOLORY["tekst"])
    ekran.blit(napis, napis.get_rect(center=rect.center))


def rysuj_hud(ekran, baza, wiezyczka, generator, lista_wrogow, zabici, wynik_pkt, klatka, stan, czcionki):
    panel_x = ustawienia.SZEROKOSC_ARENY
    pygame.draw.rect(
        ekran,
        ustawienia.KOLORY["hud_tlo"],
        (panel_x, 0, ustawienia.SZEROKOSC_HUD, ustawienia.WYSOKOSC_OKNA),
    )
    pygame.draw.line(
        ekran,
        ustawienia.KOLORY["hud_ramka"],
        (panel_x, 0),
        (panel_x, ustawienia.WYSOKOSC_OKNA),
        2,
    )

    x0 = panel_x + 18
    szer_zawartosci = ustawienia.SZEROKOSC_HUD - 36
    y = 18
    ekran.blit(czcionki["tytul"].render("TOWER DEFENSE AI", True, ustawienia.KOLORY["akcent"]), (x0, y))
    y += 26
    ekran.blit(czcionki["maly"].render("Sterownik TSK Typ 2 (Nie-Tan)", True, ustawienia.KOLORY["tekst_stonowany"]), (x0, y))
    y += 28

    ekran.blit(czcionki["naglowek"].render(f"HP Bazy: {baza.hp} / {baza.hp_max}", True, ustawienia.KOLORY["tekst"]), (x0, y))
    y += 22
    pygame.draw.rect(ekran, ustawienia.KOLORY["hp_tlo"], (x0, y, szer_zawartosci, 15), border_radius=3)
    ulamek = max(0.0, min(1.0, baza.hp / baza.hp_max))
    kolor_hp = ustawienia.KOLORY["hp_ok"] if ulamek > 0.4 else ustawienia.KOLORY["hp_niskie"]
    if ulamek > 0:
        pygame.draw.rect(ekran, kolor_hp, (x0, y, int(szer_zawartosci * ulamek), 15), border_radius=3)
    y += 28

    fala_max = f"/{generator.liczba_fal}" if generator.liczba_fal else " (bez limitu)"
    dps = ustawienia.OBRAZENIA_WIEZYCZKI * (ustawienia.FPS / ustawienia.COOLDOWN_STRZALU)
    wiersze = [
        f"Tryb: {_etykieta_trybu(stan)}",
        f"Fala: {generator.biezaca_fala}{fala_max}",
        f"Czas: {klatka / ustawienia.FPS:.1f} s",
        f"Wrogowie na mapie: {len(lista_wrogow)}",
        f"Pokonani: {zabici}",
        f"Punkty: {wynik_pkt}",
        f"Przełączenia celu: {wiezyczka.przelaczenia_celu}",
        f"Seed: {stan['seed']} | Tempo: {stan['mnoznik_tempa']}x",
        f"Moc działka: {dps:.1f} DPS",
        f"Debug [D]: {'ON' if stan['debug'] else 'OFF'}",
    ]
    for linia in wiersze:
        kolor = ustawienia.KOLORY["akcent"] if linia.startswith("Tryb:") else ustawienia.KOLORY["tekst"]
        ekran.blit(czcionki["tekst"].render(linia, True, kolor), (x0, y))
        y += 22

    if stan["debug"]:
        ekran.blit(czcionki["maly"].render("P=priorytet, d=dystans[px]", True, (255, 214, 92)), (x0, y))
        y += 20

    if stan["pauza"] and not stan["koniec_gry"]:
        ekran.blit(czcionki["naglowek"].render("PAUZA", True, (255, 214, 92)), (x0, y + 2))

    # Klikalne przyciski zmiany limitu fal oraz pełnego ekranu
    y_przyciski = 398
    przycisk_fale = pygame.Rect(x0, y_przyciski, szer_zawartosci, 28)
    tekst_fale = "Fale: BEZ LIMITU [L]" if stan["bez_limitu_fal"] else f"Limit fal: {ustawienia.LICZBA_FAL} [L]"
    _rysuj_przycisk(ekran, przycisk_fale, tekst_fale, stan["bez_limitu_fal"], czcionki["maly"])

    przycisk_ekran = pygame.Rect(x0, y_przyciski + 36, szer_zawartosci, 28)
    tekst_ekran = "Tryb: PEŁNY EKRAN [F11]" if stan["pelny_ekran"] else "Tryb: OKNO [F11]"
    _rysuj_przycisk(ekran, przycisk_ekran, tekst_ekran, stan["pelny_ekran"], czcionki["maly"])

    stan["przyciski_hud"] = {
        "bez_limitu": przycisk_fale,
        "pelny_ekran": przycisk_ekran,
    }

    y_ster = ustawienia.WYSOKOSC_OKNA - 285
    ekran.blit(czcionki["naglowek"].render("Sterowanie:", True, ustawienia.KOLORY["akcent"]), (x0, y_ster))
    y_ster += 22
    sterowanie = [
        "SPACJA  Pauza / wznowienie",
        "B       Zmiana bota",
        "D       Nakładka debug",
        "1 / 2 / 3  Tempo (1x/2x/5x)",
        "M + LPM Tryb manualny",
        "L       Fale bez limitu",
        "F11 / F Pełny ekran",
        "R       Restart (ten seed)",
    ]
    for linia in sterowanie:
        ekran.blit(czcionki["maly"].render(linia, True, ustawienia.KOLORY["tekst_stonowany"]), (x0, y_ster))
        y_ster += 19

    y_ster += 8
    ekran.blit(czcionki["naglowek"].render("Jednostki:", True, ustawienia.KOLORY["akcent"]), (x0, y_ster))
    y_ster += 22
    for nazwa in ("Scout", "Grunt", "Tank"):
        stat = ustawienia.STATYSTYKI_WROGOW[nazwa]
        pygame.draw.circle(ekran, ustawienia.KOLORY["wrogowie"][nazwa], (x0 + 6, y_ster + 7), 5)
        opis = f"{nazwa:5s} HP:{stat['hp']} V:{stat['predkosc']}"
        ekran.blit(czcionki["maly"].render(opis, True, ustawienia.KOLORY["tekst_stonowany"]), (x0 + 18, y_ster))
        y_ster += 18

    if stan["koniec_gry"]:
        tekst = "WYGRANA! Obroniono bazę" if stan["wygrana"] else "PRZEGRANA — Baza zniszczona"
        kolor = ustawienia.KOLORY["hp_ok"] if stan["wygrana"] else ustawienia.KOLORY["hp_niskie"]
        napis = czcionki["koniec"].render(tekst, True, kolor)
        rect = napis.get_rect(center=(ustawienia.SZEROKOSC_ARENY / 2, ustawienia.WYSOKOSC_ARENY / 2 - 70))
        tlo_banera = rect.inflate(32, 20)
        pygame.draw.rect(ekran, (12, 16, 24), tlo_banera, border_radius=6)
        pygame.draw.rect(ekran, kolor, tlo_banera, 2, border_radius=6)
        ekran.blit(napis, rect)
