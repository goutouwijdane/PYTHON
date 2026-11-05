c=""
ch=input("taper une chaine :")
for i in ch:
    c=i+c
if ch==c:
    print(ch," est un palindrome")
else:
     print(ch," n'est pas un palindrome")