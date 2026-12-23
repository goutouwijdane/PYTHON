constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}
print(constantes)
print(constantes["temperature"])
constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = float(
    input("Donner la pression arterielle : ")
)
for cle, valeur in constantes.items():
    print(cle, ":", valeur)
moyenne = sum(constantes.values()) / len(constantes)

print("La moyenne est :", moyenne)
liste = list(constantes.keys())

print(liste)