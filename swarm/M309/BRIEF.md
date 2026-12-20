# M309: the strict hierarchy at zero transform, one order up, against Grad–Shafranov

## Problem

Work at zero axis transform, $n=w_0/g=0$, on the circle fibre with all data constant along the axis. Use the
conventions of [X162 `disk.md`](../X162/disk.md) (`b29712d1`). "Strict" is M278's notion
([M278 result §1](../M278/result.md#1-the-notion-of-a-fourth-order-jet)): the jet plus solvability of every radial
equation whose right side reads only the jet's data, with the higher profile coefficients existential.

M294 settled strict P5 at $n=0$ (verdict 9 in [`swarm/M294/REVIEW.md`](../M294/REVIEW.md)). If $j_2\ne0$, a strict
P5 jet on the circle fibre has $k=1$, $\sigma=0$, $f_2=b_{11}=0$, $3b_{20}-b_{02}=2$ and
$\mathrm{pp4}=-j_2^2(16b_{20}-17)/2$. Its free data are $b_{20}$, $b_3$ (4 coefficients), $b_4$ (5), $f_3$ and $f_4$.
Grad–Shafranov at $\iota(0)=0\ne\iota'(0)$ leaves no free shape data, and it is up-down symmetric.

**Question.** At P6, add the $m=5$ terminal rows $c_{50},\dots,c_{54}$, with $b$ through 5, $\beta$ through 4 and
$I_6,j_4$. Add the radial equation at degree 6, and at degree 7 where it is a condition (see below). Which of $b_3$,
$f_3$, $b_4$, $f_4$, $b_5$ and the profiles get fixed? Is the result the set of Boozer-disk truncations of
axisymmetric Grad–Shafranov equilibria with $\iota(0)=0\ne\iota'(0)$, or is it larger? If P6 leaves more freedom
than Grad–Shafranov, go up an order (P7) as far as the time allows.

This is M278 open question 3 at $n=0$, in the QS form the user chose: does the strict hierarchy converge to
Grad–Shafranov, or does it stay larger than the truncations of actual equilibria?

## What is known

- **Strict notion at $n=0$** (M294 verdict 1): degree by degree, $D\beta_d=$ an $l$-independent right side once the
  lower degrees hold. Solvable iff the right side vanishes, and then $\beta_d$ is a free constant. M294 checks the
  formulas through degree 5: lane [`radial0.py`](../M294/radial0.py) and the referee's
  [`review/circle_mine.py`](../M294/review/circle_mine.py) §1. That section is sympy with exact $\theta$-means and
  is easy to carry to degrees 6 and 7.
- **Circle-fibre induction and constants through $m=4$** (M294 verdict 6, M278 §3.2):
  [`review/circle_mine.txt`](../M294/review/circle_mine.txt). $c^{(m)}_0=\frac{mk}{m+1}f_m'+\dots$, so with
  constant data every row is an algebraic equation. $I_4$ and $\beta_2$ come from $m=3$, $\beta_3$ from $m=4$
  (determinant $9/625$).
- **Engine:** the M294 referee's second engine [`review/x87_n0.py`](../M294/review/x87_n0.py), X87's `Geometry`
  ([`swarm/X87/boozer.py`](../X87/boozer.py)) with sources at $n=0$ and a circle axis ring. X87 names the
  coefficients of $b$ `b20 b11 b02`, `c30 c21 c12 c03`, `e40…e04`, `g50…g05`. Mind the clash with the row names
  $c_{mj}$: the "$b_{21},b_{03}$" of the prediction are X87's `c21, c03`.
- **Grad–Shafranov at $\iota(0)=0$:** [`review/gs_free.py`](../M294/review/gs_free.py) gives $\psi_3,\psi_4,\psi_5$
  uniquely from the profiles, all up-down symmetric. The indicial factor $\iota_1^2\rho^{j+2}[(j^2-m^2)/4+j-1]$ never
  vanishes. [`gs0.py`](../M294/gs0.py) maps $\psi_2,\psi_3$ to the Boozer disk at second order: $b_{20}=1-C$,
  $b_{02}=1-3C$, $b_{11}=f_2=0$ and $\mathrm{pp4}=j_2^2(1+16C)/2$. The M294 referee explains why the
  leading-order Boozer angle suffices at that order (verdict 8). One order up, this has to be checked again.
- **Parity:** under $Z\to-Z$ ($v\to-v$, $L\to-L$) the odd quantities at the new order are $b_{21}$, $b_{03}$, $f_3$
  and $e_{31}$, $e_{13}$, $f_4$ (M294 REVIEW, open question 1).

## First test (brief writer, `brief/`)

[`brief/m5_circle.py`](brief/m5_circle.py) extends `x87_n0.py` to $m=5$ on the circle fibre: $b_5$, $\beta_4$
(`d40…d04`), $I_6$ and $f_5$. The rows build in 0.1 s. [`brief/m5_solve.py`](brief/m5_solve.py) puts them on the
strict P5 fibre with constant data. Output: `brief/m5_circle.txt`, `brief/m5_solve.txt`. Internally checked only.

- On the fibre, the five rows read only $b_{20}$, $b_3$, $f_3$, $j_2$, $j_4$, $I_6$ and $\beta_4$. They do not read
  $b_4$, $f_4$, $b_5$ or pp4.
- The rows have rank 5 in $(\beta_4, I_6)$. They fix $I_6=j_4+j_2(8b_{20}^2-12b_{20}+7)/4$ and $\beta_4$ up to one
  free coefficient (`d04`; presumably the gauge $\langle\beta_4\rangle$).
- With a **guessed, underived** $(R6)_0$, namely $j_2R\beta_4=\mathrm{pp4}\,q(S_2-\langle S_2\rangle)$ (pp2 $=0$ and
  $R\beta_2=0$ on the fibre), the conditions split by parity:
  - even: $c_{30}=b_{20}^2-\tfrac{17}{24}b_{20}+\tfrac{59}{96}$ and $c_{12}=-3b_{20}^2+\tfrac{47}{8}b_{20}-\tfrac{61}{32}$;
  - odd: only two conditions on three unknowns, leaving the line $c_{21}=c_{03}=-f_3$.

  If this holds, the prediction $b_{21}=b_{03}=f_3=0$ fails at P6 by exactly one odd parameter.

**Degree 7 at P6.** At P6, $\beta_5$ is not jet data, because only the $m=6$ rows read it. At degree 7 the right side
is $q\,(j_2R\beta_5+\dots)$, and $R$ is invertible on homogeneous forms of odd degree. So for $j_2\ne0$, (R7) is
vacuous at P6. It becomes a condition at P7, once the $m=6$ rows fix $\beta_5$. Check this claim and do not take it
on trust.

## What is wanted

1. **Derive the radial equation at degrees 6 and 7** at $n=0$, with your own code. Do not use the guess above.
2. **The strict P6 fibre** on the circle with $j_2\ne0$: exactly which data are fixed, and which stay free. Give
   exact formulas.
3. **Settle the residual odd freedom**, if it survives step 2. Is it a coordinate artifact, for example a residual
   freedom of the disk normalisation or of the Boozer angle origin? Or is it a genuine up-down asymmetric strict
   jet? If it is genuine, does it extend to strict P7 (the $m=6$ rows with $b_6$ and $\beta_5$, then $(R7)_0$)?
   `boozer.py` has `STRENGTH` only through degree 5, so extend it in your own copy.
4. **Grad–Shafranov on the Boozer disk at third order.** Carry `gs_free.py` / `gs0.py` to $b_3$ and $f_3$ (and to
   $b_4,f_4$ if you reach P7) as functions of the profiles. Redo the Boozer-angle argument at this order. Compare
   these with the strict fibre.
5. **Optional: the literal form of M278 open question 3** ("does every strict P5 jet extend to a level-6 MHS jet
   with non-QS $b_5$?"). Let $b_5$ depend on $l$ (the `betafun` pattern of `x87_n0.py`). Does a strict P5 jet whose
   $b_3$ is off the P6 relations then extend?

Evidence: the rows from the X87 engine, and $(R6)_0$/$(R7)_0$ from your own radial code. A decisive identity
(strict P$N$ = GS truncations, or not) needs a second derivation independent from the equations on. Candidates are
Grad–Shafranov itself, or lane M294's `free0.py` lineage (X162 `raw()`) at $m=5$, if you can extend it.

## What we learn

- **If the strict fibre equals the GS truncations at each order reached:** at $n=0$, M278's strict notion is the
  right one through that order, which answers open question 3 there. Counterexamples to "strict = truncation of an
  equilibrium" could then still live at $n\ne0$ and on non-circular axes. This lane says nothing about those.
- **If a genuine strict family survives:** say at which order and in which parity. Then strict jets at fixed order
  are strictly larger than truncations of equilibria, even in the simplest stratum. The jet classification (M278
  Theorem 1) should then be read as a statement about jets, not about equilibria.
- **For the main goal:** nothing changes either way. Exact fields are rigid (`9bf982ee`). The round aim (R25) is not
  touched; the user chose to run this beside it.

## Setup

Repository lane (main checkout). Opus xhigh, cores 14–15, 3 GB, 2 h. The cluster is allowed. Rules:
[`rules/LANE.md`](../../rules/LANE.md), [`rules/COMMON.md`](../../rules/COMMON.md). Running beside you: M293, M292
and M299 (no overlap).

## Reading

- [`swarm/M294/REVIEW.md`](../M294/REVIEW.md): verdicts 1, 6, 8, 9 and open question 1 (the mathematics, not the
  grading).
- `swarm/M294/review/x87_n0.py`, `circle_mine.py`, `gs_free.py`; [`swarm/M294/gs0.py`](../M294/gs0.py).
- [M278 §1](../M278/result.md#1-the-notion-of-a-fourth-order-jet) (strict notion) and M278 REVIEW open question 3.
- [X162 `disk.md`](../X162/disk.md) §1 (conventions).
- This lane's `brief/` (first test).
