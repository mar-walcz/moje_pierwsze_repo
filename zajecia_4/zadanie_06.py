n = int(input())
lista = []
powyzej = []
suma = 0
for i in range(1, n + 1):
    i = int(input())
    if 0 <= i <= 100:
        lista.append(i)
        suma = suma + i
        if i >= 50:
            powyzej.append(i)
        else:
            None
    else:
        n = n + 1
        print("Niepoprawny wynik")
srednia = suma / len(lista)
print("Wyniki:", lista)
print("Średnia: ", srednia)
print("Liczba zaliczeń: ", len(powyzej))