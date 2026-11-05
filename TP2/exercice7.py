x=input("taper votre nom :")
a=int(input("taper votre age :"))
y=input("taper votre nom :")
b=int(input("taper votre age :"))
z=input("taper votre nom :")
c=int(input("taper votre age :"))
if a>b :
    if a>c:
        print(x,"est la personne la plus agee")
    else:
        print(z,"est la personne la plus agee")
elif b>c:
    print(y,"est la personne la plus agee")
else:
    print(z,"est la personne la plus agee")