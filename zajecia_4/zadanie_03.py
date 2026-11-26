n = int(input())
lista = []
suma = 0
for i in range(1, n + 1):
    i = int(input())
    lista.append(i)
for u in lista:
    suma = suma + u
print("Suma: ", suma)
srednia = suma / len(lista)
print("Średnia: ", srednia)