import sys, itertools
from math import gcd, isqrt
from fractions import Fraction as F
import cypari2
import os
pari = cypari2.Pari(); pari.allocatemem(int(os.environ.get("PMEM", 2*10**9)))
pass

B = [5,6,17,21,33,37,41,42,57,65,66,77,78,85,91,93,101,105,113,114,137,138,141,145,149,161,165,173,177,185,197]

def sqfree(n): return all(n % (p*p) for p in range(2, isqrt(n)+1))
def primes(n): return [int(p) for p in pari.factor(n)[0]]

# ---------- p-adic square classes ----------
def vp(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v, n
def sqclass(n, p):  # n nonzero integer
    v, w = vp(n, p)
    if p == 2: return (v % 2, w % 8)
    return (v % 2, pow(w % p, (p-1)//2, p) == 1)
def same_class(n, D, p): return sqclass(n*D, p)[0] == 0 and (sqclass(n*D, p)[1] in (1, True))

def status(val, n, p, D):
    """val = f mod p^n (well-defined on the node). return 'ok','no','?'"""
    M = p**n
    val %= M
    if val == 0: return '?'
    v, w = vp(val, p)
    need = 3 if p == 2 else 1
    if n - v < need: return '?'
    return 'ok' if same_class(val, D, p) else 'no'

def local_p(p, f, g, d1, e1, odd_us, maxdepth):
    """search primitive (u:s) in P^1(Z_p) with f(u,s) in d1*Q_p^2 and g in e1*Q_p^2.
    returns True (point found), False (proved none), None (inconclusive)."""
    inconclusive = False
    # chart A: s=1, u in Z_p ; chart B: u=1, s in pZ_p
    starts = [('A', r) for r in range(p)] + [('B', 0)]
    stack = [(ch, r, 1) for ch, r in starts]
    while stack:
        ch, r, n = stack.pop()
        if ch == 'A': u, s = r, 1
        else: u, s = 1, r
        if odd_us and p == 2 and (u % 2 == 0 or s % 2 == 0):
            # node at level n: u mod 2^n fixed; parity determined at n>=1
            continue
        sf = status(f(u, s), n, p, d1); sg = status(g(u, s), n, p, e1)
        if sf == 'no' or sg == 'no': continue
        if sf == 'ok' and sg == 'ok': return True
        if n >= maxdepth: inconclusive = True; continue
        for i in range(p):
            stack.append((ch, r + i * p**n, n+1))
    return None if inconclusive else False

def real_ok(d, e, b, d1, e1, k):
    # T=(u/s)^2 in [0,inf]; f/s^4 = d^2T^2-3be^2, g/s^4 = 3d^2T^2-be^2
    import math
    T1 = math.sqrt(3*b)*abs(e)/abs(d); T2 = math.sqrt(b/3)*abs(e)/abs(d)
    pts = sorted([0, T2, T1]); samples = [0.0, pts[1]/2, (pts[1]+pts[2])/2, pts[2]*2, 1e12]
    samples = [t for t in samples]
    for t in samples:
        fv = d*d*t*t - 3*b*e*e; gv = 3*d*d*t*t - b*e*e
        if fv*d1 > 0 and gv*e1 > 0: return True
    return False

def cases(b):
    out = []
    ks = [1, 8] if b % 8 == 3 else [1]
    r = [q for q in primes(3*b)]
    sqf = []
    for m in range(len(r)+1):
        for c in itertools.combinations(r, m):
            pr = 1
            for q in c: pr *= q
            sqf += [pr, -pr]
    for k in ks:
        for d in sqf:
            if k == 8 and d % 2 == 0: continue
            for e in [1, -1, 3, -3]:
                d1 = d if k == 1 else 2*d
                e1 = e if k == 1 else 2*e
                out.append((k, d, e, d1, e1))
    return out

def is_sq(n): return n >= 0 and isqrt(n)**2 == n

def solution_from_us(b, k, d, e, u, s):
    """given integers u,s, build gamma and check whether gamma^3 = x^2+y^2 sqrt(-b)."""
    a = d*u*u; c = e*s*s
    A = a**3 - 3*a*b*c*c; Bc = 3*a*a*c - b*c**3
    if A % k or Bc % k: return None
    A //= k; Bc //= k
    if is_sq(A) and is_sq(Bc):
        x, y = isqrt(A), isqrt(Bc)
        z = (a*a + b*c*c) // (1 if k == 1 else 4)
        assert x**4 + b*y**4 == z**3
        return (x, y, z)
    return None

def rational_points_quartic(q, bound):
    pts = [(F(int(P[0].numerator()), int(P[0].denominator())),) for P in pari.hyperellratpoints(q, bound)]
    lc = int(pari.pollead(q))
    ninf = 0
    if pari.poldegree(q) == 4:
        ninf = 2 if is_sq(lc) else 0
    return pts, ninf

def analyse_curve(q):
    E = pari.ellinit(pari.ellfromeqn(pari('y^2') - q))
    rk = pari.ellrank(E)
    lo, hi = int(rk[0]), int(rk[1])
    tors = int(pari.elltors(E)[0])
    L1 = pari.lfun(pari.lfuncreate(E), 1)
    return E, lo, hi, tors, float(L1)

def main():
    X, T = pari('x'), pari('x')
    rep = []
    for b in B:
        lines = []
        D = -4*b if b % 4 in (1, 2) else -b
        h = int(pari.qfbclassno(D))
        pre = dict(sqfree=sqfree(b), mod8=b % 8, h=h, h_ok=(h % 3 != 0), not7=(b % 8 != 7))
        assert pre['sqfree'] and pre['h_ok'] and pre['not7'] and b > 3
        surv = []
        for (k, d, e, d1, e1) in cases(b):
            f = lambda u, s: d*d*u**4 - 3*b*e*e*s**4
            g = lambda u, s: 3*d*d*u**4 - b*e*e*s**4
            if not real_ok(d, e, b, d1, e1, k):
                continue
            dead = None
            for p in primes(6*b):
                res = local_p(p, f, g, d1, e1, k == 8, 40 if p == 2 else (24 if p == 3 else 10))
                if res is False: dead = p; break
            if dead: continue
            surv.append((k, d, e, d1, e1))
        lines.append(f"b={b} (b mod 8={b%8}, h={h}) survivors after real+p|6b local tests: {[(k,d,e) for k,d,e,_,_ in surv]}")
        allok = True
        for (k, d, e, d1, e1) in surv:
            curves = {
                'C1': d1*(d*d*X**4 - 3*b*e*e),
                'C2': e1*(3*d*d*X**4 - b*e*e),
                'H':  d1*e1*(d*d*T**2 - 3*b*e*e)*(3*d*d*T**2 - b*e*e),
            }
            proved = None; notes = []
            for name, q in curves.items():
                E, lo, hi, tors, L1 = analyse_curve(q)
                pts, ninf = rational_points_quartic(q, 10**4)
                npts = len(pts) * 1  # each affine x with y, -y listed separately
                npts = len(pari.hyperellratpoints(q, 10**4)) + ninf
                notes.append(f"{name}: rank in [{lo},{hi}], #tors={tors}, L(E,1)={L1:.6g}, #C(Q) found={npts}")
                if hi == 0 and abs(L1) > 1e-8 and npts == tors and npts > 0:
                    # all rational points known: check each
                    bad = []
                    xs = set(p_[0] for p_ in pts)
                    for xv in xs:
                        if name == 'H':
                            if xv < 0: continue
                            nu, de = xv.numerator, xv.denominator
                            if not (is_sq(nu) and is_sq(de)): continue
                            us = [(isqrt(nu), isqrt(de))]
                        else:
                            us = [(xv.numerator, xv.denominator)]
                        for (u, s) in us:
                            for su in (1, -1):
                                sol = solution_from_us(b, k, d, e, su*u, s)
                                if sol and sol[1] != 0: bad.append(sol)
                    # points at infinity correspond to s=0 -> y=0 (trivial)
                    if not bad:
                        proved = name; notes.append(f"  -> {name} proves case; affine x-coords of points: {sorted(xs)}; inf pts: {ninf}")
                        break
                    else:
                        notes.append(f"  !! nontrivial solution {bad}")
            if proved is None: allok = False
            lines.append(f"  (k,d,e)=({k},{d},{e}) d1={d1} e1={e1}: " + ("PROVED by " + proved if proved else "NOT PROVED"))
            lines += ["    " + n for n in notes]
        lines.insert(0, f"{'PASS' if allok else 'FAIL'} b={b}")
        print("\n".join(lines), flush=True)
        rep.append((b, allok, [(k,d,e) for k,d,e,_,_ in surv], lines))
    return rep

if __name__ == "__main__":
    main()
