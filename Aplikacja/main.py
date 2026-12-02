import argparse
import os
import sys

# Zapewnienie poprawnego importu niezależnie od katalogu roboczego uruchomienia
KATALOG_APLIKACJI = os.path.dirname(os.path.abspath(__file__))
if KATALOG_APLIKACJI not in sys.path:
    sys.path.insert(0, KATALOG_APLIKACJI)

from silnik import uruchom_symulacje


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inteligentny System Ostrzału (Tower Defense AI)")
    parser.add_argument("--tryb", choices=("tsk2", "tsk1", "closest", "manual"), default="tsk2")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--frames", type=int, default=None)
    parser.add_argument("--shot", type=str, default=None)
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--fullscreen", action="store_true")
    parser.add_argument("--bez-limitu", action="store_true")
    args = parser.parse_args(argv)

    wynik = uruchom_symulacje(
        tryb_bota=args.tryb,
        seed=args.seed,
        tryb_graficzny=not args.headless,
        max_klatek=args.frames,
        zrzut_sciezka=args.shot,
        start_debug=args.debug,
        pelny_ekran=args.fullscreen,
        bez_limitu_fal=args.bez_limitu,
    )
    print(wynik)


if __name__ == "__main__":
    main()
