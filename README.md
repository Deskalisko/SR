# Inteligentny System Ostrzału (Tower Defense AI)

**Autorzy:**

- Dominik Kuraś
- Nikolas Kida
- Kamil Kopczyk

**Przedmiot:** Systemy Rozmyte (SR)

---

## 1. Opis projektu

Projekt stanowi grę typu **Tower Defense** w 2D, w której priorytet wyboru celów przez wieżyczkę obronną jest wyznaczany przez **przedziałowy sterownik rozmyty TSK pierwszego rzędu (Typ 2)**.

- **Wejścia sterownika:** odległość od bazy (z szumem radaru modelowanym przez zbiór przedziałowy `IT2FS`), prędkość wroga, procent zdrowia (`hp_procent`).
- **Wyjście sterownika:** priorytet celu w skali $0$–$100$ (średnia ważona z funkcji liniowych konkluzji po redukcji typu metodą Nie-Tana).

---

## 2. Wymagania wstępne

- **Python 3.13+/3.14**
- Biblioteki: `pygame`, `pyit2fls`, `numpy`, `pandas`, `matplotlib`

Instalacja zależności:

```powershell
pip install -r ..\requirements.txt
pip install pygame
```

---

## 3. Planowana struktura projektu

- `ustawienia.py` — parametry planszy, wieżyczki, jednostek (Scout, Grunt, Tank) i szumu radaru.
- `gra.py` — silnik gry (`Baza`, `Wiezyczka`, `Wrog`, `Pocisk`), generator fal i tryb graficzny/bezgraficzny.
- `sterownik_rozmyty.py` — definicje zbiorów `IT2FS`/`T1FS`, 4 funkcje liniowe konkluzji, 27 reguł TSK oraz generator wykresów.
- `testy.py` — bot referencyjny (najbliższy cel), 30 symulacji porównawczych (bot ostry, TSK Typ 1, TSK Typ 2) i zapis do `wyniki_testow.csv`.

---

## 4. Sterowanie w trybie graficznym

- `SPACJA` — pauza i wznowienie gry
- `B` — przełączenie algorytmu celowania (bot rozmyty / bot klasyczny)
- `D` — włączenie/wyłączenie nakładki debugującej (priorytety i linia celowania)
- `1`, `2`, `3` — zmiana tempa symulacji ($\times 1$, $\times 2$, $\times 3$)
- `R` — restart rozgrywki z tym samym ziarnem losowości (`seed`)
- `M` — tryb ręcznego celowania myszą (strzał LPM)
