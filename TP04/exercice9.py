ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"] 
E=set(ID)
print(E)
print(len(E))
if len(E)<len(ID) :
    print("ID a plus d'element que E")
else:
    print("E a plus d'element que ID")

for i in E:
    if ID.count(i)>1:
        print(i)