STATUS 14:03 | now: done | since last: 21 confirmed at second prime 65521 (all g); result.md final | next: none (see result.md next steps)

# M297 notes

Start 10:52 EST 2026-12-20, 4 h (deadline 14:52), cores 2-3, 3 GB.

## Decision (11:20): test the local route first

The three settings differ only in the local data at the end, in the chart of X312 shared.py / onephase.md
($\partial=D/(jn)=t\,d/dt$, $H=1/k=tZ$, $x=jnX$, $p=jnU$, $V=HY$, full speed $X\to1,U\to0,V\to T$, $T^2=g$):

- 21: no pairs, $Z=Z(t)$ (one series);
- 25: first pair $(a,b)=(jn,-n)\lambda/t+$ opposite $\cdot t$, later pairs allowed, $Z=Z(t)$;
- 28: same pairs, $Z$ an independent variable (double series, $Z$ polynomial at each $t$ order).

A 28 solution restricted to an integral curve of $\partial$ ($Z\to Z_0$) is a 25-type single series. 21 is 25 with
all pairs zero. So **one local lemma** -- "the single-series system Riccati + Q,C,M,N,A,B has no formal solution at a
divergent full-speed end" -- would decide all three ends at once (with care for fractional exponents and logs).
Today 21 and 25 go global because nobody checked the rows above order two (X151 J uses Q,C only at order two;
X152 P uses Q,C and the global identity (5) above order two; M_j,N_j,A_j,B_j for j>=3 are unused).
So the first experiment: expand all six P5 rows to order N and ask whether the system is consistent.

Code: `code/series.py` (truncated series, row evaluation), `code/local.py` (expand, greedy elimination),
`code/gb.py` (Singular via qslib, fail-closed), `code/gb21.py` (21's end).
Rows: X162 Cartesian exporter, `reduced(raw(), width=6)` -> Q,C,M,N,A,B, max k-weights 2,3,2,4,6,6.
Checks: [Q t^0] gives $\Delta=jB-3g-1/2$ (X151 J with r=-1, J=j); [R t^1] $X_1=2T/n$; A0,B0,A1,B1 proportional to Q0,Q1.

## Results so far (F_p = 65537, j = 256, n = 1; CLAIM-level evidence)

`code/gbp.py N kind T pairs double rows`. Integer series, no pairs (21).

| system | N | rows | T | answer |
|---|---|---|---|---|
| one end | 2 | QCMNAB | 2/7 | consistent, dim 10 |
| one end | 3 | QCMNAB | 2/7 | consistent, dim 8 |
| one end | 5 | QCMN / +A / +B | 2/7 | consistent, dim 4 / 2 / 2 |
| one end | 5 | QCMNAB | 2/7 | **inconsistent** |
| end + conjugate end, common real profiles | 3 | QCMNAB | 2/7 | consistent, dim 4 |
| end + conjugate end | 4 | QCMN | 2/7, j*2/7 | **inconsistent** |
| end + conjugate end | 4 | QCM / QCN | 2/7 | consistent |

So at generic g the divergent full-speed end of 21 is excluded **locally**, by Q,C,M,N through order four at the end
and its conjugate (reality: profiles real, the conjugate place has -J and conjugate t_0). No ordinary place, no
global identity. Symbolic T in Singular is too slow; `code/two21.py` does a guarded elimination over Q[j,T,n,h]
(each non-unit pivot factor recorded as a guard) to list the exceptional g.

(Times in my earlier status lines were estimates; the clock: 12:52 now.)

### 21: special g (two ends, QCMN, order 4; `code/gbx.py`, T a root of f(g), conjugate T' independent)

Inconsistent at g=-1, -1/4, 1/2, 2/3, -1/7 and at roots of 10g^2-7g-1, 6g^2-11g+1, 88g^2-74g-13,
128g^3-70g^2-23g-1, 400g^3-288g^2-90g-5, 2g^2+21g+2 (the small pivots of the guarded elimination).
g=-1/2 (X151's second order-one branch, P free): consistent at order 4 (dim 3; dim 1 with A,B), **inconsistent at
order 5 with QCMN**. Not tested: the degree-8 guard 362g^4-15g^3+33g^2-25g-3 (timed out at 100 s) and the large
guards from orders 3-4 (pivot artefacts of the elimination order, degrees in the hundreds). So the exceptional set
is not certified.

### 25: two ends, guarded elimination (`code/two25.py`) then `code/resid.py` over F_p (T = 2/7 unless stated)

| pairs present | N | rows | answer |
|---|---|---|---|
| first only (lam, O per end) | 4 | QCMN | consistent, dim 5 |
| first only | 5 | QCMN | consistent, dim 3 |
| first only | 5 | QCMNAB | **inconsistent** |
| first only, g=-1 (T=j, T'=-j) | 5 | QCMNAB | **inconsistent** |
| first only, g=-1/4 | 5 | QCMNAB | **inconsistent** |
| no first pair; (2,2),(3,1),(3,3) growing+opposite (K, L setting) | 5 | QCMNAB | consistent, dim 1 |
| same | 6 | QCMNAB | **inconsistent** |
| all pairs | 5 | QCMNAB | Singular unfinished (1400 s) |
| all pairs | 6 | QCMNAB | running |

"first only" forces B_2=0 and no cubic pairs, a genuine subcase only. Per end the amplitudes are free (the truth has
lam' = conj lam, O' = conj O: weaker system, so inconsistency is the stronger statement).

### 13:20-13:54

- 21 for all g, mod 65537: `elimp.py 21 5 QCMN +/-` (guarded elimination over F_p[T,n,h], T symbolic) -> 34 pivot
  factors of T-degree <= 4 and a residual in T,e22,e04,I2,pp2; `resms.py ... n1` (msolve -e) eliminates it to T:
  degree 294 at order 4, degree 30 at order 5, and all factors of the latter are pivot factors; `guardtest.py`
  tests every pivot factor with the full two-end system at order 5 (T' independent): all inconsistent.
  Log: [runs.txt](runs.txt).
- 25 all pairs, order 6, all six rows: `two25.py 6 QCMNAB sign T all` then `resms2.py` (msolve, exact):
  UNIT at g = 4/49, 9/25, -1/9, 1/4, 1, -4, -1. Order 5 at g=4/49: consistent.
- n scaling spot check: same answers for n = 1, 2, 7 (gbp.py with NVAL).
- Dead ends: Singular eliminate with T symbolic (> 590 s even at order 2); msolve 0.11 `-e` on the full system
  ("Too large elimination block"); guarded elimination over Q with T symbolic (6,000-digit coefficients);
  `elimp.py 25a 6` with T symbolic (> 580 s, probably the content/factor step on big B rows).
- Background Singular runs on the all-pairs residuals (`resid.py`) left empty outputs (killed at their sw timeouts);
  superseded by the msolve checks.
- A command to test g = 1/2 in 25 (irrational t_0, via a fixed T in F_p) was denied; not retried.

Result: [result.md](result.md).

### 14:00 second prime

`elimp.py 21 5 QCMN + 65521`, `QP=65521 resms.py ... n1`, `fac.py`, `guardtest.py`: 33 pivot factors, residual
polynomial of degree 30 with all factors among them, all 33 inconsistent at order 5. 21 holds modulo two primes.
