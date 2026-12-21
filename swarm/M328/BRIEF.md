# M328 · The short form of M297's local exclusion of the divergent full-speed end

**Round R25** ([aim](../../rounds/R25/aim.md)): a conceptually simpler proof of `QS.PressureRigidity` and a faster,
lighter Lean build. Follows [M297](../M297/result.md) and its referee.

## The problem

M297 decides the divergent full-speed end locally. At the end $P$ ($x\to Jn$, $D\log k\to-Jn$, $Y\sim t_0k$,
$g=t_0^2\ne0$) and its conjugate end $\bar P$, Riccati and the P5 reductions have no common integer-exponent
solution with common real profiles and zero shear. Its evidence is a modular Gröbner basis of up to about a hundred
equations: correct (the referee re-derived the system independently), but unreadable, and of unknown Lean cost.
Find the short form.

1. **21, the main aim.** Take M297's two-end system for 21: Riccati and $Q,C,M,N$, no pairs, zero shear, $T'=\pm T$.
   Prove it inconsistent for every real $g\ne0$ and every real $n\ne0$. The form to aim for is that of
   [X165's endpoint](../X165/endpoint.md): say which coefficients (row, order, end, or real or imaginary part) solve
   which unknowns, with the pivots in closed form; list the few conditions that remain; and give an exact
   characteristic-0 reason why they have no common zero. Name every exceptional $(g,n)$ and close it. The
   referee's question is which few coefficients of $M_m,N_m$ give the contradiction at order 4. Answer it, and say
   what the statement for all $(g,n)$ needs beyond order 4.
2. **25 at order 6, if time allows.** Do the same for M297's all-pairs system: all six rows, pairs $(1,1),(2,2),(3,1),(3,3)$
   growing and opposite with free amplitudes. Keep $n$ as a parameter, and include complex $g$ if you can. At the
   least, find at samples which coefficients carry the contradiction, and whether $A$ and $\mathcal B$ are needed,
   and at which orders. The Lean question below turns on this.
3. **If no short form exists:** measure the size of a characteristic-0 certificate for 21: pivot order, chart
   choice, coefficient growth. Report it before anyone promises a Lean saving.
4. **In every case, two answers for the user.** (a) Is M297, in this form, a conceptual simplification of the
   divergent-end parts of 21 and 25? (b) Can its Lean form beat the roughly 21,600 s of 25's divergent-end modules
   that it would replace? Give an estimate with its basis, not a promise.

Not in scope: closing 21's six guard polynomials in M297's present form, and the cluster run of 25 for all
$(n,g)$.

## What is known

- **The system.** Its chart, rows and lemma are in [M297 result.md](../M297/result.md) §1, with the code in
  `swarm/M297/code/`: `local.py`, `series.py` and the guarded elimination over $\mathbb F_p[T,n,h]$ in `elimp.py`.
  The referee's independent chart $s=1/k$ on X161's rows is `swarm/M297/review/code/chart_s.py`, with the fast
  sampler `two_s.py` (`ELIM=1`). Both derivations give the same rows ([REVIEW](../M297/REVIEW.md) V1).
- **$n$ is a parameter, not a scaling** (REVIEW V1, `weights.py`). After $W=nI_2$ it enters only through
  $\mu=n^4$ (`ndep.py`). In 25, order 5 is consistent at $g=4/49$ with all pairs, and in the subcases without the
  first pair on a finite $n$-locus (REVIEW V4, E1).
- **What the full computation gives for 21, mod 65537** (REVIEW V3). At order 5 the residual is nine equations in
  $T,n,e_{22},e_{04},I_2,\mathrm{pp}_2$. With $\mu$ symbolic it eliminates to $f_{30}(T)$ alone
  (`resms_mu.py`). Every factor of $f_{30}$ is a guard. The guards fail at order 5, for every $n$ except six
  guard polynomials, which were tested at $n=1,2,3$ only. At order 4 and $n=1$ the residual leaves a polynomial
  of degree 294 in $T$. The two-end system is consistent at $g=-1/2$ at order 4 (dim 3; M297's table), so order 4
  decides only generic $g$.
- **Conjugate end and reality.** This is the brief writer's remark; check it. M297 frees the jets at $\bar P$.
  That system is equivalent, by a linear change of variables, to one end with complex jets and real profiles,
  with each coefficient split into real and imaginary parts. In the truth the jets at $\bar P$ are conjugate, so
  $\bar P$ adds nothing beyond "the profiles are real". A Lean proof would then need one expansion, with $i$ as a
  coordinate (as [ClockDivergentCode](../../lean-pressure/QS/Lib/ClockDivergentCode.lean) already has), not two.
  In 25 with complex $g$, $\mathrm{Re}\,T$ and $\mathrm{Im}\,T$ become two real parameters.
- **First test of this brief.** It was run in $\mathbb F_{65537}$ and checked internally only, so it is CLAIM
  level. Log: [brief/first_test.txt](brief/first_test.txt). Scripts: `brief/`.
  - *One real part per row and order.* For each coefficient take $\mathrm{Re}=(F(P)+F(\bar P))/2$ and
    $\mathrm{Im}=(F(P)-F(\bar P))/2j$. Keep $R,Q,C$ and run a deletion filter on the 20 real parts of
    $M_0..M_4,N_0..N_4$. Six samples were run, $g>0$ and $g<0$ with $n=1,2,3,5$. At each, 8 parts suffice.
    For real $T$ they are $\mathrm{Re}\,M_{2,3,4}$ and $\mathrm{Im}\,N_{0..4}$ ($\mathrm{Re}\,M_1$ can replace
    $\mathrm{Im}\,N_0$). For imaginary $T$ the choice of part alternates with $m$. The other half is consistent
    with $R,Q,C$ at order 4 (dim 10). At order 3 the dimensions are 13 for $R,Q,C$, 7 with the right half, 10 with
    the other half, and 4 with both.
  - *Two unknowns.* Run M297's guarded elimination with $T$ and $n$ symbolic, on $R,Q,C$ in full and the right
    half only (`brief/elimpar.py`). The residual is $\mathrm{Im}\,N_3$, $\mathrm{Re}\,M_4$, $\mathrm{Im}\,N_4$, and
    at order 5 also $\mathrm{Re}\,M_5$. The variables $e_{22},e_{04},\mathrm{pp}_2$ enter only through
    $u=e_{22}-\tfrac32e_{04}+\tfrac18\mathrm{pp}_2$. So these are plane curves in $(W,u)$, of degrees $(4,2)$,
    $(4,2)$, $(5,2)$ and $(6,3)$, with coefficients in $T$ and $\mu$. At order 4, $T=2/7$ and $n=1$, the three
    curves have no common point (msolve UNIT). The $T$-degrees (40–66) include the pseudo-division by guards.
  - *Order 5, all $(g,n)$.* The elimination ideal of the four curves in $\mathbb F_p[\mu,T]$ is
    $f_{30}(T)\cdot J$. Here $f_{30}$ is M297's polynomial (the same factors and multiplicities), and $J$ is
    zero-dimensional; the 19 generators have degree 64 in $T$ and 34 in $\mu$. So the half system already decides every $(g,n)$ except the roots of $f_{30}$ and finitely many
    points $(\mu,T)$.
- **Lean calibration.** These are measured costs of similar checks.
  - Reduced row sizes: $Q$ 48, $C$ 269, $M$ 881, $N$ 2,392, $A$ 5,817 and $\mathcal B$ 16,964 terms.
  - [ClockOrdinaryPoleDivergentCheck](../../lean-pressure/QS/Lib/ClockOrdinaryPoleDivergentCheck.lean) checks $Q_2,C,M,N$
    through order 6 in $M$ and 3 in $N$ at a divergent end, with an elimination in $\Delta$
    ([CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md) §25). It has an 8,417 s recorded maximum and no
    uniform measurement.
  - [ClockDivergentCheck](../../lean-pressure/QS/Lib/ClockDivergentCheck.lean) projects two raw quartic rows
    through order 3 by `decide +kernel`. It takes 1,556 s with a 39 GB peak ([M273 modules.tsv](../M273/modules.tsv)).
  - The 21,600 s are the families ClockOrdinaryPole, ClockProfile, ClockMixed and ClockCurveBranch, as an upper
    bound with overlap ([M297 result.md](../M297/result.md) §3). Most of it is three modules: the 8,417 s above,
    ClockProfileSteps (7,204 s, a timeout) and ClockProfileIdentity (1,979 s, an error; 10,621 s recorded).
  - 21 alone would replace at most the PlaceSpin family's 3,900 s.

## What is wanted, and what we learn

Write the short form as a statement with a proof: the solves, the remaining conditions and an exact certificate
in characteristic 0, over $\mathbb Q[T,\mu]$ or $\mathbb Q[g,\mu]$ with explicit guards. Give the size of every
object (terms, degrees, digits). Where only $\mathbb F_p$ is reached, use two primes; that is CLAIM level. Name the
natural meaning of $u$ and $W$ in X151's or X152's notation if they have one. Also say why one real part per row
and order suffices; a reason, not only the observation, is what makes the form readable.

- **If it works,** M297's lemma becomes "at one divergent full-speed end with real profiles, a few real
  coefficients of $M,N$ give plane curves in two unknowns with no common point". That is the conceptual
  simplification, and the certificate is the Lean object. 21 and 25 are already proved, so no counterexample can
  appear. The question is what of the old case tree must stay. Name the exceptional $(g,n)$ that the short form
  leaves, and the inputs the companions must still supply: integer exponents with the kept fractional tests,
  zero shear, reality of $g$ in 21, and the bounded branch.
- **If it fails** (no small set of conditions, or a certificate in characteristic 0 too large to check), then M297 is
  not a Lean saving in this form, and the K–Q saving in 25 should not be booked. Report the measured sizes and
  where they grow.
- **The Lean estimate.** It has two parts: the expansion of the needed coefficients at one end (rows, orders,
  pairs), and the final certificate. Use the calibration above. Find out which of the two dominates in
  ClockOrdinaryPoleDivergentCheck, from its plan module, or from a cluster measurement if you need one. A small
  Lean pilot is welcome but not required.

## Setup

Repository (main checkout), Opus xhigh, cores 12-13, 3 GB, 3 h. You have the cluster
([rules/CLUSTER.md](../../rules/CLUSTER.md)). Lanes beside you are Lean proof lanes. None touches M297 or the 21/25
divergent ends. Do not edit `swarm/M297/`: copy what you need.

## Reading

- [M297 result.md](../M297/result.md) §§1–2, with the code named above.
- [REVIEW](../M297/REVIEW.md) V1 and V3, for the system and the role of $n$.
- [X165 endpoint.md](../X165/endpoint.md), the shape of a short form.
- [brief/first_test.txt](brief/first_test.txt).
- [CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md) §25 and the two Lean modules named above.
