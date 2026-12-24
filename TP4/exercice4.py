ch = input("Donner la chaine principale : ")
mot = input("Donner le motif : ")

trouve = False

for i in range(len(ch) - len(mot) + 1):

    j = 0

    while j < len(mot) and ch[i + j] == mot[j]:
        j = j + 1

    if j == len(mot):
        trouve = True
        print("Mot trouve a la position", i)

if trouve == False:
    print("Mot non trouve")