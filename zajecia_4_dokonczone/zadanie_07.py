n = int(input())
lista = []
lista_dwa = []
for i in range (1, n + 1):
    liczba = int(input())
    lista.append(liczba)
a = int(input())

for indeks in range(len(lista)):
    if lista[indeks] == a:
        lista_dwa.append(indeks)

if len(lista_dwa) > 0:
    for indeks in lista_dwa:
        print("indeks: ", indeks)
else:
        print("Nie znaleziono")

