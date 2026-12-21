# M328 result: the short form of M297's divergent-end exclusion

**Headline.** For 21 a short form exists, and its reason is a symmetry. The two conjugate ends are one end with
complex jets and real profiles. That end has a reflection symmetry ρ, and the ρ-odd half of the coefficients forces
the ρ-fixed (reflection-symmetric) germ. On it each row gives one real equation per order. After explicit solves
with closed-form pivots, five plane curves remain in one profile and one resonant jet, $(b_{02},\,n^2X_2)$. They have
no common point for any $n$, unless $g$ is a root of one of ten small pivot polynomials. Those roots are closed one
by one at order 5. The open cost is the final certificate: the cofactor identity did not finish in any chart I
tried (§4), so **no Lean saving should be booked yet.** For 25, at two samples, the same structure holds, but $A$
and $\mathcal B$ are needed at orders 5–6 (§5).

| step (21) | evidence |
|---|---|
| Weil restriction: two ends = one complex end | exact: an invertible linear change of variables |
| ρ-parity of every coefficient part, both signs of $g$, order 5 | exact: polynomial identities over $\mathbb Q$ (`parity.py`) |
| the odd half forces Fix, order 5 | exact: triangular solves over $\mathbb Q[T,n]$ (`elim0.py 5 ± full`) |
| even solves and five curves over $\mathbb Q[g,\mu]$, $\mu=n^4$ | exact (`elim0.py`, `conv2.py`, `cmpsign.py`) |
| no common point for generic $g$, any $\mu$ | **exact**: Singular, reduced basis $\{1\}$ over $\mathbb Q(g)$ (37 s; 129 s in the first chart) |
| the exceptional $g$ are roots of pivots | CLAIM: elimination ideal $=(E(g))$ mod 65537 and 65521, in two charts (`ms5.py`) |
| every pivot root closed by the full system at order 5 | CLAIM: msolve UNIT, $n$ symbolic, both signs of $T$, two primes (`guard5.py`); exact over $\mathbb Q$ at $g=-1,-1/4$ (`guardq.py`) |

So M297's lemma for 21 holds in the readable form of §1, at CLAIM level as a whole: exact for generic $g$,
modular (two primes) for the exceptional set and its closure. Nothing here has been checked independently.

## 1. The statement for 21

Code: `swarm/M328/code/`. Scratch outputs: `scratch/M328_*` (regenerable; commands in §7).

**Setting.** M297's chart and rows (X162's Cartesian exporter, `reduced(raw(), width=6)`): Riccati $R$ and
$Q,C,M,N$ times $H^{2,3,2,4}$, $H=tZ$, $x=jnX$, $p=jnU$, $V=HY$, $X\to1$, $U\to0$, $V\to T$, $g=T^2\ne0$. No pairs,
zero shear (plateau rows). Unknowns through order 5: the jets $X_m,U_m,V_m$ ($m\le5$) and the 15 profiles.

**(a) One end suffices** (the brief's remark: right, and a tautology). M297 frees the jets at $\bar P$ ($j\to-j$,
$T'=\pm T$). Put $x=a+jb$ and $x'=a-jb$ for every jet. Then $(F(P)+F(\bar P))/2$ and $(F(P)-F(\bar P))/2j$ are the
real and imaginary parts of $F(a+jb)$ over $\mathbb Q[a,b,\text{profiles},T]$. The change is invertible, so the
two-end system *is* the one-end system with complex jets and real profiles. For $g<0$ put $T=j\tau$; then $T'=-T$ is
$\bar T$. Lean needs one expansion, with $i$ as a coordinate. (The same holds in 25 with the amplitudes complex.)

**(b) The reflection ρ.** Let ρ change the sign of $b_{11},c_{21},e_{31},e_{13}$ (the profiles odd in the second
cross-section variable) and of the imaginary parts of all jets. Every coefficient part is ρ-even or ρ-odd
(`parity.py`, order 5, no exception):

- **$g>0$:** $\mathrm{Re}\,R_m,\mathrm{Re}\,Q_m,\mathrm{Re}\,C_m,\mathrm{Re}\,M_m,\mathrm{Im}\,N_m$ are even, and the
  other parts odd.
- **$g<0$:** the same once the T-weight is included. $X_m,U_m$ have weight $m$ and $V_m$ weight $m+1$; a jet of
  weight $w$ is $j^w$ times a real number on the fixed locus. The even part then alternates with $m$.

ρ is complex conjugation composed with the reflection of the cross-section, which also reverses $j$. So it fixes
$j$ and is a symmetry of the single end. Odd parts vanish identically on $\mathrm{Fix}=\{$odd variables $=0\}$.

**(c) The odd half forces Fix** (exact, order 5, `elim0.py 5 + full`, the same for $-$). Every odd variable is
solved by an odd coefficient, with a pivot in $\mathbb Q[g]$:

| coefficient | solves | pivot |
|---|---|---|
| $\mathrm{Im}\,Q_0$; $\mathrm{Im}\,M_0$ | $b_{11}$; $c_{21}$ | $2n^2$; $12n^2$ |
| $\mathrm{Im}\,R_1,Q_1,C_1$ | $X_1,U_1,V_1$ (imag.) | $1$, $4g+1$, $1$ |
| $\mathrm{Im}\,Q_2,C_2$ | $U_2,V_2$ | $(2g-1)(4g+1)$; $(g+1)(2g-1)(6g+1)$ |
| $\mathrm{Im}\,M_2$; $\mathrm{Re}\,N_2$ | $X_2$; $e_{31}$ | $1$; $3$ |
| $\mathrm{Im}\,R_3,C_3$; $\mathrm{Im}\,M_3$; $\mathrm{Re}\,N_3$ | $X_3,V_3$; $U_3$; $e_{13}$ | $1$, $7g+1$; $1$; $1$ |
| $\mathrm{Im}\,R_m,Q_m,C_m$, $m=4,5$ | $X_m,U_m,V_m$ | $1$, $4g+1$, $1$ |

Each solution is an odd polynomial in the odd variables not yet solved: the equations are odd and the pivots even.
The last one solved is therefore $0$, and back-substitution gives $0$ for all of them. The remaining odd parts then
vanish identically. The residual equals, term for term, the one computed on Fix directly.

**Why one real part per row and order suffices** (the brief's observation, with its reason). On Fix the odd half
vanishes identically. So the "wrong half" is weak: the whole reflection-symmetric family satisfies it (the brief's
dim 10). The "right half" is the even half, which is the whole system on Fix. For imaginary $T$ the alternation in
$m$ is the T-weight.

**(d) The even solves** (exact; the *jet chart*, `PROTECT=X2r elim0.py 5 + fix`). In this order each coefficient
solves one unknown. The new pivot factor is listed; every pivot is a product of earlier factors and the new one, up
to units and powers of $n$ (full list in `scratch/M328_elim0_N5_+_fix_x2.log`).

| coefficient | solves | new pivot factor |
|---|---|---|
| $\mathrm{Re}\,Q_0$; $\mathrm{Re}\,M_0$ | $b_{20}$; $c_{30}$ | — |
| $\mathrm{Re}\,R_1,Q_1,C_1$ | $X_1,U_1,V_1$ | $4g+1$; $2g+1$ |
| $\mathrm{Re}\,M_1$; $\mathrm{Im}\,N_1$ | $I_2$; $\mathrm{pp}$ | $g+1$; $2g-1$ |
| $\mathrm{Re}\,Q_2,C_2$ | $U_2,V_2$ | $6g+1$ |
| $\mathrm{Re}\,M_2$; $\mathrm{Im}\,N_2$ | $c_{12}$; $e_{22}$ | $14g+1$ |
| $\mathrm{Re}\,R_3$; $\mathrm{Re}\,Q_3$; $\mathrm{Re}\,C_3$ | $X_3$; $I_4$; $V_3$ | $7g+1$ |
| $\mathrm{Re}\,M_3$ | $U_3$ (the resonant jet, $S=3$) | $362g^4-15g^3+33g^2-25g-3$ |
| $\mathrm{Re}\,R_4,Q_4,C_4$ | $X_4,U_4,V_4$ | $2g^2+21g+2$ |
| $\mathrm{Re}\,R_5,Q_5,C_5$ | $X_5,U_5,V_5$ | $6g^2+115g+10$ |

$\mathrm{Re}\,C_0$, $\mathrm{Im}\,N_0$ and $\mathrm{Re}\,R_2$ vanish identically after $\mathrm{Re}\,Q_0$.
$e_{40},e_{04},\mathrm{pp}_2$ never appear separately ($e_{22}$ absorbs the brief's combination $u$). The Riccati
resonant jet $X_2$ stays free.

**(e) What remains.** Five conditions in $b=b_{02}$ and $Y=n^2X_2$, over $\mathbb Q[g,\mu]$, $\mu=n^4$:

| curve | terms | degree in $g,\mu,b,Y$ | digits |
|---|---|---|---|
| $\mathrm{Im}\,N_3$ | 118 | 15, 1, 3, 2 | 11 |
| $\mathrm{Re}\,M_4$ | 127 | 16, 1, 3, 2 | 11 |
| $\mathrm{Im}\,N_4$ | 254 | 20, 1, 4, 2 | 15 |
| $\mathrm{Re}\,M_5$ | 533 | 26, 2, 5, 3 | 21 |
| $\mathrm{Im}\,N_5$ | 533 | 26, 2, 5, 3 | 21 |

$\mathrm{Im}\,N_3$ and $\mathrm{Re}\,M_4$ are cubics with the same support $\{1,b,b^2,b^3,Y,bY,b^2Y,Y^2\}$, and $\mu$
enters them only in the constant term. In the natural reading, **the residual unknowns are the free data of the
regular singular end: the profile $b_{02}$ left by $Q_0$ ($b_{20}-b_{02}=3g+\tfrac12$) and the Riccati resonant jet
$X_2$.** The first chart I used kept $(b_{02},nI_4)$ and solved $X_2$ from $\mathrm{Re}\,Q_3$. Its curves are
larger (170–726 terms, $g$-degree up to 35, 26 digits) and add the pivot $28g^2-21g-8$. The brief's $(W,u)$ is a
third chart. For $g<0$ the curves are the same polynomials in $g$ (`cmpsign.py`, up to sign), so one system covers
every real $g\ne0$.

**(f) No common point.**

- *Generic $g$, exact.* Over $\mathbb Q(g)$, with unknowns $\mu,b,Y$, the reduced Gröbner basis of the five curves
  is $\{1\}$ (Singular, 37 s). For all but finitely many complex $g$ there is no solution for any $\mu$, not even
  a complex one.
- *All $g$, CLAIM.* The elimination ideal in $\mathbb F_p[g,\mu]$ (with $g\mu\ne0$) is principal, at 65537 and
  65521, with the same factor pattern at both primes:
  $$E(g)=(g+1)^7\,(362g^4-15g^3+33g^2-25g-3)\,(7g+1)^2 .$$
  In the first chart it is $(g+1)^7(362g^4-\dots)(28g^2-21g-8)^3$. $\mu$ does not occur, so there is no exceptional
  $n$. Every factor is a pivot of (d).
- *The guards, CLAIM.* At every root of $2g-1$, $g+1$, $14g+1$, $2g+1$, $4g+1$, $6g+1$, $7g+1$,
  $362g^4-15g^3+33g^2-25g-3$, $6g^2+115g+10$, $2g^2+21g+2$ (and of $28g^2-21g-8$, for the first chart), the full
  system is inconsistent: all parts, order 5, $n$ symbolic, both signs of $T$, msolve UNIT at two primes for each
  polynomial with roots there (`scratch/M328_guards5.log`, about 3.5 s per test). Control: order 4 at $g=-1/2$ is
  consistent (M297's dim 3).
- *Two guards exactly.* At $g=-1$ ($\tau=\pm1$) and $g=-1/4$ ($\tau=\pm\tfrac12$), where $T=j\tau$ is rational, the
  full system at order 5 with $n$ symbolic has Gröbner basis $\{1\}$ over $\mathbb Q$ (`guardq.py`: unit-pivot
  elimination over $\mathbb Q$, then Singular; a few seconds each). This is **exact**. The residuals have 9 and
  5 equations.

**Exceptional $(g,n)$:** only the roots of these pivot polynomials, for every $n$, and all of them are closed. There
is no exceptional $n$.

## 2. The referee's question: which coefficients at order 4, and what all $(g,n)$ need beyond

- **Order 4, generic $(g,n)$:** $\mathrm{Im}\,N_3$, $\mathrm{Re}\,M_4$, $\mathrm{Im}\,N_4$. They come after
  $\mathrm{Re}\,M_{0..3}$, $\mathrm{Im}\,N_{1,2}$ and $\mathrm{Re}\,Q_3$ have solved
  $c_{30},I_2,c_{12},U_3,\mathrm{pp},e_{22},I_4$. In the first chart their elimination ideal in
  $\mathbb F_{65537}[g,\mu]$ is $E(g)\cdot D_4(g,\mu)$, with $D_4$ irreducible of bidegree $(11,132)$ and 1,658 terms
  (one prime). So **order 4 leaves a whole curve $D_4(g,\mu)=0$ in the parameter plane**, not a finite set. Example:
  at $g=4/49$ with $n$ symbolic the full system at order 4 is consistent (NOT UNIT), while at $n=1$ it is
  inconsistent (M297's entry; the brief's test).
- **Beyond order 4.** $\mathrm{Re}\,M_5$ cuts this to $E(g)$ times a zero-dimensional ideal (the brief's
  $f_{30}\cdot J$). $\mathrm{Im}\,N_5$ removes the remaining points. Off Fix, $\mathrm{Im}\,N_5$ is linear in
  $e_{31},e_{13}$ and the imaginary part of $U_3$. So it needs the reflection lemma (c), with its odd parts
  $\mathrm{Im}\,M_0,\mathrm{Im}\,M_2,\mathrm{Re}\,N_2,\mathrm{Im}\,M_3,\mathrm{Re}\,N_3$. The brief's half system
  lacked exactly this. **The complete statement for all $(g,n)$:** Riccati and $Q,C$ (both parts) through order 5,
  the even parts of $M_0..M_5$ and $N_0..N_5$, and those five odd parts.

## 3. What the companions must still supply (unchanged from M297)

Integer exponents with the kept fractional tests ($3/5$ and 224, $3/2$ and $5/2$); zero shear (X151 J's $H=0$ at
order one); the reality of $g$ (X151 J's order one; ρ needs $T$ real or imaginary); and the bounded branch. No
ordinary place and no global identity are used.

## 4. Size in characteristic 0, and what failed

- **The reduction is small and exact.** It is 40 solves (19 odd, 21 even), with every pivot a product of ten small
  factors.
  After substitution the equations stay under 550 terms (jet chart). The order-5 elimination takes 12 s on Fix
  over $\mathbb Q[T,n,h]$, and 54 s for the full system with the odd half.
- **The final certificate is the expensive part, and I did not obtain it.** These were measured (cores 12–13):

  | computation | chart | result |
  |---|---|---|
  | msolve `-e`, elimination ideal mod $p$ | jet / first | 0.5 s / 2.3 s; basis of 9 / 10 elements, $g$-degree $\le17$ |
  | Singular std over $\mathbb Q(g)$ | jet / first | $\{1\}$ in 37 s / 129 s |
  | Singular std plus `reduce` of $E$, $g$ a variable, over $\mathbb Q$ | first | unfinished at 1800 s |
  | Singular `lift` of $E$ over $\mathbb F_{65537}$, $g$ a variable | jet / first | unfinished at 420 s (1.7 GB / 1.0 GB) |
  | Singular `lift` of 1 over $\mathbb Q(g)$ | jet | unfinished at 300 s |
  | resultant chain over $\mathbb Q$ (`reschain.py`): $\mathrm{Res}_\mu$ against $\mathrm{Im}\,N_3$ | jet | 216–1,034 terms, $g$-degree 29–52, $(b,Y)$-degree up to $(6,4)$; under 0.1 s |
  | then $\mathrm{Res}_Y$ of $(\mathrm{Re}\,M_4,\mathrm{Im}\,N_4)$ and of $(\mathrm{Re}\,M_4,\mathrm{Re}\,M_5)$ | jet | 1,618 and 2,951 terms, $g$-degree 147 and 212, $b$-degree 11 and 14; common content of $g$-degree 87 |
  | then $\mathrm{Res}_b$ (expected $g$-degree about 2,000) | jet | unfinished at 350 s |

  So a cofactor identity $E(g)=\sum a_if_i$, the natural Lean object, is not small, and its size was not measured.
  The curve coefficients are irreducible polynomials in $g$ of degree up to 26 (jet chart) or 32 (first chart). The
  size grows at the elimination of the two unknowns, not in the reduction: in a resultant chain the $g$-degree goes
  from about 50 to about 200 (after $Y$) and to about 2,000 (after $b$). A univariate certificate of degree about
  2,000 in $g$ is far from "short".
- **What might still work** (not tried): (i) eliminate $\mu$ by hand, since $\mathrm{Im}\,N_3$ and $\mathrm{Re}\,M_4$
  are linear in it with coefficients in $g$ alone, then run a resultant chain in $(b,Y)$ over $\mathbb Q[g]$;
  (ii) msolve's 9-element elimination basis with cofactors, computed modularly and reconstructed; (iii) a
  certificate per $g$-interval instead of a polynomial identity (a sign argument), if the curves have few real
  branches.

## 5. 25 at order 6 (samples only; one prime, CLAIM)

`weil25.py 6 QCMNAB +` (26 s) builds M297's all-pairs system (pairs $(1,1),(2,2),(3,1),(3,3)$, growing and
opposite, free amplitudes) as one end with complex jets and complex amplitudes. `e25.py` runs mod 65537.

- **Parity.** With the imaginary parts of all eight amplitudes odd, every part of $R,Q,C,M,N,A,\mathcal B$ through
  order 6 is ρ-even or ρ-odd (`par25.py`). The opposite (3,1) amplitude first appears in $N_5$.
- **$g=4/49$, $n$ symbolic.** All parts: UNIT (msolve 98 s); this is M297's sample, now with $n$ symbolic. On Fix
  (48 even parts): UNIT (93 s), with 8 conditions left after unit-pivot elimination: $\mathrm{Re}\,M_3$,
  $\mathrm{Im}\,N_4$, $\mathrm{Re}\,M_5$, $\mathrm{Re}\,A_5$, $\mathrm{Re}\,\mathcal B_5$, $\mathrm{Re}\,M_6$,
  $\mathrm{Im}\,N_6$, $\mathrm{Re}\,\mathcal B_6$. The even half with the odd variables free: unfinished (300 s).
- **$g=9/25$, $n$ symbolic.** On Fix: UNIT (93 s), with the same 8 conditions.
- **Which rows (slice $n=1$, $g=4/49$, on Fix):** $QCMNA\mathcal B$ UNIT; $QCMN$ consistent (5 conditions in 8
  unknowns); $QCMNA$ consistent (6 in 8). $QCMN\mathcal B$ reduces to the same msolve input as $QCMN$ (identical
  sha256): on Fix, $\mathcal B$'s even parts only solve variables of their own unless $A$ is present.
  **So $A$ and $\mathcal B$ are both needed, $A$ at order 5 and $\mathcal B$ at orders 5 and 6.** (With $n$
  symbolic, $QCMN$ and $QCMNA$ were unfinished at 240 s.)
- **Deletion filter** (slice $n=1$, $g=4/49$, on Fix): $\mathrm{Re}\,M_3$ is redundant. The other seven are each
  necessary: $\mathrm{Im}\,N_4$, $\mathrm{Re}\,M_5$, $\mathrm{Re}\,A_5$, $\mathrm{Re}\,\mathcal B_5$,
  $\mathrm{Re}\,M_6$, $\mathrm{Im}\,N_6$, $\mathrm{Re}\,\mathcal B_6$.
- **Reflection lemma in 25** (slice $n=1$, $g=4/49$, order 5). The full system is consistent there (control: NOT
  UNIT, as M297). Adding $L\cdot s=1$, for a random linear form $L$ in the odd variables still free, gives UNIT. So
  at this sample the full system forces Fix, with high probability (one random $L$).
- **Not run:** $g=-1$, $1/2$, $g<0$ and complex $g$, which need the sign-$-$ build and a second parameter; any $g$
  symbolically; a second prime.

## 6. The two answers for the user

**(a) Is M297, in this form, a conceptual simplification?** For 21, yes. The lemma becomes: *at one divergent
full-speed end with real profiles, the reflection-odd coefficients force the reflection-symmetric germ. On it, the
even coefficients of $M_0..M_5$ and $N_0..N_5$ leave five plane curves in the free data $(b_{02},n^2X_2)$ with no
common point, unless $g$ is a root of one of ten explicit pivots, each of which is closed at order 5.* That replaces
the two-end Gröbner basis and explains why one real part of each row matters. For 25 the same structure is present
at two samples: the parity, Fix forced at order 5, and a fixed-locus contradiction from 7 conditions. But $A$ and
$\mathcal B$ are needed at orders 5–6, and nothing is shown for all $g$.

**(b) Can its Lean form beat about 21,600 s?** An estimate, not a promise.

- *Expansion, 21.* $R,Q,C,M,N$ through order 5 at one end: as complex series with generic jets they have 706, 2,402,
  6,586 and 6,727 terms (`scratch/M328_weil5.log`). ClockOrdinaryPoleDivergentCheck expands $Q_2,C,M,N$ through
  orders 6/3 with four oscillator modes and records at most 8,417 s. Its plan module
  (ClockOrdinaryPoleDivergentPlan) ends with a univariate elimination of degree 8 and 11 in $\Delta$, which is small.
  So the expansion and rule application very likely dominate that module; this comes from reading the plan, not
  from a measurement. 21's expansion is comparable ($N$ two orders deeper, $M$ one less, no oscillators).
  **Estimate: 2,000–8,000 s for expansion plus solves**, within a factor of 2–3. Basis: the 8,417 s module and the
  term counts.
- *Certificate, 21.* Unknown, and possibly the larger part (§4). 21 would replace at most PlaceSpin's 3,900 s,
  which is about what the expansion alone may cost. **No saving should be booked for 21 now.**
- *25.* The fixed-locus form needs $A$ and $\mathcal B$ at orders 5–6 with four pairs. In my build, the order-6
  coefficients per part have about 8,600 ($A$), 10,000 ($\mathcal B$), 23,400 ($M$) and 32,500 ($N$) terms. That
  is several times the expansion of the 8,417 s module, before any certificate. **Estimate: about $10^4$ s for the
  expansion alone, within a factor of 3**, which is comparable to the 21,600 s it would replace. In this form the
  K–Q saving in 25 should not be booked.

## 7. Reproduction (repository root)

```
swarm/sw run M328 swarm/M328/code/weil.py 5 QCMN +          # and -; 5 s each
swarm/sw run M328 swarm/M328/code/parity.py scratch/M328_weil_N5_QCMN_+.pkl          # and _-.pkl
swarm/sw run M328 swarm/M328/code/elim0.py 5 + full         # 54 s; also 5 - full, 5 + fix, 4 + even
PROTECT=X2r TAG=_x2 swarm/sw run M328 swarm/M328/code/elim0.py 5 + fix                 # the jet chart, 12 s
swarm/sw run M328 swarm/M328/code/conv2.py scratch/M328_elim0_N5_+_fix_x2.pkl X2r 2  # curves over Q[g,mu]
swarm/sw run M328 swarm/M328/code/coefs.py scratch/M328_elim0_N5_+_fix.pkl N3i,M4r,N4i,M5r,N5i  # first chart
swarm/sw run M328 swarm/M328/code/cmpsign.py scratch/M328_elim0_N5_+_full.pkl scratch/M328_elim0_N5_-_full.pkl
swarm/sw run M328 swarm/M328/code/sing_qg.py scratch/M328_elim0_N5_+_fix_x2_bJ.pkl N3i,M4r,N4i,M5r,N5i  # 37 s
swarm/sw run M328 swarm/M328/code/ms5.py scratch/M328_elim0_N5_+_fix_x2_bJ.pkl N3i,M4r,N4i,M5r,N5i 65537  # and 65521
swarm/M328/code/guardall.sh 5 <primes = 1 mod 4 below 65537, comma-separated>      # all guards, ~3 min
swarm/sw run M328 swarm/M328/code/weil25.py 6 QCMNAB +      # 26 s
swarm/sw run M328 swarm/M328/code/e25.py scratch/M328_weil25_N6_QCMNAB_+.pkl 2/7 65537 fix [rows]
  # env: NVAL=1 (slice), MAXORD=5, DROP=<labels>, mode all|even|fix|lemma
```

## 8. Unfinished runs, pending requests, next steps

- Unfinished (not results): `sing_E.py` (1800 s), `sing_lift.py` (420 s, both charts), `sing_qlift.py` (300 s),
  `reschain.py`'s last resultant (350 s), 25
  on Fix with $QCMN$ or $QCMNA$ and $n$ symbolic (240 s), 25's even half with the odd variables free (300 s). No
  cluster request is pending.
- **The certificate (most important).** Options i–iii of §4. On the cluster: Singular `lift`, or msolve with a
  modular reconstruction of the cofactors, 1–4 h, 32–64 GB. This decides the Lean question for 21. First test the
  command on the four-curve system at a fixed $g$.
- **Exact guard closure.** $g=-1$ and $-1/4$ are done (`guardq.py`). The other rational roots
  ($g=1/2,-1/2,-1/6,-1/7,-1/14$) have irrational $T$ and need $\mathbb Q(\sqrt{\pm g})$ in the same elimination,
  about 1 min each. The quartic and quadratics need number fields of degree up to 8.
- **25.** The reflection lemma symbolically; the jet chart (keep $X_2$ and the amplitudes); $g=-1$, $1/2$, $g<0$,
  complex $g$ (with $T,T'$ as two parameters); then $g$ symbolic, on the cluster. About 2 h on the workstation for
  the samples.
- **A Lean pilot**: expand $N$ through order 5 alone, to calibrate the estimate in §6(b).
- For the rules: nothing is wrong. `swarm/sw run` with `&` inside a Bash call dies with the call. Background runs
  need the tool's own background mode, which the workflow notes could say.
