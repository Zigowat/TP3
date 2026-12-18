n = input("donnez moi votre nombre: ")
s=0
for i in n :
    i=int(i)
    p=1
    for i in range(1,i+1):
        p = p*i
    s=s+p
if s==n:
    print("le nombre est 'strong number'")
else:
    print("le nombre n'est pas un 'strong number'")
print(s)
