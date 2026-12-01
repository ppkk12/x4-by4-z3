import sys
exec(open('recon.py').read().split("for b in map")[0])
for b in range(2,int(sys.argv[1])+1):
    if not pari.issquarefree(b) or b%8==7: continue
    h=int(pari.qfbclassno(-b if b%4==3 else -4*b))
    if h%3==0: print(b,h,"SKIP3|h",flush=True); continue
    ok,sols=recon(b)
    nt=[s for s in sols if len(s)==7 and s[3]!=0 and s[4]!=0]
    print(b,h,"SOLVED" if ok else "OPEN",nt,flush=True)
