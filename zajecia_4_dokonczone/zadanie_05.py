n = int(input())
lista = []
for i in range (1, n + 1):
    i = int(input())
    lista.append(i)
maksimum = lista[0]
for liczba in lista:
  if liczba > maksimum:
    maksimum = liczba
print("Największa: ",maksimum)