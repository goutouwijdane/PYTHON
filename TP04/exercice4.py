A=[36.8,37.2,37.0,36.9]
B=[37.1,38.0,37.5,37.3]
C=A+B
print("max est ",max(C))
print("min est ",min(C))
for i in range(len(C)):
    if C[i]>37.5:
        print(C[i])
l=sorted(C)
print(l)
