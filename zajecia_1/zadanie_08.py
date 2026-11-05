imie = input()
a = int(input())
b = int(input())
print("Student: ", imie)
suma = a + b
if suma >= 15 and a>=5 and b>=5:
    print("Suma: ", suma)
    print("Status: Zaliczone")
else: 
    print("Suma: ", suma)
    print("Status: Niezaliczone")
