from .zbiory_i_reguly import PARAMETRY_T1, REGULY_TSK, oblicz_przynaleznosc


def oblicz_priorytet_tsk1(dystans, predkosc, hp_procent):
    d = max(0.0, min(650.0, float(dystans)))
    v = max(0.0, min(10.0, float(predkosc)))
    hp = max(0.0, min(100.0, float(hp_procent)))

    mu_d = {k: oblicz_przynaleznosc(d, t, p) for k, (t, p) in PARAMETRY_T1["dystans"].items()}
    mu_v = {k: oblicz_przynaleznosc(v, t, p) for k, (t, p) in PARAMETRY_T1["predkosc"].items()}
    mu_h = {k: oblicz_przynaleznosc(hp, t, p) for k, (t, p) in PARAMETRY_T1["hp"].items()}

    licznik = 0.0
    mianownik = 0.0
    for stan_d, stan_v, stan_h, funkcja_wyjscia in REGULY_TSK:
        waga = min(mu_d[stan_d], mu_v[stan_v], mu_h[stan_h])
        if waga <= 0.0:
            continue
        licznik += waga * funkcja_wyjscia(d, v, hp)
        mianownik += waga

    if mianownik <= 0.0:
        return 0.0
    return max(0.0, min(100.0, licznik / mianownik))


def wybierz_cel_tsk_typ1(lista_wrogow):
    if not lista_wrogow:
        return None
    for wrog in lista_wrogow:
        wrog.priorytet = oblicz_priorytet_tsk1(wrog.dystans, wrog.predkosc, wrog.hp_procent)
    return max(lista_wrogow, key=lambda w: w.priorytet)
