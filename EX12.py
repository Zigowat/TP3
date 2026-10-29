n = int(input("n= "))
s=0
for i in range(2,n+1):
    r=n%i
    if r ==0:
        s+=1
if s==1:
     print('le nombre est premier')
else:
       print("le nombre n' est pas premier")