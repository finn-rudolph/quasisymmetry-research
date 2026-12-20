STATUS 12:50 | now: exceptional g for the two-end local obstruction in 21 | since last: 21's end + conjugate end, Q,C,M,N through order 4, inconsistent at generic g (F_p) | next: guarded elimination, special g, then 25 with first pair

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
