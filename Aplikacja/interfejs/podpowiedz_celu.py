import pygame


def kolor_priorytetu(priorytet):
    """Mapuje priorytet [0, 100] na ciągły gradient RGB (ponad 250 odcieni)."""
    t = max(0.0, min(1.0, float(priorytet) / 100.0))
    if t <= 0.5:
        u = t * 2.0
        r = int(70 + (250 - 70) * u)
        g = int(175 + (200 - 175) * u)
        b = int(235 + (55 - 235) * u)
    else:
        u = (t - 0.5) * 2.0
        r = int(250 + (255 - 250) * u)
        g = int(200 + (50 - 200) * u)
        b = int(55 + (65 - 55) * u)
    return (r, g, b)


def rysuj_podpowiedzi_manualne(ekran, lista_wrogow):
    if not lista_wrogow:
        return

    lider = max(lista_wrogow, key=lambda w: w.priorytet)
    for wrog in lista_wrogow:
        kolor = kolor_priorytetu(wrog.priorytet)
        grubosc = 2 if wrog.priorytet < 65.0 else 3
        promien = int(wrog.promien + 5)
        pygame.draw.circle(ekran, kolor, (int(wrog.x), int(wrog.y)), promien, grubosc)

    lx, ly = int(lider.x), int(lider.y)
    lr = int(lider.promien + 9)
    kolor_lidera = kolor_priorytetu(lider.priorytet)
    pygame.draw.line(ekran, kolor_lidera, (lx - lr - 4, ly), (lx - lr + 3, ly), 2)
    pygame.draw.line(ekran, kolor_lidera, (lx + lr - 3, ly), (lx + lr + 4, ly), 2)
    pygame.draw.line(ekran, kolor_lidera, (lx, ly - lr - 4), (lx, ly - lr + 3), 2)
    pygame.draw.line(ekran, kolor_lidera, (lx, ly + lr - 3), (lx, ly + lr + 4), 2)
