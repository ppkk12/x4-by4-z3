import random, sys
sys.argv=['x']
from v import *
random.seed(1)
def sqf_part(n):
    sg = -1 if n<0 else 1; n=abs(n); r=1
    fa = pari.factor(n)
    for p,e in zip(fa[0],fa[1]):
        if int(e)%2: r*=int(p)
    return sg*r
# 1) local test must accept every genuinely globally soluble system
bad=0
for t in range(400):
    b=random.choice(B); d=random.choice([1,-1,2,3,-5,6,-7]); e=random.choice([1,-1,3,-3])
    u=random.randint(-60,60); s=random.randint(1,60)
    if gcd(u,s)!=1: continue
    fv=d*d*u**4-3*b*e*e*s**4; gv=3*d*d*u**4-b*e*e*s**4
    if fv==0 or gv==0: continue
    d1=sqf_part(fv); e1=sqf_part(gv)
    for p in primes(6*b*abs(d)):
        r=local_p(p,lambda U,S:d*d*U**4-3*b*e*e*S**4,lambda U,S:3*d*d*U**4-b*e*e*S**4,d1,e1,False,40 if p==2 else 12)
        if r is False: bad+=1; print("WRONG",b,d,e,u,s,p)
print("false-negatives:",bad)
# 2) eliminations: for every non-survivor case, small search of global (u,s) satisfying system
cnt=0
for b in B:
    for (k,d,e,d1,e1) in cases(b):
        for u in range(-150,151):
            for s in range(0,151):
                if gcd(u,s)!=1: continue
                if k==8 and (u%2==0 or s%2==0): continue
                fv=d*d*u**4-3*b*e*e*s**4; gv=3*d*d*u**4-b*e*e*s**4
                if fv%d1 or gv%e1: continue
                if is_sq(fv//d1) and is_sq(gv//e1):
                    cnt+=1; print("global pt",b,(k,d,e),u,s, solution_from_us(b,k,d,e,u,s))
print("global small points:",cnt)
