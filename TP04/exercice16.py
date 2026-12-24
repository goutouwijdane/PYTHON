rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print(rapport)
print("Nombre de caracteres :", len(rapport))
print("Nombre ECG :", rapport.count("ECG"))
print("Normal" in rapport)
nouveau_rapport = rapport.replace("Normal", "A vérifier")
print(nouveau_rapport)
lignes = rapport.splitlines()
print(lignes)