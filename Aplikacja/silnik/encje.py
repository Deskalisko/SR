import math
import ustawienia


class Baza:
    def __init__(self, x=ustawienia.BAZA_X, y=ustawienia.BAZA_Y, hp=ustawienia.BAZA_HP_START):
        self.x = float(x)
        self.y = float(y)
        self.promien = float(ustawienia.PROMIEN_BAZY)
        self.hp_max = int(hp)
        self.hp = int(hp)
        self.licznik_trafienia = 0


class Wiezyczka:
    def __init__(self, x=ustawienia.BAZA_X, y=ustawienia.BAZA_Y):
        self.x = float(x)
        self.y = float(y)
        self.kat = 0.0
        self.cooldown = 0
        self.aktualny_cel = None
        self.przelaczenia_celu = 0
        self.odrzut = 0.0
        self.blysk_klatki = 0


class Wrog:
    def __init__(self, typ, x, y, mnoznik_predkosci=1.0, mnoznik_hp=1.0):
        dane = ustawienia.STATYSTYKI_WROGOW[typ]
        self.typ = typ
        self.x = float(x)
        self.y = float(y)
        self.promien = float(dane["promien"])
        self.hp_max = max(1, int(round(dane["hp"] * mnoznik_hp)))
        self.hp = self.hp_max
        self.predkosc = min(10.0, float(dane["predkosc"]) * mnoznik_predkosci)
        self.obrazenia = int(dane["obrazenia"])
        self.punkty = int(dane["punkty"])
        self.dystans_rzeczywisty = math.hypot(ustawienia.BAZA_X - self.x, ustawienia.BAZA_Y - self.y)
        self.dystans = min(650.0, self.dystans_rzeczywisty)
        self.priorytet = 0.0

    @property
    def hp_procent(self):
        return max(0.0, min(100.0, 100.0 * self.hp / self.hp_max))


class Pocisk:
    def __init__(self, x, y, kat_stopnie, obrazenia=ustawienia.OBRAZENIA_WIEZYCZKI):
        rad = math.radians(kat_stopnie)
        self.x = float(x)
        self.y = float(y)
        self.vx = math.cos(rad) * ustawienia.PREDKOSC_POCISKU
        self.vy = math.sin(rad) * ustawienia.PREDKOSC_POCISKU
        self.poprzedni_x = self.x
        self.poprzedni_y = self.y
        self.obrazenia = int(obrazenia)
        self.promien = 4.0
