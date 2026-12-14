import os
from bisect import bisect_left as b
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(i)[0]
d=open(i+f).read().split()
t=int(d[0]);p=1;r=[]
for _ in range(t):
    n=int(d[p]);p+=1
    T=[]
    for x in map(int,d[p:p+n]):
        j=b(T,x)
        if j==len(T):T.append(x)
        else:T[j]=x
    p+=n;r.append(str(len(T)))
open(o+f[:-2]+'out','w').write('\n'.join(r)+'\n')
