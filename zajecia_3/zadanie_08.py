n = int(input())
poprawne = 0
for X in range(1, n + 1):
    liczba_prób = 0
    print("Podaj kwadrat liczby", X)
    n = int(input())
    kwadrat = X * X
    while liczba_prób <= 2:
        if n == kwadrat:
            print("Poprawna odpowiedź")
            poprawne = poprawne + 1
            break
        else:
            liczba_prób = liczba_prób + 1
            print("Błędna odpowiedź")
            n = int(input())
print("Poprawne rozwiązanie:", poprawne)