l=[72,75,80,78,85,90,76,82]
print(l)
l.append(88)
l.sort()
l.sort(reverse=True)
l.count(80)
for i in range(len(l)):
    if l[i]==90:
        print("la fréquence 90 existe dans la liste")
t=l.copy()
for i in range(len(l)):
    if l[i]>=80:
        t.append(l[i])
sum(l)/len(l)