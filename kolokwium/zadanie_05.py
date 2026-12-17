n = int(input())
wyniki = []
ilosc = []
powyzej = []
suma = 0
for i in range(1, n + 1):
    while len(ilosc) < n:
        i = int(input())
        if 0 <= i <= 100:
            wyniki.append(i)
            ilosc.append(i)
        else:
            print("Niepoprawny wynik")

p = int(input())

for wynik in wyniki:
    if wynik >= p:
        suma = suma + wynik
        powyzej.append(wynik)

print("Wyniki: ", wyniki)
print("Co najmniej próg: ", len(powyzej))
print("Suma wyników: ", suma)

