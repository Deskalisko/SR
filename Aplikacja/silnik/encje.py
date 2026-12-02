import math
import ustawienia


class Baza:
    def __init__(self, x=ustawienia.BAZA_X, y=ustawienia.BAZA_Y, hp=ustawienia.BAZA_HP_START):
        self.x = float(x)
        self.y = float(y)
        self.promien = float(ustawienia.PROMIEN_BAZY)
        self.hp_max = int(hp)
        self.hp = int(hp)
        self.tarcza_max = max(0, int(round(self.hp_max * ustawienia.BAZA_TARCZA_MAX_PROCENT)))
        self.tarcza = 0
        self.licznik_trafienia = 0

    def przyjmij_obrazenia(self, obrazenia):
        if obrazenia <= 0 or self.hp <= 0:
            return
        pochloniete = min(self.tarcza, int(obrazenia))
        self.tarcza -= pochloniete
        reszta = int(obrazenia) - pochloniete
        if reszta > 0:
            self.hp = max(0, self.hp - reszta)
        self.licznik_trafienia = 12

    def ulecz_za_zabojstwo(self, typ_wroga):
        ile_hp = int(ustawienia.LECZENIE_ZA_ZABICIE.get(typ_wroga, 0))
        if ile_hp <= 0 or self.hp <= 0:
            return
        brakujace_hp = max(0, self.hp_max - self.hp)
        do_hp = min(ile_hp, brakujace_hp)
        self.hp += do_hp
        nadwyzka = ile_hp - do_hp
        if nadwyzka > 0 and self.tarcza_max > 0:
            self.tarcza = min(self.tarcza_max, self.tarcza + nadwyzka)

    def odnow_po_fali(self):
        if ustawienia.ODNOWIENIE_HP_PO_FALI and self.hp > 0:
            self.hp = self.hp_max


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
