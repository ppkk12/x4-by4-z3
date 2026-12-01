# Theorem. The only solutions of x^4 + 5y^4 = z^3 in integers with gcd(x,y)=1 are (x,y,z) = (±1, 0, 1).

(gcd(x,y,z)=1 is equivalent to gcd(x,y)=1: if p | x, p | z then p | 5y^4; if p=5 then 5^3 | z^3 and 5^4 | x^4 give 5^2 | y^4 so 5 | y.)

## Step 0. Elementary reductions
z^3 = x^4 + 5y^4 > 0 unless x=y=0, so z ≥ 1.
- If y = 0: x^4 = z^3 with gcd(x,0)=|x|=1, so (±1,0,1).
- If x = 0: 5y^4 = z^3 with |y| = 1: 5 is not a cube. Impossible.
Assume xy ≠ 0.
- Parity: if x, y both odd then x^4 + 5y^4 ≡ 1 + 5 = 6 (mod 16), so z is even and 8 | z^3, contradiction with 6 mod 8. Hence exactly one of x, y is even and z is odd.
- 5 ∤ z: else 5 | x, then 5^3 | 5y^4 gives 5 | y.

## Step 1. Factorisation in K = Q(√-5)
O_K = Z[√-5] (since -5 ≡ 3 mod 4), class number h_K = 2, units ±1.
Let α = x^2 + y^2√-5, so N(α) = α ᾱ = z^3.
If a prime ideal P divides (α) and (ᾱ), then P | α+ᾱ = 2x^2 and P | α-ᾱ = 2y^2√-5, and P | z^3.
Since z is odd and 5 ∤ z, P lies over neither 2 nor 5, hence P | x^2 and P | y^2, so p = P ∩ Z divides x and y. Contradiction.
So (α) and (ᾱ) are coprime with product (z)^3, hence (α) = I^3. Since [I]^3 = 1 and [I]^2 = 1, I = (γ) is principal, and α = ±γ^3 = (±γ)^3.
Write ±γ = a + c√-5 with a, c ∈ Z:
  x^2 = a^3 - 15ac^2 = a(a^2 - 15c^2),
  y^2 = 3a^2c - 5c^3 = c(3a^2 - 5c^2),
  z   = a^2 + 5c^2.
gcd(a,c) = 1 (a common prime divides x^2 and y^2). a ≠ 0 (else x = 0) and c ≠ 0 (else y = 0).
z odd ⇒ a + c odd.

## Step 2. Square-free parts
gcd(a, a^2 - 15c^2) = gcd(a, 15c^2) = gcd(a, 15). Both factors are non-zero (15 is not a square) and their product is a square, so
  a = d u^2,  a^2 - 15c^2 = d w^2,   d ∈ {±1, ±3, ±5, ±15}, u ≥ 1.
gcd(c, 3a^2 - 5c^2) = gcd(c, 3a^2) = gcd(c, 3), and 3a^2 - 5c^2 ≠ 0, so
  c = e s^2,  3a^2 - 5c^2 = e r^2,   e ∈ {±1, ±3}, s ≥ 1.
gcd(u, s) = 1, and gcd(d, e) = 1 (3 cannot divide both a and c).
Substituting:
  (E1)  d w^2 = d^2 u^4 - 15 e^2 s^4,
  (E2)  e r^2 = 3 d^2 u^4 - 5 e^2 s^4.
Exactly one of u, s is even (a + c odd, d, e odd).

## Step 3. 2-adic elimination
All of d, e, u-or-s are odd as stated; odd squares are ≡ 1 or 9 (mod 16); fourth powers of odd numbers ≡ 1 (mod 16), of even numbers ≡ 0 (mod 16).
Case u odd, s even: (E1) gives d w^2 ≡ d^2 (mod 16), with w odd, so w^2 ≡ d (mod 16), so d ≡ 1 or 9 (mod 16): d ∈ {1, -15}.
  (E2) gives e r^2 ≡ 3 d^2 ≡ 3 (mod 16) (d^2 ≡ 1 for d = 1, -15), so r^2 ≡ 3e^{-1}: e=1 → 3, e=-1 → 13, e=3 → 1, e=-3 → 15. Only e = 3.
Case u even, s odd: (E2) gives e r^2 ≡ -5 e^2 (mod 16), r^2 ≡ -5e: e=1 → 11, e=-1 → 5, e=3 → 1, e=-3 → 15. Only e = 3.
  (E1) gives d w^2 ≡ -15·9 ≡ 9 (mod 16), so w^2 ≡ 9 d^{-1} ∈ {1, 9} (mod 16), so d ≡ 9 or 1 (mod 16): d ∈ {1, -15}.
So (d, e) ∈ {(1, 3), (-15, 3)}. But d = -15 means 3 | a and e = 3 means 3 | c, contradicting gcd(a,c) = 1.
Hence (d, e) = (1, 3): a = u^2, c = 3s^2 and
  w^2 = u^4 - 135 s^4,      r^2 = u^4 - 15 s^4   (dividing (E2) by 3).

## Step 4. A rank-zero elliptic quotient
Multiply: (w r / s^4)^2 = (T^2 - 135)(T^2 - 15) where T = u^2/s^2 (s ≥ 1).
So (T, wr/s^4) is a rational point on C: Y^2 = (T^2 - 135)(T^2 - 15), with T ≠ 0 since u ≠ 0.
C is a smooth genus-1 curve with two rational points at infinity (leading coefficient 1), so C ≅ E, its Jacobian, which (PARI ellfromeqn) is
  E: y^2 = x^3 - 150x^2 - 8100x + 1215000, minimal model y^2 = x^3 - 975x + 8750, conductor 3600.
rank E(Q) = 0: PARI ellrank gives upper bound 0 (2-descent); independently L(E,1) ≈ 2.22724 ≠ 0, so rank 0 by Gross–Zagier–Kolyvagin.
E(Q)_tors ≅ Z/2 × Z/2, so #C(Q) = 4. These are the two points at infinity and (0, ±45).
Hence T ∈ {0, ∞}, i.e. u = 0 or s = 0, both excluded. No solutions with xy ≠ 0. ∎

Sanity: brute force over 0 ≤ x, 1 ≤ y ≤ 3000 finds no solutions for b = 5 (bf2.c).
