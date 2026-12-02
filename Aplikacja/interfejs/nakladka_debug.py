import pygame
import ustawienia


def rysuj_nakladke_debug(ekran, wiezyczka, lista_wrogow, czcionka):
    if wiezyczka.aktualny_cel is not None and wiezyczka.aktualny_cel in lista_wrogow:
        cel = wiezyczka.aktualny_cel
        pygame.draw.line(
            ekran,
            ustawienia.KOLORY["cel_linia"],
            (int(wiezyczka.x), int(wiezyczka.y)),
            (int(cel.x), int(cel.y)),
            1,
        )

    for wrog in lista_wrogow:
        etykieta = f"P:{wrog.priorytet:4.1f} d:{wrog.dystans:3.0f}"
        napis = czcionka.render(etykieta, True, (235, 240, 250))
        tx = int(wrog.x - napis.get_width() / 2)
        tx = max(4, min(ustawienia.SZEROKOSC_ARENY - napis.get_width() - 4, tx))
        ty = int(wrog.y + wrog.promien + 4)
        if ty + napis.get_height() > ustawienia.WYSOKOSC_ARENY - 4:
            ty = int(wrog.y - wrog.promien - napis.get_height() - 12)
        ekran.blit(napis, (tx, max(4, ty)))
