import cypari2, sys; pari=cypari2.Pari(); pari.allocatemem(4*10**9)
from math import gcd, isqrt
from fractions import Fraction as F
def sqfree_divs(n):
    ps=[int(p) for p in pari.factor(n)[0]]
    out=[1]
    for p in ps: out+= [x*p for x in out]
    return [s*x for x in out for s in (1,-1)]
def issq(n): return n>=0 and isqrt(n)**2==n
def isqfrac(q): q=F(q); return issq(q.numerator) and issq(q.denominator)
def locok(b,d,d1,e,e1,m,p,par):
    sq=set((w*w)%m for w in range(m))
    D=set((d1*q)%m for q in sq); Es=set((e1*q)%m for q in sq)
    for u in range(m):
      for s in range(m):
        if u%p==0 and s%p==0: continue
        if p==2 and par=='odd' and (u%2==0 or s%2==0): continue
        A=(d*d*u**4-3*b*e*e*s**4)%m; B=(3*d*d*u**4-b*e*e*s**4)%m
        if A in D and B in Es: return True
    return False
def realok(b,d,d1,e,e1):
    # V=d^2u^4/(e^2 s^4)>0 ; sign(d1)(V-3b)>=0 ; sign(e1)(3V-b)>=0
    lo,hi=0,float('inf')
    if d1>0: lo=max(lo,3*b)
    else: hi=min(hi,3*b)
    if e1>0: lo=max(lo,b/3)
    else: hi=min(hi,b/3)
    return lo<=hi
def analyze(f, kind, B=3000):
    P=pari(f); c=pari.ellfromeqn(pari(f"y^2-({f})")); E=pari.ellinit(c)
    r=pari.ellrank(E)
    if int(r[1])!=0: return ("rank>0",None)
    t=int(pari.elltors(E)[0])
    pts=[F(str(p[0])) for p in pari.hyperellratpoints(P,B)]
    lc=int(pari.polcoef(P,4))
    ninf = 2 if (lc>0 and issq(lc)) else 0
    n=len(pts)+ninf
    if n==0: return ("rank0-nopoints",None)
    if n!=t: return (f"count{n}!=tors{t}",None)
    nontriv=[x for x in pts if x!=0 and (kind=='C' or isqfrac(x))]
    return ("ok",nontriv)
def solve(b):
    ks=[1] if b%4 in (1,2) else [1,8]
    out=[]; allok=True
    for k in ks:
     for d in sqfree_divs(3*b):
      for e in [1,-1,3,-3]:
        if gcd(d,e)!=1: continue
        if k==8 and (d%2==0): continue
        d1,e1=(d,e) if k==1 else (2*d,2*e)
        if not realok(b,d,d1,e,e1): continue
        par='odd' if k==8 else 'any'
        bad=False
        for p in sorted(set([2]+[int(q) for q in pari.factor(3*b)[0]])):
            m = 64 if p==2 else (p**3 if p<=5 else (p*p if p<=13 else p))
            if not locok(b,d,d1,e,e1,m,p,par): bad=True;break
        if bad: continue
        fH=f"{d1*e1}*({d*d}*x^2-{3*b*e*e})*({3*d*d}*x^2-{b*e*e})"
        f1=f"{d1}*({d*d}*x^4-{3*b*e*e})"; f2=f"{e1}*({3*d*d}*x^4-{b*e*e})"
        best=None; stat=[]
        for name,f,kd in [("H",fH,'H'),("C1",f1,'C'),("C2",f2,'C')]:
            s,nt=analyze(f,kd); stat.append((name,s))
            if s=="ok": best=(name,nt); break
        if best is None: allok=False
        out.append((k,d,e,best,stat))
    return allok,out
for b in [int(a) for a in sys.argv[1:]] if len(sys.argv)>3 else range(int(sys.argv[1]),int(sys.argv[2])+1):
    if not pari.issquarefree(b) or b%8==7 or b==1: continue
    h=int(pari.qfbclassno(-b if b%4==3 else -4*b))
    if h%3==0: print(b,"h=",h,"SKIP 3|h",flush=True); continue
    ok,out=solve(b)
    nts=[o for o in out if o[3] and o[3][1]]
    print(b,"h=",h,"SOLVED" if ok else "OPEN", "nontrivial:",nts if nts else "-", "" if ok else [(o[0],o[1],o[2]) for o in out if o[3] is None],flush=True)
