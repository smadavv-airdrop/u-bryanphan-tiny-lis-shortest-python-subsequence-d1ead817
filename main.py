import os
from bisect import bisect_left as b
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(i)[0]
d=[*map(int,open(i+f).read().split())]
p=0;r=[]
for _ in range(d[p]):
    p+=1
    n=d[p];p+=1
    T=[]
    for x in d[p:p+n]:
        j=b(T,x)
        if j==len(T):T+=[x]
        else:T[j]=x
    p+=n;r+=[str(len(T))]
open(o+f[:-2]+'out','w').write('\n'.join(r)+'\n')
