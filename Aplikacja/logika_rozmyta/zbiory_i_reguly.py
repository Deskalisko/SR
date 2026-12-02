import numpy as np
from pyit2fls import IT2FS, T1FS, trapezoid_mf, tri_mf

# Uniwersa zmiennych wejściowych zgodne ze specyfikacją
DYSTANS_UNIWERSUM = np.linspace(0.0, 650.0, 1000)
PREDKOSC_UNIWERSUM = np.linspace(0.0, 10.0, 1000)
HP_UNIWERSUM = np.linspace(0.0, 100.0, 1000)

# Parametry zbiorów Typu 1 (środek pasma niepewności Typu 2)
PARAMETRY_T1 = {
    "dystans": {
        "BARDZO_BLISKO": ("trap", [-1.0, 0.0, 60.0, 135.0, 1.0]),
        "SREDNIO": ("tri", [100.0, 230.0, 360.0, 1.0]),
        "DALEKO": ("trap", [305.0, 405.0, 650.0, 651.0, 1.0]),
    },
    "predkosc": {
        "WOLNY": ("trap", [-0.1, 0.0, 2.0, 4.0, 1.0]),
        "SREDNI": ("tri", [3.0, 5.0, 7.0, 1.0]),
        "SZYBKI": ("trap", [6.0, 8.0, 10.0, 10.1, 1.0]),
    },
    "hp": {
        "MALO": ("trap", [-0.1, 0.0, 20.0, 45.0, 1.0]),
        "SREDNIO": ("tri", [30.0, 55.0, 80.0, 1.0]),
        "DUZO": ("trap", [65.0, 84.0, 100.0, 101.0, 1.0]),
    },
}

# Parametry przedziałowych zbiorów Typu 2 (UMF i LMF)
# Zbiory odległości mają szersze pasmo niepewności przez szum radaru
PARAMETRY_T2 = {
    "dystans": {
        "BARDZO_BLISKO": ("trap", [-1.0, 0.0, 70.0, 150.0, 1.0], [-1.0, 0.0, 50.0, 120.0, 0.99]),
        "SREDNIO": ("tri", [90.0, 230.0, 370.0, 1.0], [115.0, 230.0, 345.0, 0.99]),
        "DALEKO": ("trap", [290.0, 390.0, 650.0, 651.0, 1.0], [320.0, 420.0, 650.0, 651.0, 0.99]),
    },
    "predkosc": {
        "WOLNY": ("trap", [-0.1, 0.0, 2.2, 4.2, 1.0], [-0.1, 0.0, 1.8, 3.8, 0.99]),
        "SREDNI": ("tri", [2.8, 5.0, 7.2, 1.0], [3.2, 5.0, 6.8, 0.99]),
        "SZYBKI": ("trap", [5.8, 7.8, 10.0, 10.1, 1.0], [6.2, 8.2, 10.0, 10.1, 0.99]),
    },
    "hp": {
        "MALO": ("trap", [-0.1, 0.0, 22.0, 48.0, 1.0], [-0.1, 0.0, 18.0, 42.0, 0.99]),
        "SREDNIO": ("tri", [28.0, 55.0, 82.0, 1.0], [32.0, 55.0, 78.0, 0.99]),
        "DUZO": ("trap", [62.0, 82.0, 100.0, 101.0, 1.0], [68.0, 86.0, 100.0, 101.0, 0.99]),
    },
}


def zbuduj_zbiory_pyit2fls():
    """Tworzy słowniki obiektów T1FS i IT2FS dla wizualizacji i testów zgodności."""
    uniwersa = {
        "dystans": DYSTANS_UNIWERSUM,
        "predkosc": PREDKOSC_UNIWERSUM,
        "hp": HP_UNIWERSUM,
    }
    zbiory_t1 = {zm: {} for zm in uniwersa}
    zbiory_t2 = {zm: {} for zm in uniwersa}

    for zm, u in uniwersa.items():
        for nazwa, (typ, params) in PARAMETRY_T1[zm].items():
            fn = trapezoid_mf if typ == "trap" else tri_mf
            zbiory_t1[zm][nazwa] = T1FS(u, fn, params)
        for nazwa, (typ, umf, lmf) in PARAMETRY_T2[zm].items():
            fn = trapezoid_mf if typ == "trap" else tri_mf
            zbiory_t2[zm][nazwa] = IT2FS(u, fn, umf, fn, lmf)

    return zbiory_t1, zbiory_t2


def oblicz_trapez(x, params):
    a, b, c, d, h = params
    if x <= a or x >= d:
        return 0.0
    if b <= x <= c:
        return h
    if a < x < b:
        return h * (x - a) / (b - a)
    return h * (d - x) / (d - c)


def oblicz_trojkat(x, params):
    a, b, c, h = params
    if x <= a or x >= c:
        return 0.0
    if x == b:
        return h
    if a < x < b:
        return h * (x - a) / (b - a)
    return h * (c - x) / (c - b)


def oblicz_przynaleznosc(x, typ, params):
    if typ == "trap":
        return oblicz_trapez(x, params)
    return oblicz_trojkat(x, params)


# Funkcje konkluzji TSK pierwszego rzędu (skala priorytetu 0-100)
def f_krytyczny(d, v, hp):
    return 95.0 - 0.10 * d + 1.5 * v - 0.10 * hp


def f_wysoki(d, v, hp):
    return 75.0 - 0.08 * d + 1.2 * v - 0.15 * hp


def f_sredni(d, v, hp):
    return 50.0 - 0.05 * d + 0.8 * v - 0.15 * hp


def f_niski(d, v, hp):
    return 25.0 - 0.03 * d + 0.5 * v - 0.10 * hp


# Pełna baza 27 reguł TSK (eliminuje martwe strefy)
REGULY_TSK = [
    ("BARDZO_BLISKO", "SZYBKI", "MALO", f_krytyczny),
    ("BARDZO_BLISKO", "SZYBKI", "SREDNIO", f_krytyczny),
    ("BARDZO_BLISKO", "SZYBKI", "DUZO", f_krytyczny),
    ("BARDZO_BLISKO", "SREDNI", "MALO", f_krytyczny),
    ("BARDZO_BLISKO", "SREDNI", "SREDNIO", f_krytyczny),
    ("BARDZO_BLISKO", "SREDNI", "DUZO", f_wysoki),
    ("BARDZO_BLISKO", "WOLNY", "MALO", f_krytyczny),
    ("BARDZO_BLISKO", "WOLNY", "SREDNIO", f_wysoki),
    ("BARDZO_BLISKO", "WOLNY", "DUZO", f_wysoki),
    ("SREDNIO", "SZYBKI", "MALO", f_krytyczny),
    ("SREDNIO", "SZYBKI", "SREDNIO", f_wysoki),
    ("SREDNIO", "SZYBKI", "DUZO", f_wysoki),
    ("SREDNIO", "SREDNI", "MALO", f_wysoki),
    ("SREDNIO", "SREDNI", "SREDNIO", f_sredni),
    ("SREDNIO", "SREDNI", "DUZO", f_sredni),
    ("SREDNIO", "WOLNY", "MALO", f_wysoki),
    ("SREDNIO", "WOLNY", "SREDNIO", f_sredni),
    ("SREDNIO", "WOLNY", "DUZO", f_niski),
    ("DALEKO", "SZYBKI", "MALO", f_wysoki),
    ("DALEKO", "SZYBKI", "SREDNIO", f_sredni),
    ("DALEKO", "SZYBKI", "DUZO", f_sredni),
    ("DALEKO", "SREDNI", "MALO", f_sredni),
    ("DALEKO", "SREDNI", "SREDNIO", f_niski),
    ("DALEKO", "SREDNI", "DUZO", f_niski),
    ("DALEKO", "WOLNY", "MALO", f_sredni),
    ("DALEKO", "WOLNY", "SREDNIO", f_niski),
    ("DALEKO", "WOLNY", "DUZO", f_niski),
]
