h=["ECG","IRM","Scanner","échographe","Moniteur multiparamétrique"]
print(h)
h.append("Défibrillateur")
h.remove("Scanner")
for i in range(len(h)):
    if h[i]=="ECG":
        print("(existe dans la liste)")
for i in h:
    if len(i)>8:
        print(i)
print(len(h))
v=h.copy()
print(v)
print(h)