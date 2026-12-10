def dodatnie(dodatnia):
        for liczba in lista:
            if liczba > 0:
                dodatnia.append(liczba)
        return lista and dodatnia
lista = []
dodatnia = []

n = int(input())
for i in range(1, n + 1):
    liczba = int(input())
    lista.append(liczba)
    
print("Orygnalna: ", lista)
print("Dodatnie: ", dodatnie(dodatnia))