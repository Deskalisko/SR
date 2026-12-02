import pygame
import ustawienia
from .ekran_skalowanie import przelicz_pozycje_myszy

KOLEJNOSC_BOTOW = ("tsk2", "tsk1", "closest")


def obsluz_zdarzenia(stan, ekran):
    reset_zadany = False
    przyciski = stan.get("przyciski_hud", {})

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            stan["dziala"] = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                stan["pauza"] = not stan["pauza"]
            elif event.key == pygame.K_b:
                idx = KOLEJNOSC_BOTOW.index(stan["tryb_bota"])
                stan["tryb_bota"] = KOLEJNOSC_BOTOW[(idx + 1) % len(KOLEJNOSC_BOTOW)]
            elif event.key == pygame.K_d:
                stan["debug"] = not stan["debug"]
            elif event.key == pygame.K_1:
                stan["mnoznik_tempa"] = 1
            elif event.key == pygame.K_2:
                stan["mnoznik_tempa"] = 2
            elif event.key == pygame.K_3:
                stan["mnoznik_tempa"] = 5
            elif event.key == pygame.K_m:
                stan["tryb_manualny"] = not stan["tryb_manualny"]
            elif event.key == pygame.K_l:
                stan["bez_limitu_fal"] = not stan["bez_limitu_fal"]
                stan["zmien_limit_fal"] = True
            elif event.key in (pygame.K_F11, pygame.K_f):
                stan["pelny_ekran"] = not stan["pelny_ekran"]
                stan["zmien_ekran"] = True
            elif event.key == pygame.K_r:
                reset_zadany = True
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            lx, ly = przelicz_pozycje_myszy(ekran, event.pos)
            klik_hud = False
            if "bez_limitu" in przyciski and przyciski["bez_limitu"].collidepoint(lx, ly):
                stan["bez_limitu_fal"] = not stan["bez_limitu_fal"]
                stan["zmien_limit_fal"] = True
                klik_hud = True
            elif "pelny_ekran" in przyciski and przyciski["pelny_ekran"].collidepoint(lx, ly):
                stan["pelny_ekran"] = not stan["pelny_ekran"]
                stan["zmien_ekran"] = True
                klik_hud = True

            if not klik_hud and stan["tryb_manualny"] and lx < ustawienia.SZEROKOSC_ARENY:
                stan["strzal_manualny"] = True

    lx, ly = przelicz_pozycje_myszy(ekran, pygame.mouse.get_pos())
    stan["pozycja_myszy"] = (min(lx, ustawienia.SZEROKOSC_ARENY - 1), ly)
    if stan["tryb_manualny"] and lx < ustawienia.SZEROKOSC_ARENY and pygame.mouse.get_pressed()[0]:
        stan["strzal_manualny"] = True

    return reset_zadany
