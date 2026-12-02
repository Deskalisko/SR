from .zbiory_i_reguly import PARAMETRY_T2, REGULY_TSK, oblicz_przynaleznosc


def oblicz_priorytet_tsk2(dystans, predkosc, hp_procent):
    """Wylicza priorytet przedziałowym TSK Typu 2 z redukcją metodą Nie-Tana."""
    d = max(0.0, min(650.0, float(dystans)))
    v = max(0.0, min(10.0, float(predkosc)))
    hp = max(0.0, min(100.0, float(hp_procent)))

    mu_d = {
        k: (oblicz_przynaleznosc(d, t, lmf), oblicz_przynaleznosc(d, t, umf))
        for k, (t, umf, lmf) in PARAMETRY_T2["dystans"].items()
    }
    mu_v = {
        k: (oblicz_przynaleznosc(v, t, lmf), oblicz_przynaleznosc(v, t, umf))
        for k, (t, umf, lmf) in PARAMETRY_T2["predkosc"].items()
    }
    mu_h = {
        k: (oblicz_przynaleznosc(hp, t, lmf), oblicz_przynaleznosc(hp, t, umf))
        for k, (t, umf, lmf) in PARAMETRY_T2["hp"].items()
    }

    licznik_dol = 0.0
    mianownik_dol = 0.0
    licznik_gora = 0.0
    mianownik_gora = 0.0

    for stan_d, stan_v, stan_h, funkcja_wyjscia in REGULY_TSK:
        waga_gora = min(mu_d[stan_d][1], mu_v[stan_v][1], mu_h[stan_h][1])
        if waga_gora <= 0.0:
            continue
        waga_dol = min(mu_d[stan_d][0], mu_v[stan_v][0], mu_h[stan_h][0])
        wyjscie = funkcja_wyjscia(d, v, hp)

        licznik_dol += waga_dol * wyjscie
        mianownik_dol += waga_dol
        licznik_gora += waga_gora * wyjscie
        mianownik_gora += waga_gora

    if mianownik_gora <= 0.0:
        return 0.0

    y_gora = licznik_gora / mianownik_gora
    y_dol = (licznik_dol / mianownik_dol) if mianownik_dol > 0.0 else y_gora
    return max(0.0, min(100.0, 0.5 * (y_dol + y_gora)))


def wybierz_cel_tsk_typ2(lista_wrogow):
    if not lista_wrogow:
        return None
    for wrog in lista_wrogow:
        wrog.priorytet = oblicz_priorytet_tsk2(wrog.dystans, wrog.predkosc, wrog.hp_procent)
    return max(lista_wrogow, key=lambda w: w.priorytet)
