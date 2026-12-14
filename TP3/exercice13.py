chaine = input("Entrez une chaîne : ")
resultat = ""
for caractere in chaine:
   if caractere not in resultat:
     resultat += caractere
print(resultat)