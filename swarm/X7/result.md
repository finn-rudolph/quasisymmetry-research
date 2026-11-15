# X7 result: partial classification and complete saved-checkpoint audit

**Finished this lane, honestly stuck on the remaining full classification.**
There is no FOUND, no genuinely nonsymmetric toroidal field, and no
nonexistence theorem. All computations have ended. Task 4 was conditional
on completing tasks 1-3; its full classification/dimension prerequisite
remains unmet, so no new deflated optimization was launched.

## Established: LEMMAs with written proofs

1. **A transverse magnetic MHS symmetry shifts pressure by a constant.**
   For a Euclidean magnetic symmetry K, K(p)=a is constant. With
   G=B(|B|^2)!=0, a=0 forces u to be a flux multiple of K. If a!=0,
   the pressure-normalised C,D are constant. Strong QS then forces
   D=0 and u=-J. A single-valued pressure on closed Killing orbits
   rules out a!=0. `theorem.md`, Lemma 1.

2. **Cheap necessary diagnostic.** Independent QS and magnetic Killing
   fields force db wedge dG=0, b=|B|^2. In the strong C!=0 rank-two
   stratum, a magnetic symmetry forces u Killing. In the MHS chart
   the transverse locus therefore satisfies beta_p=C'=D'=0.
   `theorem.md`, Lemma 2. These are necessary, not sufficient, tests
   for magnetic symmetry.

3. **The regular strong translation MHS branch is precisely X4's family.**
   New completeness reduction: Kp!=0 makes the planar projections of
   u=-J and n independent, so M14's general chart applies and X4's
   proved Lemma R supplies the entire branch. Eight magnetic parameters
   including motions; three in X5's normalized chart. The normalized
   family is proved to be a smooth three-dimensional submanifold of
   pi_6(Z_10) extending to every stage. `theorem.md`, Proposition 5,
   Lemma 6(a). The field formula and its original proof are credited
   to X4; X7 did not repeat X4's deformation work.

4. **Vacuum S_b is nonempty and its regular translation branch is classified.**
   In harmonic planar coordinates w=chi+iH with uniform guide field c,
   W=|grad chi|^2 must have either

       log W=A chi+B H+L0,
       log W=L0+Re(eta exp(-k w)).

   The first is the cylindrical logarithmic-potential family. The
   second is a distinct local analytic Euclidean family, obtained by
   integrating a nonzero holomorphic developing-map derivative.
   All normalized witnesses are classified, with one arbitrary
   one-variable function, for both c!=0 and c=0. An explicit second-
   family member has C=1, G!=0 and nonzero witness strain.
   `vacuum_translation.md`, `theorem.md` Lemma 3.

   These vacuum families have invariant rank one. They do not undo
   X3's rank-two stage-9 certificate or lie in its guarded stratum.
   The raw stage-9 variety contains respectively 16- and 17-dimensional
   all-orders-extendible subfamilies from these constructions. Dimension
   is proved by magnetic 2-jet parameter reconstruction plus the free
   witness jet. These are lower bounds/subfamily dimensions, **not**
   the dimension of all S_b or of M16's generic quotient.

5. **Exact reductions for the remaining branches.** `theorem.md`,
   Lemma 4 gives equivalent two-variable equations for translation,
   rotation and screw weak-QS MHS. Lemma 7 reduces transverse strong
   force-free fields to constant lambda; variable-lambda regions force
   a Killing witness. `rank_one_witnesses.md` constructs and classifies
   local witnesses whenever G=g(b), for vacuum and constant Beltrami,
   on B cross grad b!=0. Solving the remaining magnetic PDE is still
   required. The rank-one condition alone does not establish magnetic
   symmetry: guarding it removes more than S_b.

All results are local on their stated regular patches. Magnetic symmetry
already disqualifies every explicit example from the main problem;
compact nested flux tori were not constructed.

## Checks and retrospective results: numerical / symbolic CLAIMs

- Exact SymPy checks of the cylindrical vacuum field, the new vacuum
  developing-map member, and the arbitrary rotation/screw reduction all
  passed. Scripts: `check_vacuum.py`, `check_vacuum_v1.py`,
  `check_reduction.py`. Outputs: `runs/check_*.txt`.
- `audit_mhs.py` evaluated all 23 relevant saved M15/X5 checkpoints,
  including exact-family controls. It reports both X5's original test
  and a Cartesian Taylor Killing test with physical scaling. Exact
  controls give smallest/largest singular ratios around 1e-15.
  M15 original-valley endpoints range roughly .0024-.087; X5 b1 ends
  at .0485. Their necessary S_b diagnostics remain nonzero. The saved
  residual decreases do not show those branches reaching S_b. An
  eventual drift or a different component is not excluded.
- `audit_vacuum.py` evaluated all X3 coefficient JSON checkpoints and
  a symmetric control. d27's degree-four magnetic ratio falls
  .02853 -> .000567, with the absolute smallest singular value falling
  .7945 -> .01266 and invariant cross .1654 -> .04133. b3's strain
  drops .003835 -> .000959 while its magnetic defect also falls.
  Thus those finite runs move towards magnetic symmetry/guard
  boundaries. None is an exact S_b endpoint, and no limiting locus
  or minimum is certified. See `audit.md` for every branch and limits.
- Bounded exact ansätze are negative: `weak_flatness.py` finds only
  G=0 for generic-parameter D=1, affine f/quadratic Q; and
  `beltrami_flatness.py` obtains the exact ideal <q1,q2> for affine
  F/quadratic q at lambda=1. These do not exclude general analytic
  functions. Outputs: `runs/{weak,beltrami}_flatness.txt`.

Audit data and all singular values are in
`runs/{mhs,vacuum}_audit.{json,txt}`. No source checkpoint was modified.
The Cartesian test is directly reusable for a future deflated search;
the cheap invariant-cross guard is a restricted-stratum test, not an
exhaustive deflation of magnetic symmetry alone.

## What remains open and why work stops

- Full weak MHS classification at constant D!=0, beyond the exact
  two-function flatness reduction and bounded polynomial tests.
- Local rotation/screw MHS analogues, and rotation/screw vacuum fields
  satisfying the invariant-rank-one magnetic PDE.
- Constant nonzero Beltrami magnetic solutions on G=g(b), G!=0,
  with a Euclidean symmetry. Witness construction is solved once such
  a B is supplied; the magnetic classification is not.
- The dimension/components of the **whole** S_b locus in pi_6(Z_10)
  and in raw/quotiented stage-9 vacuum varieties.
- Deflated searches and any conclusion about genuinely nonsymmetric
  equilibria or compact nested tori.

The remaining quotient equations are still nonlinear functional
identities; the tractable ansätze tested here collapse to G=0. No
additional candidate, eliminating identity, or useful finite-dimensional
parameterization emerged. Promoting the counts or these negative
ansätze to nonexistence would be unjustified. A focused next lane can
start from the explicit quotient systems rather than repeat the audits.

Reproduction commands and normalization conventions are in `audit.md`;
memory and sequence of decisions are in `NOTES.md`. All writes stayed
inside X7 except the protocol-authorized operations of `swarm/sw`.
