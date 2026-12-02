def wybierz_cel_najblizszy(lista_wrogow):
    """Algorytm referencyjny wskazujący wroga o najmniejszym dystansie."""
    if not lista_wrogow:
        return None
    for wrog in lista_wrogow:
        wrog.priorytet = max(0.0, min(100.0, 100.0 * (1.0 - wrog.dystans / 650.0)))
    return min(lista_wrogow, key=lambda w: w.dystans)
