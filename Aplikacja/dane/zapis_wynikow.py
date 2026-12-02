from pathlib import Path
import pandas as pd

DOMYSLNA_SCIEZKA_CSV = Path(__file__).resolve().parent / "wyniki_testow.csv"


def zapisz_wyniki_csv(lista_wynikow, sciezka=DOMYSLNA_SCIEZKA_CSV):
    cel = Path(sciezka)
    cel.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(lista_wynikow)
    df.to_csv(cel, index=False, encoding="utf-8")
    return cel


def wczytaj_wyniki_csv(sciezka=DOMYSLNA_SCIEZKA_CSV):
    return pd.read_csv(Path(sciezka), encoding="utf-8")
