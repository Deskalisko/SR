import random
import ustawienia
from .encje import Wrog


class GeneratorFal:
    """Deterministyczny generator fal od bardzo wolnej Fali 1 po przytłaczające fale końcowe."""

    def __init__(self, seed=1, liczba_fal=ustawienia.LICZBA_FAL):
        self.rng = random.Random(seed)
        self.liczba_fal = liczba_fal
        self.biezaca_fala = 0
        self.kolejka_spawn = []
        self.pauza_do_klatki = 1
        self.wszystkie_wygenerowane = False

    def _losuj_punkt_krawedzi(self):
        krawedz = self.rng.choice(("top", "bottom", "left", "right"))
        if krawedz == "top":
            return self.rng.uniform(0.0, ustawienia.SZEROKOSC_ARENY), 0.0
        if krawedz == "bottom":
            return self.rng.uniform(0.0, ustawienia.SZEROKOSC_ARENY), float(ustawienia.WYSOKOSC_ARENY)
        if krawedz == "left":
            return 0.0, self.rng.uniform(0.0, ustawienia.WYSOKOSC_ARENY)
        return float(ustawienia.SZEROKOSC_ARENY), self.rng.uniform(0.0, ustawienia.WYSOKOSC_ARENY)

    def _przygotuj_nastepna_fale(self, start_klatka):
        self.biezaca_fala += 1
        nr = self.biezaca_fala
        ile = ustawienia.FALA_BAZOWA_LICZBA_WROGOW + nr * ustawienia.FALA_PRZYROST_WROGOW
        interwal = max(
            ustawienia.FALA_INTERWAL_MIN,
            int(round(ustawienia.FALA_INTERWAL_START - (nr - 1) * ustawienia.FALA_INTERWAL_SPADEK)),
        )
        mnoznik_v = ustawienia.FALA_MNOZNIK_PREDKOSCI_START + (nr - 1) * ustawienia.FALA_PRZYROST_PREDKOSCI
        mnoznik_hp = 1.0 + max(0, nr - (ustawienia.FALA_PRZYROST_HP_OD - 1)) * ustawienia.FALA_PRZYROST_HP
        waga_tank = 0 if nr == 1 else nr

        klatka_spawnu = start_klatka
        for _ in range(ile):
            typ = self.rng.choices(
                ("Scout", "Grunt", "Tank"),
                weights=(2 + nr, 4, waga_tank),
            )[0]
            x, y = self._losuj_punkt_krawedzi()
            wrog = Wrog(typ, x, y, mnoznik_predkosci=mnoznik_v, mnoznik_hp=mnoznik_hp)
            self.kolejka_spawn.append((klatka_spawnu, wrog))
            klatka_spawnu += interwal

        self.pauza_do_klatki = klatka_spawnu
        if self.liczba_fal is not None and self.biezaca_fala >= self.liczba_fal:
            self.wszystkie_wygenerowane = True

    def rozpocznij_przerwe(self, klatka):
        self.pauza_do_klatki = max(self.pauza_do_klatki, klatka + ustawienia.PRZERWA_MIEDZY_FALAMI)

    def czy_fala_wyczyszczona(self, aktywni_wrogowie):
        return self.biezaca_fala > 0 and not self.kolejka_spawn and not aktywni_wrogowie

    def ustaw_tryb_bez_limitu(self, bez_limitu):
        if bez_limitu:
            self.liczba_fal = None
            self.wszystkie_wygenerowane = False
        else:
            self.liczba_fal = ustawienia.LICZBA_FAL
            self.wszystkie_wygenerowane = self.biezaca_fala >= self.liczba_fal

    def aktualizuj(self, klatka, aktywni_wrogowie):
        if not self.wszystkie_wygenerowane and not self.kolejka_spawn and klatka >= self.pauza_do_klatki:
            if self.biezaca_fala == 0 or not aktywni_wrogowie:
                self._przygotuj_nastepna_fale(klatka)

        while self.kolejka_spawn and self.kolejka_spawn[0][0] <= klatka:
            _, wrog = self.kolejka_spawn.pop(0)
            aktywni_wrogowie.append(wrog)

    def czy_koniec_fal(self, aktywni_wrogowie):
        return self.wszystkie_wygenerowane and not self.kolejka_spawn and not aktywni_wrogowie
