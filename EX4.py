n=int(input("donnez moi un nombre: "))
s=0
for i in range(1, n):
 if n%i==0:
  s=s+i
if s==n:
 print(f"le nombre {n} est parfait")
else:
 print(f"le nombre {n} n'est pas parfait")
