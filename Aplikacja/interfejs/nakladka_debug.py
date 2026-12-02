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
        ekran.blit(napis, (int(wrog.x - napis.get_width() / 2), int(wrog.y + wrog.promien + 4)))
