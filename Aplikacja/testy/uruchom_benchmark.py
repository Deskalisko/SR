import os
import sys

KATALOG_APLIKACJI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KATALOG_APLIKACJI not in sys.path:
    sys.path.insert(0, KATALOG_APLIKACJI)

from dane import zapisz_wyniki_csv
from silnik import uruchom_symulacje


def wykonaj_benchmark(liczba_seedow=30):
    tryby = ("closest", "tsk1", "tsk2")
    wszystkie_wyniki = []

    for tryb in tryby:
        for seed in range(1, liczba_seedow + 1):
            wynik = uruchom_symulacje(tryb_bota=tryb, seed=seed, tryb_graficzny=False)
            wszystkie_wyniki.append(wynik)

    sciezka_csv = zapisz_wyniki_csv(wszystkie_wyniki)
    print(f"Zapisano wyniki ({len(wszystkie_wyniki)} symulacji) do: {sciezka_csv}\n")

    for tryb in tryby:
        podzbior = [w for w in wszystkie_wyniki if w["tryb_bota"] == tryb]
        sr_czas = sum(w["czas_s"] for w in podzbior) / len(podzbior)
        sr_fala = sum(w["osiagnieta_fala"] for w in podzbior) / len(podzbior)
        sr_hp = sum(w["pozostale_hp"] for w in podzbior) / len(podzbior)
        sr_zabici = sum(w["pokonani_wrogowie"] for w in podzbior) / len(podzbior)
        sr_przel = sum(w["przelaczenia_celu"] for w in podzbior) / len(podzbior)
        wygrane = sum(1 for w in podzbior if w["wygrana"])
        print(
            f"{tryb:8s} | Wygrane: {wygrane:2d}/{liczba_seedow} | "
            f"Śr. fala: {sr_fala:4.2f} | Śr. czas: {sr_czas:5.1f} s | "
            f"Śr. HP: {sr_hp:5.1f} | Śr. zabici: {sr_zabici:5.1f} | Śr. przełączenia: {sr_przel:5.1f}"
        )

    return sciezka_csv


if __name__ == "__main__":
    wykonaj_benchmark()
