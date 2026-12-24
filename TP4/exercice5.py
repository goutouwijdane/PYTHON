n = int(input("Donner un nombre : "))

temp = n
s = 0
nb = len(str(n))

while temp > 0:
    chiffre = temp % 10
    s = s + chiffre ** nb
    temp = temp // 10

if s == n:
    print("Nombre Armstrong")
else:
    print("Nombre non Armstrong")