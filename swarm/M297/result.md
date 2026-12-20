# M297 result: the divergent full-speed end is decided locally, at the end and its conjugate

**Headline (CLAIM: exact arithmetic modulo primes; internal checks only).** The divergent full-speed end needs no ordinary place, no
global identity and no compact curve. Take the end $P$ and its complex-conjugate end $\bar P$. Reality of the germ
supplies $\bar P$ in 21 and in 25. At these two places, Riccati and the P5 reductions with common real profiles have
no common integer-exponent solution:

- **21: through order 5 with $Q,C,M,N$ only, for every $g$.** The case analysis is complete modulo **two primes**,
  65537 and 65521: a guarded elimination with $t_0$ symbolic, then every pivot factor tested
  ([runs.txt](runs.txt)).
- **25 with all pairs present** ($(1,1)$, $(2,2)$, $(3,1)$, $(3,3)$, growing and opposite): through order 6 with all
  six P5 reductions, at the seven sampled values $g=4/49$, $9/25$, $1/4$, $1$, $-1/9$, $-4$, $-1$ (one prime). Order
  5 is not enough. The case $g=-1$ is X152 P's resonant one, where $L$ is free.

This is the opposite of the failure point the brief expected. Ordinary regularity, the count of principal parts and
the missing curve in 28 are all avoided, because the argument never leaves the end. If the 25 case is completed for
all $g$ (§5), it replaces:

- in 21, the $r=-1$ global part of X151 J;
- in 25, the case tree K, L, M, N, O, P, Q that X313 keeps for divergent full-speed ends (about 22,000–27,000 s of
  module time, §3).

28 does not need it. X165's endpoint is already the one-end form of the same local idea, and 28 lacks the rows $A,B$.
So the common argument is **local, in two versions**, not one lemma for all three companions.

## 1. The statement

**Chart** (as in [X312 shared.py](../X312/shared.py) and [onephase.md](../X312/onephase.md)):

- $\partial=D/(jn)=t\,d/dt$ and $H=1/k=tZ$, with $Z=1+O(t)$ fixed by $\partial\log H=X-U$;
- $x=jnX$, $p=jnU$, $V=HY$;
- at full speed $X\to1$, $U\to0$, $V\to T=t_0$, and $g=T^2\ne0$.

Here $j=-J$ is X152's sign. The rows are [X162's Cartesian exporter](../X162/cartesian.py), `reduced(raw(), width=6)`.
They give $Q,C,M,N,A_{42},\mathcal B$, multiplied by $H^{2,3,2,4,6,6}$.

**Lemma E2 (CLAIM).** Suppose the following hold.

- **(E1)** There are two places $P,\bar P$, each a divergent full-speed end: $x\to Jn$, $D\log k\to-Jn$ and
  $Y\sim t_0k$. At $\bar P$ the sign $J$ is reversed. The value $t_0'$ there is free; the truth is $\bar t_0$.
- **(E2)** $X,U,V,Z$ are power series in $t$ with integer exponents through $t^N$, and there are no logarithms.
- **(E3)** Riccati and the rows hold at both places through $t^N$.
- **(E4)** The profiles are common to $P,\bar P$ and real, with zero shear ($j_2=0$).
- **(E5)** Each oscillator of index $m$ is $(j,-1)\beta_m t^{-m}+(j,1)\gamma_m t^m$ in $(\cos,\sin)$; the first pair
  carries the factor $n$. The amplitudes may differ freely between the two places; the truth is conjugate amplitudes.

Then there is no solution, in the cases of the table in §2.

Freeing the jets, $t_0'$ and the amplitudes at $\bar P$ makes the system weaker than reality. So inconsistency is the
stronger statement, and a "consistent" entry says nothing.

**What each companion must supply** (all already in its proof, all local):

| | (E1) the two ends | (E2) integer exponents | (E3) rows | (E4), (E5) |
|---|---|---|---|---|
| 21 | X151 H's leading data at $r=-1$. Conjugation preserves the ideal of relations of the real arc ([X151 J line 221](../X151/spin.md#L221)), so $\bar P$ is a place over $k=\infty$ with $-J$. | X151 J's minor gcd: below the first noninteger exponent only $3/5$ ($g=-1$) and $3/2$ ($g=-1/4$) occur. The $224$ at $6/5$ and the $5/2$ test exclude both. **Kept.** | P5 | $H=0$ at order one (X151 J); no pairs |
| 25 (P5) | [H](../X152/vanish.md), [I](../X152/poles.md): with an early pair every clock end is a divergent $R=1$ pole. The involution $\xi\mapsto1/\bar\xi$ maps the end over $\infty$ to an end over $0$. | Algebraic, so no logarithms. J §2 ($3/5$ and 224), Q's $3/2$ check, P's $-3(5s-3)(s-2)$. **Kept.** | the six P5 reductions of X313 | zero shear; oscillators are Laurent monomials in $\xi$ |
| 28 | not used | | | |

## 2. Evidence

The code is in `code/`; the runs and their outputs are listed in [NOTES.md](NOTES.md). The arithmetic is exact over
$\mathbb F_{65537}$ with $j=256$, or over $\mathbb Q[j,T,n,h]/(j^2+1,nh-1)$ followed by $\mathbb F_p$.

**Check against known results.** The chart reproduces:

- $\Delta=jB-3g-1/2$ (X151 J at $r=-1$);
- $X_1=2T/n$, and $V_1=TU_1$ from Riccati at order two;
- X151 J's order-one result $P=(g-1)/(2g-1)$, where $P=nU_1/T$, and the proportional $M_1,N_1$
  (`code/check_order1.py`).

### 21: no pairs

[`code/gbp.py`](code/gbp.py) and [`code/gbx.py`](code/gbx.py). Values of $g$ are slices.

| system | order | rows | $g$ | answer |
|---|---|---|---|---|
| one end | 2, 3 | all six | $4/49$ | consistent, dim 10, 8 |
| one end | 5 | $QCMN$ / $+A$ / $+B$ | $4/49$ | consistent, dim 4 / 2 / 2 |
| one end | 5 | all six | $4/49$ | **inconsistent** |
| two ends | 3 | all six | $4/49$ | consistent, dim 4 |
| two ends | 4 | $QCM$ / $QCN$ | $4/49$ | consistent |
| two ends | 4 | $QCMN$ | $\pm4/49$, $-1$, $-1/4$, $1/2$, $2/3$, $-1/7$, roots of $10g^2-7g-1$, $6g^2-11g+1$, $88g^2-74g-13$, $128g^3-70g^2-23g-1$, $400g^3-288g^2-90g-5$, $2g^2+21g+2$ | **inconsistent** |
| two ends | 4 | $QCMN$ / all six | $-1/2$ | consistent, dim 3 / 1 |
| two ends | 5 | $QCMN$ | $-1/2$ | **inconsistent** |

The point $g=-1/2$ is X151 J's second order-one branch, where $P$ is free. It costs one more order.

**All $g$ (complete modulo 65537).** The run is [`code/elimp.py`](code/elimp.py)` 21 5 QCMN ±`:

1. A guarded elimination over $\mathbb F_p[T,n,h]$ with $T=t_0$ symbolic. The second end has $T'=\pm T$, which is
   real $g$; X151 J's order one makes $g$ real. The run produces 34 pivot factors in $T$, each of degree at most 4.
2. Off those factors, five or nine residual equations remain in $T,e_{22},e_{04},I_2,\mathrm{pp}_2$. msolve
   eliminates them to $T$ ([`code/resms.py`](code/resms.py), with $n=1$):
   - at order 4 this gives a polynomial of degree 294;
   - at order 5, one of degree 30, all of whose factors are pivot factors.
3. Every pivot factor is tested with the full two-end system at order 5, with $T'$ independent
   ([`code/guardtest.py`](code/guardtest.py)). All 34 are inconsistent.

The same holds for both signs at 65537. It holds again at the prime 65521, for the sign $+$: there are 33 pivot
factors, the order-5 residual polynomial again has degree 30 with all its factors among them, and all 33 are
inconsistent. The output is in [runs.txt](runs.txt).

So in 21 the lemma holds for all $g\ne0$, with $Q,C,M,N$ through order 5, modulo two primes. The scaling $n=1$ in
step 2 is an assumption, spot-checked (§5). The cheap order-one reality of $g$ is kept.

### 25: oscillators present, two ends

[`code/two25.py`](code/two25.py) runs a guarded elimination over $\mathbb Q$; [`code/resid.py`](code/resid.py) then
computes a Gröbner basis of the residual over $\mathbb F_p$. $T=2/7$ unless stated.

| pairs | order | rows | answer |
|---|---|---|---|
| first only ($B_2=0$, no cubic) | 4 / 5 | $QCMN$ | consistent, dim 5 / 3 |
| first only | 5 | all six | **inconsistent** |
| first only, $g=-1$ ($T=j$, $T'=-j$) | 5 | all six | **inconsistent** |
| first only, $g=-1/4$ | 5 | all six | **inconsistent** |
| no first pair; $(2,2),(3,1),(3,3)$ growing and opposite (the setting of K, L) | 5 | all six | consistent, dim 1 (the scaling $n$) |
| same | 6 | all six | **inconsistent** |
| all pairs | 5 | all six | consistent (msolve basis) |
| **all pairs**, $g=4/49$, $9/25$, $1/4$, $1$, $-1/9$, $-4$ | 6 | all six | **inconsistent** (msolve unit, exact linear algebra) |
| **all pairs**, $g=-1$ ($T=j$; $\lambda,\lambda'\ne0$) | 6 | all six | **inconsistent** |

"First only" sets $B_2=0$. At generic $g$ this is a restriction on the profiles through J (1), so these rows cover a
subcase only. Only the all-pairs rows cover 25 in full, and only at the listed $g$; the residual step uses
[`code/resms2.py`](code/resms2.py) with $n=h=1$. $g=1/2$ (irrational $t_0$) was not run.

## 3. What it would replace, and what stays

The module times are elapsed seconds from [M273 modules.tsv](../M273/modules.tsv). Modules are matched by name, the
groups overlap through shared imports, and the totals are upper bounds.

**21** ([X151 J](../X151/spin.md)):

- *Removed:* at $r=-1$, "Why every infinity now has the same type" (the partner comparisons); the global pole
  comparison (J1)–(J4); the quadratic in a sinusoid; rejection case 1 and the alternative using $Q$ alone.
- *Kept:* the local restrictions (indicial minors, $3/5$ and 224, $3/2$ and $5/2$, and $-7/16$ at order three). Also
  kept: the case $r=-2/3$, whose sinusoid route was not tested locally, and X151 L.
- *Modules:* the PlaceSpin family has 52 modules, 3,916 s elapsed and 2,803 s own; `PlaceSpinLiftDropVerify` alone
  takes 2,396 s. The names do not say which of these belong to the $r=-1$ global part.

**25, P5 version, against X313** ([route.md line 96](../X313/route.md#L96)):

- *Removed, for clock ends with an early pair:* J §3's divergent ratio-one partner comparisons; K (no first pair, no
  ordinary pole); L (mixed); M and N (the ordinary partners and their residue tests); O (real and nonreal); P
  (including $g=-1$, $B_2=0$); and Q ($d_0=33/16,3$). Q's exceptional ordinary tilt poles are needed only to make $f$
  regular for O. Once the ends die locally, nothing at ordinary places is needed. Without early pairs, J §3's
  appeal to X151 J is replaced by the 21 version of the lemma.
- *Kept:* the bounded branch (B1, the common compactness argument, $\rho=1$ bounded); C, D, H, I; the integer and
  fractional tests of J §2; and the classification of which ends occur.

Module families for 25:

| family | modules | elapsed s | own s |
|---|---|---|---|
| ClockOrdinaryPole | 54 | 9,954 | 434 |
| ClockProfile | 26 | 9,836 | 199 |
| ClockMixed | 34 | 950 | 133 |
| ClockCurveBranch | 28 | 889 | 357 |
| ClockDivergent | 13 | 1,840 | 1,570 |
| ClockEndBalance | 138 | 3,429 | 495 |
| ClockSpin | 32 | 908 | 136 |
| ClockCurveExclusion{Sinusoid, Spin, SpinEnd, Exceptional, Full} | 6 | 135 | 12 |

The first four rows form the safe core, about 21,600 s. All eight rows together are about 27,900 s. Part of
ClockEndBalance and ClockSpin also serves the bounded ends. Against X313's ledger
([price.txt](../X313/price.txt)): the groups X313 keeps, "25 bounded" (5,267 s) and "25 harmonic" (14,333 s), are
untouched. The saving lies in what X313's audit calls "the costly part which mere removal of general P6 cannot save".

**New cost.** One certificate per case: a guarded linear elimination, then one small Gröbner basis or Nullstellensatz
identity on 5–20 residual equations. Its size in Lean is not known. Generic $g$ needs $T$ symbolic, which is the
open part (§5).

**28.** Nothing changes. [X165's endpoint](../X165/endpoint.md) at one end with $Z$ free (order 2, $Q,C,M,N$) is
cheaper than Lemma E2. 28 has no $A,B$. A 28 double series restricted to an integral curve of $\partial$ is a
one-end single series, and with $QCMN$ alone that is still consistent at order 5 (dim 4 in the no-pair test). So 28
cannot inherit Lemma E2, and does not need to.

## 4. What this says about the structure (graded: heuristic, supported by the counts)

- **Why it works.** At each order each end brings three new jets and five equations (seven with $A,B$), so it leaves
  two (four) conditions on the shared real profiles. X151 J and X152 P impose only $Q,C$ above order one or two. The
  rows $M_m,N_m,A_m,\mathcal B_m$ for $m\ge2$ were never used at the end. The global identities (J1)–(J4) and (5),
  the product of sheets.md and the profile quadratics stood in for them. Imposed locally, they overdetermine the
  finitely many profiles within a few orders. Reality doubles the conditions, because the conjugate end must yield
  the same real profiles. That is why two ends close at order 4 in 21, where one end needs order 5 and all six rows.
- **Local or global.** The brief asked to decide early. The answer is local, in two versions: one end with an extra
  free variable (28), or two conjugate ends (21, 25). The compact curve plays no role at the end. It is still needed
  for the bounded branch, by the common compactness argument, which stays.
- **The resonances.** $g=-1$ (X312's $\mathcal L$ quadratic) and $g=-1/2$ (21's second branch) are where the free
  logarithmic coefficient appears. Locally they cost at most one extra order, not a global product.

## 5. Failures, gaps, unfinished runs

- **21 is complete for all $g$ modulo one prime** (§2), assuming $n=1$ in the final elimination. The early list of
  "untested large guards" came from the guarded elimination over $\mathbb Q$. Its pivots were huge rational
  constants, and its $T$-factors coincide with the ones found over $\mathbb F_p$. That list is superseded.
- **25 is shown at four values of $g$ only** ($4/49$, $9/25$, $-1/9$, $-1$), all at order 6. The same symbolic-$T$
  pipeline as for 21, `elimp.py 25a 6 QCMNAB +`, did not finish in 580 s on the workstation. $g=1/2$ (irrational
  $t_0$) was not run: my command for it was denied, and I did not retry it. Complex $g$ in 25 with $B\ne0$ is not
  covered, because the generic branch uses $T'=\pm T$. The reality of $g$ is not cheap in 25 unless $B=0$.
- **On the workstation, symbolic $T$ only worked over $\mathbb F_p$.** Singular `eliminate` on the full system ran
  over 590 s, msolve 0.11 refuses `-e` with 40 eliminated variables, and the guarded elimination over $\mathbb Q$
  swells. msolve on the residual works: under 2 s.
- **Primes.** 21 is done at two primes; everything in 25 uses one prime (65537). CLAIM level throughout. Only
  internal checks so far: the chart against X151 J at order one; the engines Singular and msolve on the same
  equations.
- **Not tested:** $r=-2/3$ in 21.
- **(E2) is an input.** Fractional exponents are excluded by the kept tests only below the orders where they were
  proved (X151: the first noninteger exponent at any order is $3/5$ or $3/2$, by the minor gcd in $R$). Logarithms
  are excluded by algebraicity in 21 and 25.
- **The value of $n$.** `gbp.py`, `gbx.py`, `gbt.py`, `resms.py` and `resms2.py` set $n=1$; `two21.py`,
  `two25.py`, `elimp.py` and `resid.py` keep $n$ symbolic. I did not prove that $n$ scales out. X151 J sets the row
  scales to one on the same grounds (its "chart check"). A spot check gives the same answers: two ends of 21 at
  order 4, $g=4/49$, are inconsistent for $n=1,2,7$, and at order 3 the dimension is 4 for both $n=1$ and $n=3$.

## 6. Next steps (time and resources)

1. **25 for all $g$ (cluster, about 1 h per prime).** Run `elimp.py 25a 6 QCMNAB +` with $T$ symbolic. On the
   workstation it is too slow, probably in `factor` of large contents. Then run `resms.py` on its residual, factor
   with `fac.py`, and test each factor with an all-pairs version of `gbt.py`. Use two primes, and also $g=1/2$ and
   complex $g$ (a second parameter $T'$).
2. **21 with $n$ symbolic** in the residual elimination (msolve timed out at 300 s with $n,h$ free), or a proof
   that $n$ scales out.
3. **The short form.** Find the few coefficient differences between the two ends that give the contradiction, in the
   way X165 uses two comparisons. That is the proof one would write and formalize.
4. **Referee.** Re-derive from X161's complex disk ([corner.py](../X161/corner.py)) rather than X162's exporter.
   That gives independence from the equations on.
