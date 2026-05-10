def selection_sort(wagi):
    n = len(wagi)
    liczba_porownan = 0

    print(f"Stan początkowy: {wagi}")

    for i in range(n - 1):
        # Zakładamy, że najmniejszy element to ten na aktualnej pozycji 'i'
        indeks_min = i

        # Szukamy mniejszego elementu w reszcie nieposortowanej listy
        for j in range(i + 1, n):
            liczba_porownan += 1
            if wagi[j] < wagi[indeks_min]:
                indeks_min = j

        # Jeśli znaleziono mniejszy element, zamieniamy go z elementem na pozycji 'i'
        if indeks_min != i:
            wagi[i], wagi[indeks_min] = wagi[indeks_min], wagi[i]

        print(f"Stan po iteracji {i + 1}: {wagi}")

    print(f"\nŁączna liczba wykonanych porównań: {liczba_porownan}")
    return wagi


# Dane wejściowe
wagi_paczek = [18, 5, 12, 3, 9]

# Uruchomienie
selection_sort(wagi_paczek)