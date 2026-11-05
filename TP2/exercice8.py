a=int(input("taper le premier nombre :"))
b=int(input(" taper la deuxieme nombre :"))
if a>b:
    b=int(input("taper la troisieme nombre :"))
    if a>b:
        b=int(input("taper la quatrieme nombre :"))
        if a>b:
            print(a ,"est le plus grand nombre")
        else:
            print(b,"est le plus grand nombre")
    else:
        a=int(input("taper le quatrieme nombre :"))
        if a>b:
            print(a ,"est le plus grand nombre")
        else :
            print(b,"est le plus grand nombre")
else:
    a=int(input("taper la troisieme nombre :"))
    if a>b:
        b=int(input("taper la quatrieme nombre :"))
        if a>b:
            print(a ,"est le plus grand nombre")
        else:
            print(b,"est le plus grand nombre")
    else:
        a=int(input("taper le quatrieme nombre :"))
        if a>b:
            print(a ,"est le plus grand nombre")
        else :
            print(b,"est le plus grand nombre")