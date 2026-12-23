t=("P001","Ahmed",25,1.75,70.5)
print(t)
print(t[0])
print(t[1])
print(t[2])
print(t[3],t[4])
print(len(t))
for i in range(len(t)):
    if t[i]=="Ahmed":
        print("(existe dans la liste)")
t[2]=34
