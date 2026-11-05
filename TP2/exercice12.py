a=float(input("taper a :"))
b=float(input("taper b :"))
c=float(input("taper c :"))
if a==0 :
    if b==0 :
        if c==0 :
            print("R")
        else :
            print("l'ensemble vide ")
    else : 
        print(-c/b,"est la solution de l'equation ")
else :
    D=b*b -4*a*c
    if D>0 :
        print("les solutions sont : x1=",(-b-D**0.5)/2*a,"x2=",(-b+D**0.5)/2*a)
    elif D==0:
        print("la solution de l'equation est : x=",-b/2*a)
    else :
        print("l'ensemnle vide ")