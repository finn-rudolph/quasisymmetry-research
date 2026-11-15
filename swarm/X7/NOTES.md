# X7 notes

Status: FINISHED, partial/stuck. result.md is the handoff. Strong translational
MHS and regular translational vacuum classified; exact quotient/witness
reductions, jet-subfamily dimensions and saved-checkpoint audits completed.
All runs ended. Full weak MHS / rotation-screw / nonzero Beltrami
classification and the whole S_b dimension remain open. No task-4 search.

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

## Round 2 results
- Lemma 4: equivalent two-dimensional equations for ANY translational,
  rotational or screw pressure-shifting QS-MHS germ. C,D constants;
  strong iff D=0. General screw formulas symbolically verified by
  check_reduction.py (all identities zero).
- Proposition 5: the regular strong translation branch is exactly X4's
  eight-dimensional magnetic family. New completeness step: Kp!=0 makes
  the planar projections independent, so every such pair enters M14's
  chart and X4's already proved Lemma R applies. Weak D!=0 not classified.
- audit_mhs.py completed 23 checkpoints (~16 s). New Cartesian Taylor
  Killing matrix with physical scale 1/|u0|, plus original X5 chart test.
  Controls ~1e-15; M15/X5 valley checkpoints have substantial defects;
  b1 endpoint falls .082 -> .049 but invariant cross grows 2.99 -> 3.55.
  No finite saved endpoint has reached S_b. A limiting drift is not excluded.
- audit_vacuum.py completed 10 JSON checkpoints (~2 s), |B0|=||grad B0||=1.
  d27 defect .0285 -> .000567 while invariant cross .165 -> .0413;
  b3 defect .000851 -> .000172 and strain .00384 -> .000959.
  Vacuum searches show attraction towards symmetry/degeneracy; no zero,
  and the finite endpoints remain rank two and non-Killing numerically.
- Raw evidence: runs/{mhs,vacuum}_audit.{json,txt}. Every imported module
  was inspected for write-on-import behavior; no other lane was modified.

## Next round
1. Finish force-free reduction and identify further exact members if possible.
2. Test low-complexity solutions of the weak translational flatness equation.
3. Document jet-placement bounds and the retrospective comparison clearly.
4. Do not begin task 4's large search unless the first three tasks are finished.

## Round 3 notable extension
- New complete TRANSLATIONAL vacuum classification in vacuum_translation.md:
  log W is either affine in harmonic coordinates (cylindrical log potential),
  or L0+Re(eta exp(-k(chi+iH))). The latter has a local analytic Euclidean
  developing map and is a new vacuum S_b family beyond the cylindrical one.
- All normalized witnesses are classified, with one arbitrary function, both
  for nonzero and zero uniform guide field. Explicit V1 member has G!=0,
  strain!=0, C=1 but invariant rank one. Preparing its symbolic check.
- theorem.md Lemma 6 proves three-dimensional normalized MHS family in
  pi_6(Z_10) and a 16-dimensional extendible vacuum subfamily at raw stage9.
- Lemma 7 reduces transverse strong force-free S_b to constant lambda;
  variable-lambda regions force the witness Killing. Constant nonzero
  Beltrami and rotation/screw vacuum classification still open.
- weak_flatness.py: exact bounded ansatz D=1, f affine, Q quadratic gives
  Q'=0 over Q(a,C), hence no regular solution in this generic-parameter
  ansatz. This is not a proof for arbitrary analytic weak branches.

## Round 4 / final review
- V1 symbolic checker passed all identities. vacuum_translation.md now
  proves its magnetic family has dimension8 and its raw stage9 witness
  subfamily dimension17; parameters are recovered from the magnetic 2-jet.
  This improves the cylindrical dimension16 lower bound, not a full S_b
  dimension. Three-dimensional MHS normalized subfamily is proved exactly.
- rank_one_witnesses.md proves general local sufficiency/completeness of
  witnesses at G=g(b) for vacuum (B cross grad b !=0) and constant nonzero
  Beltrami. Magnetic symmetry is an extra restriction, not part of that
  proof. Therefore guarding E excludes more than just magnetic symmetry.
- beltrami_flatness.py tested affine F/quadratic q in the translational
  constant-lambda reduction. Exact Groebner ideal is <q1,q2>: only G=0
  in that bounded ansatz. No conclusion for analytic general F,q.
- audit.md contains the complete retrospective comparison, normalization
  details and limits. Vacuum controls have the expected two Killing
  directions. No task-4 search: its classification prerequisite is unmet.
- Remaining exact PDEs are recorded, but no promising tractable closure
  or candidate for their general weak/rotation/screw/Beltrami branches
  emerged. Preparing result.md as an honest partial/stuck handoff.
