n = int(input())
wynik = 0
suma = 0
for wynik in range (1, n + 1):
    wynik = int(input())
    if 0<= wynik <= 100:
        suma = suma + wynik
    else:
        print("Niepoprawny wynik")
print("Suma: ", suma)

