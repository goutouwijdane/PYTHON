quantité=int(input("veuillez saisir la qu antité achetée :"))
prix=int(input("veuillez saisir le prix u nitaire :"))
pt=prix*quantité
pf = pt -(pt*0.15)
print("le prix totale avant réduction :", pt)
print("le montant de la réduction :",pt*0.15)
print("le prix finale à payer :",pf)