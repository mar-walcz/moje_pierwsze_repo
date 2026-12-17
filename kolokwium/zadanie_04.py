n = int(input())
liczby = []
wystap = []
for i in range(1, n + 1):
    i = int(input())
    liczby.append(i)
    max = i

for liczba in liczby:
    if liczba > max:
        max = liczba

for indeks in range(len(liczby)):
    if liczby[indeks] == max:
        wystap.append(indeks)

print("Największa: ", max)
print("Indeks: ", wystap[-1])