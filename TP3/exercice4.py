nb=int(input("taper un entier :"))
s=0
for i in range(1,(nb//2) ,1) :
    if (nb%i)==0 :
        s=s+i
if s==nb:
    print(nb,"est un nmobre parfait")
else:
    print(nb,"n'est pas un nombre parfait")