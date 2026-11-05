S=0
N=int(input("taper un nombre entier :"))
while N<=0:
    N=int(input("taper un nombre entier :"))
for i in range(1,N+1):
    S=(1/i)+S 
print("S=",S)