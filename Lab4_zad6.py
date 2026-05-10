def wyszukiwanie_liniowe(lista, szukana_wartosc):
    for i in range(len(lista)):
        if lista[i] == szukana_wartosc:
            return i  # Zwraca indeks pierwszego wystąpienia

    return -1  # Zwraca -1, jeśli pętla się zakończy i nie znajdzie wartości


# Testowanie przykładów:
print(wyszukiwanie_liniowe([4, 7, 2, 9, 5], 9))  # Wypisze: 3
print(wyszukiwanie_liniowe([10, 20, 30, 40], 25))  # Wypisze: -1