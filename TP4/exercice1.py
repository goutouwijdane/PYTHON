X=int(input("taper un nombre :"))
for n in range(1,X+1):
    s=0
    for i in range(1,(n//2)+1):
        if n%i==0:
            s=s+i
    if n==s:
        print(n)
