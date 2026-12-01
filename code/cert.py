import sys, json
exec(open('gen3.py').read().split("for b in [int(a)")[0])
bs=[5,6,17,21,33,37,41,42,57,65,66,77,78,85,91,93,101,105,113,114,137,138,141,145,149,161,165,173,177,185,197]
rows=[]
for b in bs:
    ok,out=solve(b); assert ok
    for k,d,e,best,stat in out:
        name=best[0]
        d1,e1=(d,e) if k==1 else (2*d,2*e)
        f={"H":f"{d1*e1}*({d*d}*x^2-{3*b*e*e})*({3*d*d}*x^2-{b*e*e})","C1":f"{d1}*({d*d}*x^4-{3*b*e*e})","C2":f"{e1}*({3*d*d}*x^4-{b*e*e})"}[name]
        E=pari.ellinit(pari.ellfromeqn(pari(f"y^2-({f})")))
        Em=pari.ellminimalmodel(E); N=int(pari.ellglobalred(E)[0])
        L=float(pari.lfun(pari.lfuncreate(Em),1))
        t=int(pari.elltors(E)[0])
        pts=[str(p[0]) for p in pari.hyperellratpoints(pari(f),3000)]
        rows.append(dict(b=b,k=k,d=d,e=e,curve=name,f=f,minmodel=[int(v) for v in Em[:5]],N=N,L1=L,tors=t,finite_T=pts))
        print(b,k,d,e,name,f,[int(v) for v in Em[:5]],N,round(L,6),t,pts,flush=True)
json.dump(rows,open('cert.json','w'),indent=1)
