import os
import sys
import unittest

KATALOG_APLIKACJI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KATALOG_APLIKACJI not in sys.path:
    sys.path.insert(0, KATALOG_APLIKACJI)

from pyit2fls import T1TSK

from interfejs.podpowiedz_celu import kolor_priorytetu
from logika_rozmyta.tsk_typ1 import oblicz_priorytet_tsk1
from logika_rozmyta.tsk_typ2 import oblicz_priorytet_tsk2
from logika_rozmyta.zbiory_i_reguly import (
    PARAMETRY_T1,
    REGULY_TSK,
    oblicz_przynaleznosc,
    zbuduj_zbiory_pyit2fls,
)
from silnik.generator_fal import GeneratorFal
from silnik.symulacja import uruchom_symulacje


class TestSterownikaISilnika(unittest.TestCase):
    def test_zgodnosc_tsk1_z_pyit2fls(self):
        zbiory_t1, _ = zbuduj_zbiory_pyit2fls()
        sterownik = T1TSK()
        sterownik.add_input_variable("dystans")
        sterownik.add_input_variable("predkosc")
        sterownik.add_input_variable("hp")
        sterownik.add_output_variable("priorytet")

        for sd, sv, sh, fn in REGULY_TSK:
            sterownik.add_rule(
                [
                    ("dystans", zbiory_t1["dystans"][sd]),
                    ("predkosc", zbiory_t1["predkosc"][sv]),
                    ("hp", zbiory_t1["hp"][sh]),
                ],
                [("priorytet", fn)],
            )

        probki = [
            (40.0, 8.5, 20.0),
            (230.0, 5.0, 55.0),
            (520.0, 1.8, 90.0),
            (110.0, 6.2, 40.0),
        ]
        for d, v, hp in probki:
            oczekiwany_raw = sterownik.evaluate({"dystans": d, "predkosc": v, "hp": hp}, (d, v, hp))["priorytet"]
            oczekiwany = max(0.0, min(100.0, float(oczekiwany_raw)))
            obliczony = oblicz_priorytet_tsk1(d, v, hp)
            self.assertAlmostEqual(obliczony, oczekiwany, delta=0.5)

    def test_brak_martwych_stref_reguly(self):
        for d in (0, 100, 230, 350, 500, 650):
            for v in (0.0, 2.5, 5.0, 7.5, 10.0):
                for hp in (0, 30, 55, 80, 100):
                    mu_d = {k: oblicz_przynaleznosc(d, t, p) for k, (t, p) in PARAMETRY_T1["dystans"].items()}
                    mu_v = {k: oblicz_przynaleznosc(v, t, p) for k, (t, p) in PARAMETRY_T1["predkosc"].items()}
                    mu_h = {k: oblicz_przynaleznosc(hp, t, p) for k, (t, p) in PARAMETRY_T1["hp"].items()}
                    suma_wag = sum(min(mu_d[sd], mu_v[sv], mu_h[sh]) for sd, sv, sh, _ in REGULY_TSK)
                    self.assertGreater(suma_wag, 0.0)

                    p1 = oblicz_priorytet_tsk1(d, v, hp)
                    p2 = oblicz_priorytet_tsk2(d, v, hp)
                    self.assertGreaterEqual(p1, 0.0)
                    self.assertGreaterEqual(p2, 0.0)
                    self.assertLessEqual(p1, 100.0)
                    self.assertLessEqual(p2, 100.0)

    def test_hierarchia_priorytetow_tsk2(self):
        bliski_szybki = oblicz_priorytet_tsk2(45.0, 8.0, 20.0)
        daleki_czolg = oblicz_priorytet_tsk2(550.0, 1.8, 95.0)
        self.assertGreater(bliski_szybki, daleki_czolg + 40.0)

    def test_gradient_manualny_ponad_200_odcieni(self):
        kolory = {kolor_priorytetu(p * 0.4) for p in range(251)}
        self.assertGreaterEqual(len(kolory), 200)

    def test_deterministycznosc_generatora_fal(self):
        g1 = GeneratorFal(seed=7)
        g2 = GeneratorFal(seed=7)
        w1, w2 = [], []
        for klatka in range(1, 300):
            g1.aktualizuj(klatka, w1)
            g2.aktualizuj(klatka, w2)
        self.assertEqual(len(w1), len(w2))
        for a, b in zip(w1, w2):
            self.assertEqual((a.typ, round(a.x, 4), round(a.y, 4)), (b.typ, round(b.x, 4), round(b.y, 4)))

    def test_symulacja_headless_i_dummy_pygame(self):
        wynik = uruchom_symulacje(tryb_bota="tsk2", seed=1, tryb_graficzny=False, max_klatek=200)
        self.assertEqual(wynik["klatki"], 200)
        self.assertGreaterEqual(wynik["osiagnieta_fala"], 1)

        os.environ["SDL_VIDEODRIVER"] = "dummy"
        os.environ["SDL_AUDIODRIVER"] = "dummy"
        wynik_ui = uruchom_symulacje(tryb_bota="manual", seed=1, tryb_graficzny=True, max_klatek=60)
        self.assertEqual(wynik_ui["klatki"], 60)

    def test_ustawienia_i_przelaczanie_limitu_fal(self):
        import ustawienia
        from interfejs.ekran_skalowanie import przelicz_pozycje_myszy
        import pygame

        self.assertAlmostEqual(ustawienia.PREDKOSC_OBROTU_LUFY, 5.1)
        self.assertEqual(ustawienia.LICZBA_FAL, 10)

        g = GeneratorFal(seed=1, liczba_fal=10)
        g.ustaw_tryb_bez_limitu(True)
        self.assertIsNone(g.liczba_fal)
        self.assertFalse(g.wszystkie_wygenerowane)

        ekran_testowy = pygame.Surface((1920, 1080))
        lx, ly = przelicz_pozycje_myszy(ekran_testowy, (960, 540))
        self.assertAlmostEqual(lx, 640.0, delta=2.0)
        self.assertAlmostEqual(ly, 400.0, delta=2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
