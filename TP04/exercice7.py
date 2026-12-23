a=(72,75,78,80)
b=(74,76,79,82)
print(a==b)
c=a+b
print(a)
print(b)
d=(sum(a)/len(a))
print(d)
e=(sum(b)/len(b))
print(e)
if d>e:
    print("moyenne de a et superieur à b")
else:
    print("moyenne de b et superieur à a")