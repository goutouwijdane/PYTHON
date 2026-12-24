phrase = input("Entrer une phrase : ")
print(phrase.upper())
print(phrase.lower())
print("Nombre de caracteres :", len(phrase))
mots = phrase.split()
print("Nombre de mots :", len(mots))
voyelles = "aeiouyàâäéèêëîïôöùûüÿ"
nombre = 0
for caractere in phrase.lower():
    if caractere in voyelles:
        nombre += 1
print("Nombre de voyelles :", nombre)
for mot in mots:
    print(mot)
if mots:
    plus_long = max(mots, key=len)
    print("Le mot le plus long :", plus_long)
else:
    print("Aucun mot.")