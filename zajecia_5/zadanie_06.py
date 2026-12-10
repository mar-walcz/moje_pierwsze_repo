n = int(input())
liczby = 0
def suma_liczb(liczby):
    for i in range(1, n + 1):
        liczba = int(input())
        liczby = liczby + liczba
    return liczby
print(suma_liczb(liczby))
