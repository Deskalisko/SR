import os
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

KATALOG_APLIKACJI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if KATALOG_APLIKACJI not in sys.path:
    sys.path.insert(0, KATALOG_APLIKACJI)

from logika_rozmyta.tsk_typ2 import oblicz_priorytet_tsk2
from logika_rozmyta.zbiory_i_reguly import (
    DYSTANS_UNIWERSUM,
    HP_UNIWERSUM,
    PREDKOSC_UNIWERSUM,
    zbuduj_zbiory_pyit2fls,
)


def zapisz_wykresy_sterownika(katalog_wyjsciowy):
    """Generuje wykresy zbiorów IT2FS oraz powierzchnię decyzyjną 3D TSK Typu 2."""
    cel = Path(katalog_wyjsciowy)
    cel.mkdir(parents=True, exist_ok=True)
    _, zbiory_t2 = zbuduj_zbiory_pyit2fls()

    konfiguracje = [
        ("dystans", DYSTANS_UNIWERSUM, "Odległość od bazy [px]", "mf_dystans"),
        ("predkosc", PREDKOSC_UNIWERSUM, "Prędkość wroga [jednostki]", "mf_predkosc"),
        ("hp", HP_UNIWERSUM, "Zdrowie wroga [%]", "mf_hp"),
    ]

    for zmienna, uniwersum, etykieta_x, nazwa_pliku in konfiguracje:
        fig, ax = plt.subplots(figsize=(8, 4.2))
        for nazwa_zbioru, zbior in zbiory_t2[zmienna].items():
            ax.plot(uniwersum, zbior.upper, linewidth=1.8, label=f"{nazwa_zbioru} (UMF)")
            ax.plot(uniwersum, zbior.lower, linestyle="--", linewidth=1.2, alpha=0.85, label=f"{nazwa_zbioru} (LMF)")
            ax.fill_between(uniwersum, zbior.lower, zbior.upper, alpha=0.18)
        ax.set_title(f"Przedziałowe zbiory rozmyte IT2FS: {zmienna}")
        ax.set_xlabel(etykieta_x)
        ax.set_ylabel("Przynależność")
        ax.set_ylim(-0.05, 1.08)
        ax.grid(True, alpha=0.3)
        ax.legend(loc="center right", fontsize=8, ncol=2)
        fig.tight_layout()
        fig.savefig(cel / f"{nazwa_pliku}.png", dpi=160)
        fig.savefig(cel / f"{nazwa_pliku}.eps")
        plt.close(fig)

    d_siatka = np.linspace(0.0, 650.0, 45)
    v_siatka = np.linspace(0.0, 10.0, 45)
    d_mesh, v_mesh = np.meshgrid(d_siatka, v_siatka)
    z_mesh = np.zeros_like(d_mesh)
    for i in range(d_mesh.shape[0]):
        for j in range(d_mesh.shape[1]):
            z_mesh[i, j] = oblicz_priorytet_tsk2(d_mesh[i, j], v_mesh[i, j], 50.0)

    fig = plt.figure(figsize=(8.5, 5.5))
    ax = fig.add_subplot(111, projection="3d")
    powierzchnia = ax.plot_surface(d_mesh, v_mesh, z_mesh, cmap="plasma", edgecolor="none", alpha=0.92)
    ax.set_title("Powierzchnia decyzyjna TSK Typu 2 (dla HP = 50%)")
    ax.set_xlabel("Dystans [px]")
    ax.set_ylabel("Prędkość")
    ax.set_zlabel("Priorytet [0-100]")
    fig.colorbar(powierzchnia, shrink=0.55, aspect=12, label="Priorytet")
    fig.tight_layout()
    fig.savefig(cel / "powierzchnia_tsk2.png", dpi=160)
    fig.savefig(cel / "powierzchnia_tsk2.eps")
    plt.close(fig)


if __name__ == "__main__":
    wyjscie = Path(__file__).resolve().parent.parent / "dane" / "wykresy"
    zapisz_wykresy_sterownika(wyjscie)
    print(f"Zapisano wykresy sterownika w: {wyjscie}")
