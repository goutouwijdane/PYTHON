n=input("taper un entier  :")
s=0
for c in n:
    p=1
    for i in range(1,int(c)+1):
        p=p*i
    s=s+int(p)
if s==int(n):
    print("c'est un nombre fort")
else:
    print("n'est pas un nombre fort")