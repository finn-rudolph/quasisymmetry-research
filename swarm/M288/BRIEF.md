# M288 · The rows R.1–R.6 of the flat frontier as Lean-ready identities

## The problem

B4.5, the flat frontier of B4 (`cb833b77`, ACCEPTED in X186), reads its algebra from six structural
facts R.1–R.6, tabulated in [B4.5_E1b.md §0](../M280/proofs/B4.5_E1b.md#0-inputs). Today each one is
only an assertion of the referee's script [rows.py](../X186/review/rows.py), with no step list. Some
objects they need are not written down anywhere outside that script: the constant term $M_0$ of the
scaled transport, the weight-four part $C_4$ of the constraint, the rows $m_W$, $C_-$, $M_-$, and the
coefficients $c_s$, $c_w$ of R.6. M280 asks for them "as `ring`-level identities"
([expansions §9](../M280/proofs/B4.5_expansions.md#9-what-a-follow-up-mathematics-lane-must-still-expand),
item 2; [E1b §7](../M280/proofs/B4.5_E1b.md#7-lean-notes), last item).

Turn R.1–R.6 into exact identities that a Lean lane can state and prove without redoing the
algebra:

1. **The setting.** Give the list of hypotheses, precise enough to become the fields of a Lean
   structure: a commutative ring of coefficient functions and modes; derivations $T$, $X$;
   $D=in=\lambda^2$ central and constant; $P=T+\omega D$ on modes, acting as $T$ on coefficients;
   the coefficient rules ($T\rho=t\rho$, $Tb=gb$, $TA=0$, $Tp'=0$, $X\rho=z\rho\ell$, $Xa=-\ell ka$,
   free otherwise); the invertible elements; the definitions of $e,s,w,r_h$; the bracket
   $[X,P]=\ell kP+m_sD$ on the modes; the source rules ($P\sigma=-CD\sigma$, $Ph=p'\sigma/b$). For
   each hypothesis, say where B4.5 supplies it (J1, B4.1d, the flux property of $A$, the mode
   projection).
2. **The identities.** For each of R.1–R.6: the exact identity, with every coefficient explicit (in
   particular $M_0$, $M_-$, $C_4$, $C_-$, $m_W$, $c_s$, $c_w$ and the source terms), and a step list
   in which every step is one identity that a single `ring`, `linear_combination` or `field_simp`
   closes, with the intermediate quantities named and the hypotheses each step uses. Statements of
   the kind "bounded uniformly in $n$" become exact statements about polynomials in $\lambda$ and
   $\lambda^{-1}$ with $n$-free coefficients; "real" becomes "free of $D$".
3. **A program** that checks every step exactly and prints the explicit expressions in a form a Lean
   lane can paste. Where you can, take a route independent of rows.py's code path (not only
   rerunning it).

Where they lie on the way, close also the other algebraic inputs of B4.5 that rest on rows.py or
on a hand calculation: (4) from the strain equations in the orthogonal chart, (5), (6), $Ps$, $Pw$,
the source terms (15)–(16) of [sources.md](../X186/sources.md) with the coefficient $\widehat C$,
the $D$-degrees of the four transverse rows (E1a step 4), the $J$ pivots with $D$-free remainders
(E1a step 2, [E2b](../M280/proofs/B4.5_E2b.md) lines 34, 145, 212), the determinant of E1b Step 3,
and the source-derivative count $j_1=7$ of E1b §5 (a hand count today). Not in scope: the analytic
passage from B4.1d.5 to (4) with error classes (expansions §2, steps 1–3), and J2 (shear), which
needs a referee, not a lane.

## What is known

* **The rows and how E1b uses them.** [E1b §§0–1](../M280/proofs/B4.5_E1b.md) (variables, scaled
  $U=(y,d/\lambda,u/\lambda,e/\lambda^2,s/\lambda^3,h/\lambda)$, $W=w/\lambda^5$, coefficients,
  the table, Step 1). [rotation.md §1](../X186/rotation.md#1-the-rows) and
  [check §3](../X186/review/check.md#3-independent-metric-calculation) derive the rows; check §3
  gives the weight-five part of row one as $L=TC_5+C_5M_0+C_4M_1$. B4.5's statement of R is in
  [B4.5.md §2](../M280/proofs/B4.5.md#2-the-sub-companions). It lists the row orders as
  $5,5,6,7,8,9,10$, E1b as $(5,5,6,7,8,9)$: reconcile.
* **rows.py** (2.7 s) works with free symbols for all coefficient derivatives except the rules above,
  solves the metric equations for $Ty,Tu,Xy,Xd$, defines $Pe$, $Xe$, $Ps$ and the constraint by the
  bracket, and solves $Xh=r_h/A$, $Xs=(w-r_h/A)/A$ ($A\ne0$, J1.3). The weights are
  $(0,1,1,2,3,1,5,3)$ on $(y,d,u,e,s,h,w,r_h)$. Its identities therefore hold in the free
  differential setting, which is what a Lean statement wants.
* **First test** ([brief/sizes.py](brief/sizes.py), 7 s): after clearing denominators, the largest
  objects are the constraint (6) with 351 terms, the slow-factor identity with 306, and $Pw$ with
  224. The denominators are powers of $\rho$ and $b$ only, and $1+\eta$ in $\widehat S$.
  Coefficient derivatives have order at most 3. The sizes are within reach of `ring`; the work is
  the explicit forms and the step lists, not size.
* **The Lean style to follow.** The zero-pairing rows of 34 are stated in an abstract commutative
  ring with $T:R\to R$, a `Frame` with Leibniz rules and the bracket as a field, a `Rows`
  structure and inverse hypotheses (`Identities`):
  [ZeroJoinHighSystem.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighSystem.lean),
  [ZeroJoinHighSlow.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighSlow.lean). M280 found that
  these files do not transfer, because the pairing is zero there and the leading system differs
  ([expansions §10](../M280/proofs/B4.5_expansions.md#10-library-gaps-for-b45)). Use the style,
  not the content.
* **The referee of M280** is running. If `swarm/M280/REVIEW.md` exists, read it. A change it
  makes to E1b or to R overrides this brief.

## What is wanted, and what we learn

Files in `swarm/M288/`: one mathematics file with the setting and the step lists, the program
and its transcript, and `result.md`.

If it works, sub-companion R's algebra becomes routine Lean, and E1b's abstract "six rows" lemma can
be stated against explicit hypotheses. This lane expands accepted mathematics, so no counterexample
is sought. The risk is a mismatch between rows.py's symbolic conventions and the objects of
B4.5: a sign, a convention ($Td=e-\omega Dd$, $Xu=s+cB_0Dd$, $P$ acting on coefficients as $T$),
or a rule rows.py imposes that B4.5 does not supply. A mismatch in a fact that E1b or E2b uses
goes into your status line at once as `URGENT: GAP`. If an identity can be stated only with
hypotheses B4.5 cannot supply, we learn what R must additionally prove.

## Setup

Fable 5.2, effort xhigh. Cores 8-9, 3 GB, time limit 4 h. Repository main
checkout; write only in `swarm/M288/`. The cluster is available; nothing here should need it. A Lean
timing of the largest identity in a scratch file (`lean-pressure/README.md`) is welcome but not
required.

## Reading

E1b (whole file), rows.py, check §3, rotation §1, expansions §§2, 9, B4.5.md §2 (R and E1), and the
two Lean files above for the style. sources.md §2 only for (15)–(16).
