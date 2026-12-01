# The equation x⁴ + 5y⁴ = z³ and thirty further cases of x⁴ + by⁴ = z³

Author: ppkk12

**Status: preprint. Not yet reviewed by any human expert.**

## Result

For each b in

> 5, 6, 17, 21, 33, 37, 41, 42, 57, 65, 66, 77, 78, 85, 91, 93, 101, 105, 113, 114, 137, 138, 141, 145, 149, 161, 165, 173, 177, 185, 197

the only integer solutions of x⁴ + b·y⁴ = z³ with gcd(x, y) = 1 are (±1, 0, 1).

The case b = 5 was named as the first unresolved case of this equation in the survey of
Ratcliffe and Grechuk, *Generalised Fermat equation: a survey of solved cases*
(Expositiones Math. 2025, arXiv:2412.11933, §2.4). We found no earlier solution of any of these 31 cases
(searched in December 2026: arXiv, the Hexagon preprint server, Grechuk's open-problem list arXiv:2404.08518 v11).

## What is proved, and what is computed

| Claim | Status |
|---|---|
| b = 5 | Proof written out in full ([paper/proof_b5.md](paper/proof_b5.md), §3 of the paper). It relies on two machine facts about one elliptic curve, y² = x³ − 975x + 8750 (conductor 3600): rank 0 (2-descent in PARI/GP, and independently L(E,1) ≈ 2.2272 ≠ 0), and torsion Z/2 × Z/2. |
| The other 30 values of b | Same argument. The local eliminations, ranks and torsion are computed by machine (PARI/GP 2.19 through cypari2). Certificates are in [data/cert.txt](data/cert.txt) and Table 1 of the paper. |
| No solutions with 0 ≤ x, y ≤ 10⁴ for these b | Brute-force search (sanity check only, not part of the proof). |

The method is a descent over Q(√−b) (it needs b squarefree, b ≢ 7 mod 8, and 3 ∤ class number), followed by
local arguments and a genus-one quotient of rank 0. For other b ≤ 200 the method does not decide the equation; see the paper.

## Checks performed

- The proof for b = 5 was checked line by line in a separate, independent pass. No gap was found.
- All 31 cases were recomputed by an independently written program ([verification/](verification/), see `REPORT.txt`). Its finer local tests leave the same single case (k, d, e) = (1, 1, 3) for every b, and it confirms all 31 results.
- As control cases, the programme reproduces the known results for b = 3 and b = 43, and the brute-force code finds the known non-trivial solutions for b = 2, 11, 23 and 35.

## Note on AI use and review

AI tools were used in the literature search, in drafting the proofs, code and paper, and in the checks listed above. **No human mathematician has reviewed this work yet.** Corrections and reviews are very welcome. Please open an issue.

## Layout

- `paper/paper.tex`: the paper (LaTeX, `amsart`). It includes `table.tex`. A PDF is built by GitHub Actions on every push (see the *Actions* tab, artifact `paper-pdf`).
- `paper/proof_b5.md`: the b = 5 proof in plain text.
- `code/gen3.py`: the descent and local tests, and the search for a rank-0 quotient. `recon.py` maps points back to solutions, `runall.py` runs b ≤ N, `cert.py` prints the certificates, and `bf2.c` is a brute-force search.
- `data/`: outputs (`all200.txt` gives the status for every b ≤ 200, and `cert.json` / `cert.txt` hold the certificates).
- `verification/`: the independent re-implementation and its report.

## Reproduce

```
pip install cypari2          # PARI/GP 2.19
cd code
python3 runall.py 200        # status for all b <= 200
python3 cert.py              # certificates for the 31 values
```

## Licence

Code: MIT. Paper and text: CC BY 4.0.
