ch=input("donnez moi le mots: ")
v=""
for i in ch:
    v=i+v
if v==ch:
  print(v,"est un palindrome") 
else:
     print(v,"n'est pas un palindrome") 
