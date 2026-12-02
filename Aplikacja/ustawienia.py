SZEROKOSC_ARENY = 1000
WYSOKOSC_ARENY = 800
SZEROKOSC_HUD = 280
SZEROKOSC_OKNA = SZEROKOSC_ARENY + SZEROKOSC_HUD
WYSOKOSC_OKNA = WYSOKOSC_ARENY
FPS = 60

BAZA_X = SZEROKOSC_ARENY / 2.0
BAZA_Y = WYSOKOSC_ARENY / 2.0
PROMIEN_BAZY = 30.0
BAZA_HP_START = 100

# Parametry siły i zachowania działka (teoretyczny DPS = OBRAZENIA * FPS / COOLDOWN)
OBRAZENIA_WIEZYCZKI = 50
COOLDOWN_STRZALU = 16
PREDKOSC_OBROTU_LUFY = 5.1  # stopnie na klatkę (306 deg/s przy 60 FPS; 15% wolniej dla czytelności decyzji)
PREDKOSC_POCISKU = 18.0
DLUGOSC_LUFY = 34.0
TOLERANCJA_STRZALU_ST = 5.0
INTERWAL_OCENY = 4
PROG_PRZELACZENIA = 5.0
BONUS_KATOWY = 3.0

# Przelicznik logicznej prędkości [0, 10] na fizyczne piksele w klatce przy 60 FPS
SKALA_RUCHU = 0.35

# Zakłócenia odczytu dystansu przez radar (w pikselach)
SZUM_RADARU_MIN = -25.0
SZUM_RADARU_MAX = 25.0

STATYSTYKI_WROGOW = {
    "Scout": {
        "hp": 45,
        "predkosc": 7.8,
        "obrazenia": 10,
        "punkty": 10,
        "promien": 12,
    },
    "Grunt": {
        "hp": 95,
        "predkosc": 4.6,
        "obrazenia": 18,
        "punkty": 20,
        "promien": 16,
    },
    "Tank": {
        "hp": 220,
        "predkosc": 1.8,
        "obrazenia": 35,
        "punkty": 40,
        "promien": 22,
    },
}

# Konfiguracja generatora fal (domyślnie 10 fal; None lub tryb L/przycisk włącza fale bez limitu)
LICZBA_FAL = 10
PRZERWA_MIEDZY_FALAMI = 120
FALA_BAZOWA_LICZBA_WROGOW = 3
FALA_PRZYROST_WROGOW = 3
FALA_INTERWAL_START = 85
FALA_INTERWAL_SPADEK = 10
FALA_INTERWAL_MIN = 12
FALA_MNOZNIK_PREDKOSCI_START = 0.70
FALA_PRZYROST_PREDKOSCI = 0.08
FALA_PRZYROST_HP_OD = 5
FALA_PRZYROST_HP = 0.10

KOLORY = {
    "tlo": (14, 19, 29),
    "siatka": (24, 34, 52),
    "radar_blisko": (120, 48, 56),
    "radar_srednio": (52, 78, 108),
    "hud_tlo": (20, 26, 38),
    "hud_ramka": (48, 62, 88),
    "tekst": (232, 238, 246),
    "tekst_stonowany": (152, 166, 188),
    "akcent": (72, 184, 245),
    "baza": (42, 132, 214),
    "baza_obwodka": (124, 206, 255),
    "baza_trafienie": (235, 76, 86),
    "lufa": (214, 224, 238),
    "pocisk": (255, 224, 102),
    "smuga_pocisku": (255, 168, 56),
    "hp_tlo": (38, 42, 54),
    "hp_ok": (76, 209, 128),
    "hp_niskie": (235, 86, 86),
    "cel_linia": (255, 214, 92),
    "wrogowie": {
        "Scout": (245, 196, 66),
        "Grunt": (235, 122, 52),
        "Tank": (196, 56, 72),
    },
}
