n = 0
suma = 0
lista = []
while n != -2:
    suma = suma + n
    n = int(input())
    lista.append(n)
lczwar = len(lista) - 1
print("Suma: ", suma)
print("Liczba wartości: ", lczwar)