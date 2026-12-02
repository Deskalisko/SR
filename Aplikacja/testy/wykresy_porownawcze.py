import os
import sys
from pathlib import Path
import matplotlib.pyplot as plt

KATALOG_APLIKACJI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KATALOG_APLIKACJI not in sys.path:
    sys.path.insert(0, KATALOG_APLIKACJI)

from dane import DOMYSLNA_SCIEZKA_CSV, wczytaj_wyniki_csv


def generuj_wykresy_porownawcze(sciezka_csv=DOMYSLNA_SCIEZKA_CSV, katalog_wyjsciowy=None):
    df = wczytaj_wyniki_csv(sciezka_csv)
    if katalog_wyjsciowy is None:
        katalog_wyjsciowy = Path(sciezka_csv).parent / "wykresy"
    cel = Path(katalog_wyjsciowy)
    cel.mkdir(parents=True, exist_ok=True)

    kolejnosc = ["closest", "tsk1", "tsk2"]
    etykiety = ["Bot klasyczny\n(najbliższy)", "Sterownik TSK\nTyp 1", "Sterownik TSK\nTyp 2 (Nie-Tan)"]
    kolory = ["#6c7a89", "#3b82f6", "#10b981"]

    metryki = [
        ("czas_s", "Średni czas przetrwania [s]", "czas_przetrwania"),
        ("pokonani_wrogowie", "Średnia liczba pokonanych wrogów", "pokonani_wrogowie"),
        ("przelaczenia_celu", "Średnia liczba przełączeń celu", "przelaczenia_celu"),
    ]

    fig, osie = plt.subplots(1, 3, figsize=(13.5, 4.6))
    for ax, (kolumna, tytul, _) in zip(osie, metryki):
        srednie = [df[df["tryb_bota"] == t][kolumna].mean() for t in kolejnosc]
        odchylenia = [df[df["tryb_bota"] == t][kolumna].std() for t in kolejnosc]
        slupki = ax.bar(etykiety, srednie, yerr=odchylenia, capsize=5, color=kolory, alpha=0.9, edgecolor="#1f2937")
        maks_y = max(val + err for val, err in zip(srednie, odchylenia))
        ax.set_ylim(0.0, maks_y * 1.18)
        ax.set_title(tytul, fontsize=10)
        ax.grid(axis="y", alpha=0.3)
        for slupek, val, err in zip(slupki, srednie, odchylenia):
            ax.text(
                slupek.get_x() + slupek.get_width() / 2.0,
                val + err + maks_y * 0.025,
                f"{val:.1f}",
                ha="center",
                va="bottom",
                fontsize=9,
                fontweight="bold",
            )

    fig.suptitle("Porównanie strategii celowania (30 symulacji, szum radaru ±25 px)", fontsize=12)
    fig.tight_layout()
    fig.savefig(cel / "porownanie_botow.png", dpi=160)
    fig.savefig(cel / "porownanie_botow.eps")
    plt.close(fig)
    return cel / "porownanie_botow.png"


if __name__ == "__main__":
    wykres = generuj_wykresy_porownawcze()
    print(f"Zapisano wykres porównawczy: {wykres}")
