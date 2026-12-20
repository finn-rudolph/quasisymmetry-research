# M286 · Independent check of M280's shortcut for the shear input J2 of B4.5

## The problem

B4.5 is the flat-frontier sub-companion of the bridge B4 (continuation across surfaces of constant
strength, fact `cb833b77`), in M280's split ([split.md](../M280/split.md),
[proofs/B4.5.md](../M280/proofs/B4.5.md)). Its sub-companion **J2 (shear)** says: in the
flat-frontier setting (transverse order of the frontier $\ge3$, that is flux jets of $F=|B|^2$
of order $\le2$ at the frontier surface $S_0$), the rows $c_1,c_2$ of the family satisfy
$c_1c_2'-c_2c_1'\ne0$ at $t_0$. The statement and the consequences that the rest of B4.5 uses
are in [B4.5 §2, J2](../M280/proofs/B4.5.md#2-the-sub-companions): $q_B'\ne0$; the reference
advance $\Theta(\psi)=\oint\omega\,dl$ has $|\Theta'|\ge\theta_->0$ on $[0,\epsilon_0]$; irrational
surfaces are dense in the collar. Four parts of B4.5 depend on J2: S (S.1, S.2), E1c, E2a (Steps 5
and 9) and E2b.

J2 is ACCEPTED mathematics (X186, M181, M186), but its accepted proof builds an analytic model
shell with Cauchy–Kovalevskaya, which Mathlib does not have. M280 wrote a new proof,
[proofs/B4.5_shear.md](../M280/proofs/B4.5_shear.md), that uses only pointwise algebra on $S_0$
and one-variable calculus on $[0,\pi]$. It is not refereed.

**Task.** Check that proof independently, from the equations on, and either confirm it at
Lean-ready detail, repair it, or locate a gap. The weight is on what is new in it:

- Steps A–B: the three profile equations (B) at the join by pointwise algebra on $S_0$ (no
  $(\rho,\psi)$ chart);
- Step C and C$_\Phi$: the explicit shear formula for the actual field,
  $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$ in unit strength;
- Step C′: the reduction to unit strength by algebra, without rescaling fields;
- **Lemma T** (transport of an integral over the cubic along the profile equations) and **D4**
  (i) closure preserved to first order, (ii) the formula of Step C equals the derivative of the
  family's return angle $\Theta_{\rm fam}$ along $\theta_0+\psi\theta_1$; these two replace the
  contour integral and the model shell;
- the transfer from the rows $c_1,c_2$ to $\Theta'(0^-)$, and the consequences listed in B4.5 §2.

D0, D1, D3 and the algebra of D5 restate the accepted shell checks; check that they are used with
the hypotheses they were proved under, and re-derive them only where M280's form differs.

"Lean-ready" means: each step a lemma with exact hypotheses and quantifiers; every limit,
one-sided derivative, smoothness up to $S_0$, improper integral and differentiation under the
integral sign stated with what justifies it; the sign conventions ($X$, $\ell$, $k$, orientation
of the meridian, the marking of $Y$) fixed once and used consistently.

## What is known

- The accepted route: [M181 shells](../M181/review/shells.md) ("Reduction and regularity", "A closed
  family and its return angle"), [M186 shell check](../M186/review/shell.md) ("What must hold at the
  join", "Closure and shear"), [X186 sources.md (22)](../X186/sources.md#3-geometry-of-the-observations).
- The join geometry J1 (frame $X=\nabla\psi/G^2$, $\ell=1/G$, $k$, $\eta$, the normal force balance
  (N), $K_0,P_0,A_0\ne0$, the cubic and its roots, closure):
  [proofs/B4.5_J1.md](../M280/proofs/B4.5_J1.md). The setting and the objects ($\psi$ = rotation
  average, the reference field $B_*$, the product chart by the flow of $X$):
  [B4.5 §1](../M280/proofs/B4.5.md).
- M280's internal checks: [shear_algebra.py](../M280/shear_algebra.py) (exact identities),
  [shear_check.py](../M280/shear_check.py) (the formula against a finite-difference derivative of the
  return angle), [shear_scan.py](../M280/shear_scan.py) (the chain of Step D on 25 shapes).
- The brief writer's first test, written without M280's scripts
  ([brief/first_test.py](brief/first_test.py), [brief/first_test.txt](brief/first_test.txt);
  sympy exact, mpmath 30 digits): every polynomial and rational identity of Steps B, C,
  C$_\Phi$, C′(a)–(c), Lemma T step 1, D4(i), D4(ii) and D5 holds; and along
  $\theta_0+\psi\theta_1$ at $e=0.3,0.5,0.85$ the finite-difference derivatives give
  $|dI/d\psi|\le2.4\cdot10^{-14}$ and $d\Theta_{\rm fam}/d\psi=$ (C) to relative $10^{-14}$. So the
  algebra is not where the risk is; the analysis, the regularity and the conventions are. The test
  took the normal force balance in the form $\ell k=P_0x/G^2+aU_0/G^4$ (any strength) from J1
  without re-deriving it.
- M280's referee is running now; if [swarm/M280/REVIEW.md](../M280/REVIEW.md) exists, read its
  part on the shear file.

## What is wanted

`result.md` with one entry per item above: sound as it stands / repaired (file) / gap (where,
what would close it). Write your own re-derivation of the parts you change or expand, at
Lean-ready detail, in your directory, with any checks. Name the Mathlib lemmas a Lean lane would
use where you know them, and the library gaps.

Also check, quickly, that nothing else on B4's proof route uses the model shell or
Cauchy–Kovalevskaya (B4.4 relies on M181 Propositions A and B, which state that no shear is
assumed; B4.4 §1 uses Cauchy–Kovalevskaya only for a side claim off the route).

**If it works:** J2, and with it S, E1c, E2a and E2b, can be formalized without
Cauchy–Kovalevskaya, and a J2 proof lane can start from your file. Nothing changes about what
is true: J2 is accepted, so a counterexample cannot live here; the open places of B4 are
elsewhere (the finite-order join at orders 1–2, handled by M181 through B4.4, and the rows R.1–R.6
of E1b, which are still assertions of a program).

**If it fails:** either a repair at a named step, or the formalization of J2 needs the accepted
route (an analytic model shell, so Cauchy–Kovalevskaya in Lean) or another one; say which step
blocks and what it would take.

## Setup

Repository lane (main checkout), Opus xhigh, cores 4-5, 3 GB, 4 h. The cluster is available but
unlikely to be needed.

## Reading

[B4.5_shear.md](../M280/proofs/B4.5_shear.md); [B4.5_J1.md](../M280/proofs/B4.5_J1.md) and B4.5 §§1–2
for the setting and the conventions; M181 shells and M186 shell check for the accepted route.
