# X7 notes

Status: active, round 1. Required protocol, brief, referee sections and X4/X5/M14
background read. No computations running. No new lemma claimed yet.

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
