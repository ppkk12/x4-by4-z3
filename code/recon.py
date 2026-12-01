import sys
from fractions import Fraction as F
from math import isqrt
exec(open('gen3.py').read().split("for b in [int(a)")[0])
def recon(b):
    ok,out=solve(b); sols=[]
    for k,d,e,best,stat in out:
        if not best: continue
        name,nts=best
        for t in nts:
            t=F(t)
            if name=='H': uu,ss=isqrt(t.numerator),isqrt(t.denominator)
            else: uu,ss=abs(t.numerator),t.denominator
            a=d*uu*uu; c=e*ss*ss
            X2=a*(a*a-3*b*c*c); Y2=c*(3*a*a-b*c*c)
            if X2%k or Y2%k: continue
            X2//=k; Y2//=k
            if issq(X2) and issq(Y2):
                x,y=isqrt(X2),isqrt(Y2); z=(a*a+b*c*c)//(4 if k==8 else 1)
                sols.append((k,d,e,x,y,z, x**4+b*y**4==z**3))
            else: sols.append((k,d,e,'not squares',X2,Y2))
    return ok,sols
for b in map(int,sys.argv[1:]): print(b,recon(b))
