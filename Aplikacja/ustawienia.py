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
BAZA_TARCZA_MAX_PROCENT = 0.50  # Maksymalna tarcza jako ułamek max HP (domyślnie 50%)
ODNOWIENIE_HP_PO_FALI = True

# Parametry siły i zachowania działka (teoretyczny DPS = OBRAZENIA * FPS / COOLDOWN)
OBRAZENIA_WIEZYCZKI = 50
COOLDOWN_STRZALU = 17
PREDKOSC_OBROTU_LUFY = 4.335  # stopnie na klatkę (~260 deg/s; kolejne 15% wolniej)
PREDKOSC_POCISKU = 14.0
DLUGOSC_LUFY = 34.0
TOLERANCJA_STRZALU_ST = 5.0
INTERWAL_OCENY = 4
PROG_PRZELACZENIA = 5.0
BONUS_KATOWY = 3.0

# Przelicznik logicznej prędkości [0, 10] na fizyczne piksele w klatce przy 60 FPS
SKALA_RUCHU = 0.24

# Zakłócenia odczytu dystansu przez radar (w pikselach)
SZUM_RADARU_MIN = -25.0
SZUM_RADARU_MAX = 25.0

# Leczenie bazy po zabiciu wroga (1-3 HP w zależności od typu; nadmiar ponad HP max ładuje tarczę)
LECZENIE_ZA_ZABICIE = {
    "Scout": 1,
    "Grunt": 2,
    "Tank": 3,
}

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

# Konfiguracja generatora fal (domyślnie 30 fal; None lub tryb L/przycisk włącza fale bez limitu)
LICZBA_FAL = 30
PRZERWA_MIEDZY_FALAMI = 90
FALA_BAZOWA_LICZBA_WROGOW = 7
FALA_PRZYROST_WROGOW = 1
FALA_INTERWAL_START = 76
FALA_INTERWAL_SPADEK = 1.22
FALA_INTERWAL_MIN = 26
FALA_MNOZNIK_PREDKOSCI_START = 0.70
FALA_PRZYROST_PREDKOSCI = 0.012
FALA_PRZYROST_HP_OD = 6
FALA_PRZYROST_HP = 0.004

KOLORY = {
    "tlo": (14, 19, 29),
    "siatka": (24, 34, 52),
    "radar_blisko": (120, 48, 56),
    "radar_srednio": (52, 78, 108),
    "hud_tlo": (22, 25, 31),
    "hud_karta": (30, 34, 42),
    "hud_ramka": (54, 61, 74),
    "hud_klawisz": (41, 47, 58),
    "tekst": (235, 238, 243),
    "tekst_stonowany": (150, 159, 174),
    "akcent": (96, 178, 232),
    "baza": (42, 132, 214),
    "baza_obwodka": (124, 206, 255),
    "baza_trafienie": (235, 76, 86),
    "lufa": (214, 224, 238),
    "pocisk": (255, 224, 102),
    "smuga_pocisku": (255, 168, 56),
    "hp_tlo": (38, 42, 54),
    "hp_ok": (76, 209, 128),
    "hp_niskie": (235, 86, 86),
    "tarcza": (86, 214, 255),
    "tarcza_tlo": (28, 42, 58),
    "cel_linia": (255, 214, 92),
    "wrogowie": {
        "Scout": (245, 196, 66),
        "Grunt": (235, 122, 52),
        "Tank": (196, 56, 72),
    },
}
