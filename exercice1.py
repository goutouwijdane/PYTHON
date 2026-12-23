l=[36.8,37.1,37.5,38.2,37.9,37.4]
print(l)
print(l[0])
print(l[-1])
print(l[2])
l.append(37.2) 
l[1]=37.0
l.remove(38.2)
print((len(l)))
print(sum(l)/len(l))
print("max est ",max(l))
print("min est ",min(l))
for i in range(len(l)):
    if l[i]>37.5:
        print(l[i])
