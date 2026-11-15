# X7 notes

Status: active, round 2. Lemmas 1-3 proved in theorem.md; vacuum example checked
symbolically. No computations running. Full S_b classification remains open.

## Scope and decisions
- Write only in X7; Python only through `swarm/sw run X7`; no network/packages.
- Separate pressure-normalised weak QS (`curl B=-u-D(p)B`) from strong QS
  (`S_u B=0`). They need not agree locally when `C'-D != 0`.
- Work on regular germs with `B(|B|^2) != 0` first: this is required by the
  chart and excludes the closed-line/isodynamic ambiguity. State this hypothesis.
- Do not run X3/certify9.py by import: it executes a polish and writes X3 files.
  Reuse only side-effect-free components, or copy the needed logic into X7.
- X4 owns deformations of the explicit Riccati equilibrium; do not duplicate.

## Initial reductions to check
For a Euclidean Killing symmetry K of B, invariance of force balance gives
`K(p)=constant`. If that constant is zero, regularity implies `u=f(p)K`,
so a transverse non-Killing witness requires a pressure-shifting symmetry.
If `K(p)!=0`, differentiating `J.B=-C(p)-D(p)|B|^2` suggests C,D constant.
This does not by itself set D=0; derive the remaining geometry carefully.

## Next steps
1. Complete local reduction for translational/rotational/screw K and vacuum.
2. Write proofs and symbolic checks in theorem.md / check_reduction.py.
3. Audit all saved M15/X5 and X3 jets with B-only Killing defects and scale
   diagnostics. Dimensions of the exact S_b locus require more than rank counts.
4. Search only if classification, jet placement and retrospective audit finish.

## Round 1 results
- LEMMA (theorem.md 1): for regular pressure-normalised QS, a magnetic Killing
  symmetry has K(p)=constant. If zero, u is a flux multiple of K; if nonzero,
  C,D are constant. Strong QS then forces D=0, u=-J.
- LEMMA (theorem.md 2): a transverse magnetic Killing symmetry forces
  d|B|^2 wedge d(B(|B|^2))=0. On the rank-two invariant stratum every strong
  witness with u.B!=0 and a magnetic symmetry is Killing.
- LEMMA (theorem.md 3): vacuum S_b IS nonempty. B=a/r e_r+c e_z admits
  u=F(z-c r^2/(2a)) partial_phi+(1/c)partial_z, arbitrary F, u.B=1.
  Complete witnesses for B=a/r e_r+d/r e_phi+c e_z also classified.
  These examples have invariant rank one and cannot defeat X3's rank-two
  nondegeneracy guard. They are local, not toroidal.
- Exact checker check_vacuum.py: all field identities passed on first run;
  the initial strain sample accidentally had F'=0. Moved the sample from
  z=0 to z=1; this is a checking-point correction, not a field change.
