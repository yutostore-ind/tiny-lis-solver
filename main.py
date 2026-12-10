from bisect import*
import os
f=sorted(os.listdir('/input'))[0]
d=map(int,open('/input/'+f).read().split())
s=''
for _ in' '*next(d):
 a=[]
 for _ in' '*next(d):
  v=next(d);j=bisect_left(a,v);a[j:j+1]=v,
 s+=f'{len(a)}\n'
open('/output/'+f[:-2]+'out','w').write(s)
