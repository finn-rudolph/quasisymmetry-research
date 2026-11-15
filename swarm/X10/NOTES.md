# X10 notes

Status: active, round 2. Read protocol, search brief, mission, the requested
referee sections M8/M16/X3/X5/X7, X7 Lemma 2 (and its surrounding results),
L4's vacuum/axis lemmas, L1's local weak-QS note, and the relevant local
reference text. All writes stay in X10; no network or package installation.

## Working definitions and first findings

- Use **full weak QS** to mean a single-valued regular witness u with
  B cross u = grad psi, div u = div B = 0, u(F)=0; hence [u,B]=0.
  On each regular flux torus B,u are independent and span its tangent plane.
- Distinguish the triple-product equation alone at G=0: the pure toroidal
  vacuum B=a/R e_phi has nested geometrical flux tori, varying F, and
  dF wedge dG=0, but no transverse weak-QS witness for those tori. This
  warns against an unqualified equivalence in the resonant case.
- Promising proof route avoids analytic image/Puiseux machinery. Under
  dF wedge dG=0, wherever dF!=0 there is a C1 scalar ODE B(F)=g(F).
  At a turning point G=0 it cannot leave that F-level by uniqueness.
- For a compact smooth family of tori, extrema M(psi), m(psi) of F are
  locally Lipschitz. At differentiability points all maximizers have
  dF=M'(psi)dpsi. If M'!=0, the maximum set is invariant under B by the
  scalar ODE, and under u by uF=0; spanning forces it to be the full torus.
  Thus on nonisodynamic tori M'=m'=0 a.e. This should prove a smooth
  constant-range theorem on shells, and exclude shrinkage to a constant-F
  axis. Need write every regularity and invariance detail.

## Next

1. Prove the extremum-envelope and invariant-set argument carefully.
2. Prove constant F on a regular closed axis without assuming C is a flux
   function (rational closed-line cases matter).
3. Analyze whether rank one on a shell is compatible with Euclidean
   MHS/vacuum force balance; provide a definite example or a precise limit.
4. Write theorem.md, reproducible exact checks, result.md; sync results.

## Round 1 result

PROVED: theorem.md Theorem 1, constant-range alternative for C2 regular
weak-QS torus fibrations with dF wedge dG=0. The proof uses locally
Lipschitz extrema, scalar ODE uniqueness, and the spanning flows of B,u;
it does not use analyticity or rationality. Corollary 2 excludes rank one
for a nonisodynamic family collapsing to ANY constant-F compact core.

Important scope issue: on a regular magnetic axis u=h B with constant h.
If h!=0 the core has constant F. If h=0, weak closed-line QS can have
varying axis F; X1's lane explicitly studies this case. Need distinguish
it from the C=c(psi) / standard nonresonant class-(b) system.

Promising extensions: vacuum F is subharmonic, so the common maximum
attained on the axis rules out rank one even with varying axis F.
For all-closed-line analytic rank-one MHS, the common F(t) waveform
appears to force constant line period and magnetic action; variation
of action gives -T dp, excluding a nonzero pressure gradient.

No computations started; all results so far are hand proofs.
