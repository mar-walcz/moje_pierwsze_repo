n = int(input())
lista = []
lista_dwa = []
for i in range (1, n + 1):
    i = int(input())
    lista.append(i)
for u in lista:
    if u > 0:
        lista_dwa.append(u)
    else:
        None
print("Dodatnie: ", lista_dwa)
print("Liczba dodatnich: ", len(lista_dwa))