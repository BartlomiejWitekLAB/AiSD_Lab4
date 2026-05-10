def main():
    # Pobranie liczby graczy
    n = int(input("Podaj liczbę graczy: "))
    wyniki = []

    # Pobieranie wyników
    for i in range(n):
        wynik = int(input(f"Podaj wynik gracza {i + 1}: "))
        wyniki.append(wynik)

    # Implementacja algorytmu Bubble Sort
    for i in range(n):
        for j in range(0, n - i - 1):
            if wyniki[j] > wyniki[j + 1]:
                # Zamiana miejscami
                wyniki[j], wyniki[j + 1] = wyniki[j + 1], wyniki[j]

    # Wyświetlenie posortowanej listy
    print("\nPosortowane wyniki graczy (rosnąco):", wyniki)

    # Wypisanie najniższego i najwyższego wyniku
    if n > 0:
        print(f"Najniższy wynik: {wyniki[0]}")
        print(f"Najwyższy wynik: {wyniki[-1]}")
    else:
        print("Brak wyników do wyświetlenia.")

if __name__ == "__main__":
    main()