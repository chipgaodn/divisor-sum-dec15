from os import listdir
from math import gcd,prod
s=bytearray([1])*30001
s[:2]=b'\0\0'
for i in range(2,174):
 if s[i]:s[i*i::i]=bytes(len(s[i*i::i]))
P=[i for i in range(30001) if s[i]]
G=prod(P)
def prime(n):
 d=n-1;r=0
 while~d&1:d//=2;r+=1
 for a in P[:12]:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(r-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n,c=1):
 y=2;g=q=r=1
 while g<2:
  x=y
  for _ in range(r):y=(y*y+c)%n
  k=0
  while k<r and g<2:
   z=y
   for _ in range(min(256,r-k)):
    y=(y*y+c)%n;q=q*(x-y)%n
   g=gcd(q,n);k+=256
  r*=2
 if g==n:
  g=1
  while g<2:
   z=(z*z+c)%n;g=gcd(x-z,n)
  if g==n:return rho(n,c+1)
 return g
def sigma(n):
 t=1;g=gcd(n,G)
 for p in P:
  if g<2:break
  if p*p>g:p=g
  if g%p<1:
   e=1
   while n%p<1:n//=p;e*=p
   t*=(e*p-1)//(p-1)
   while g%p<1:g//=p
 d={};st=[n]*(n>1)
 while st:
  m=st.pop()
  if prime(m):d[m]=d.get(m,0)+1
  else:
   f=rho(m);st+=f,m//f
 for p,e in d.items():t*=(p**(e+1)-1)//(p-1)
 return t
f=listdir('/input')[0]
a=open('/input/'+f).read().split()
open('/output/'+f[:-2]+'out','w').write('\n'.join(str(sigma(int(x)))for x in a[1:]))
