from v import *
from collections import Counter
for b in B:
    C=Counter(); n=0
    for (k,d,e,d1,e1) in cases(b):
        n+=1
        f=lambda u,s:d*d*u**4-3*b*e*e*s**4; g=lambda u,s:3*d*d*u**4-b*e*e*s**4
        if not real_ok(d,e,b,d1,e1,k): C[(k,'R')]+=1; continue
        for p in primes(6*b):
            r=local_p(p,f,g,d1,e1,k==8,40 if p==2 else (24 if p==3 else 10))
            if r is False: C[(k,p)]+=1; break
            if r is None: C[(k,'inconcl',p)]+=1
        else: C[(k,'surv')]+=1
    print(b,n,dict(C))
