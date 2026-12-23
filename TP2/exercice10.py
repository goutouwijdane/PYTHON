lettre=input("entre une lettre de l'alpha bet :" )
lettre= lettre.lower()
voyelles="aeiouy"
if lettre in voyelles :
    print("la lettre", lettre, "est une voy elle.")
else:
    print("la lettre", lettre, "est une con sonne.")