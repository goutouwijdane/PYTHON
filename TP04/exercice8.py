A = ["P001", "P002", "P003", "P004", "P005"]
B = ["P003", "P004", "P006", "P007"]
print(A[0])
print(A[1])
print(A[2])
print(A[3])
print(A[4])
print(B[0])
print(B[1])
print(B[2])
print(B[3])
A = {"P001", "P002", "P003", "P004", "P005"} 
B = {"P003", "P004", "P006", "P007"} 
A.intersection(B)
print("les patients suivis par les deux services :",A)
A.difference(B)
print("les patients suivis uniquement par le service A :",A)
B.difference(A)
print("les patients suivis uniquement par le service A :",B)
A.union(B)
print("tous les patients suivis par au moins un des deux services :",A )
print("Calculer le nombre total de patients distincts. ")