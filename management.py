from data import equipements
def add_equipement(equipement):
    for i in equipements:
        if i["equipment_id"]==equipement["equipment_id"]:
            print("impossible d'ajoute ce equipement")
            return
    equipement.append(equipement)
    print("l'equipement est ajoute")

def existe(equipement_id):
    for i in range(len(equipements)):
        if equipements[i]["equipement_id"]==equipement_id:
            return i
    return -1

def delete_equipement(equipement_id): 
    v=existe(equipement_id)
    if v==-1:
        print("l'equipement n'existe pas")
    else:
        equipements.pop(v)
        print("l'equipement est supprime")

def updat_equipement_quantity(equipement_id,change):
    v=existe(equipement_id)
    if v==-1:
        print("l'equipement n'existe pas")
    else:
        u=equipements[v]["quantity"]+change
        if u<0:
            print("impossible le nombre disponible est negatif")
        else:
            equipements[v]["quantity"]=u
            print("le nombre d'equipement est modifie")
            
def load_equipements():
    try:
        with open("equipements.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        if len(lines) > 0:
            equipements.clear()

            for line in lines:
                data = line.strip().split(",")

                if len(data) == 6:
                    equipement = {
                        "equipment_id": data[0],
                        "name": data[1],
                        "category": data[2],
                        "quantity": int(data[3]),
                        "condition": data[4],
                        "last_check": data[5]
                    }

                    equipements.append(equipement)

    except FileNotFoundError:
        print("Le fichier n'existe pas encore.")