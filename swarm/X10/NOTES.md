# X10 notes

Status: FINISHED, with precise hypotheses and one broader weak-force-free
exception open. No FOUND. Main output theorem.md; handoff result.md.
All runs ended; exact checks pass. No pending process or long run.

Read protocol, search brief, mission, the requested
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

## Round 2 results

PROVED in theorem.md:

- Thm3: C=c(psi) C1 to a regular closed axis forces u=h B there with
  h!=0, hence constant axis F and rank-one exclusion (smooth). Same if
  dense B-line tori accumulate at the axis. Proof fills the c(0)=0 gap
  using dC=0, transverse Hessian of psi, and axis force balance.
- Thm4: vacuum rank one is excluded on ANY compact regular weak-QS
  torus shell, no axis or flux-C required. Constant maximum from Thm1
  plus Delta F=2|grad B|^2 and the strong maximum principle.
- Lemma5: analytic rank-one closed-line families with nonconstant F
  have constant B-flow period and action integral. Pullback rank-one
  equation gives f_s=a(s) f_t; analytic continuation handles turning
  points. Action variation A'=-T P' excludes nonconstant pressure.
- Thm6: analytic MHS with pressure gradient near a regular closed axis
  is excluded even without flux-C. If u=0 on the axis, irrational tori
  cannot accumulate there (else dC=0 and axis straight); hence all
  nearby lines close, rational winding is fixed, and Lemma5 applies.

Remaining scope: full weak force-free, all nearby lines closed,
u=0 on axis, C not a flux function, potentially varying axis F.
Thm3 covers the standard/strong flux-C class; the weaker exception is
not dismissed. General MHS/force-free shell without axis also not
settled; Thm1 fixes its range and Lemma5 excludes all-closed MHS.
Next: audit proofs, derive precise strong/flux-C and jet consequences,
write exact diagnostic/counterexample checks and final handoff.

## Final audit and disposition

- Cor7 proves the strong force-free case because dC=-lambda dpsi,
  giving dC=0 on the axis. The weaker force-free exception is left
  explicitly open, not conflated with the standard class-(b) chart.
- Cor8 gives an OPEN DENSE rank-two/G!=0 set for analytic B in each
  proved setting. X7's magnetic-symmetry result then excludes transverse
  S_b. Other chart hypotheses still have to hold; stage counts are not
  proofs, and no uniform determinant guard is justified.
- Counterexample9: pure toroidal vacuum on nested Euclidean tori passes
  the triple-product test with rank one and varying surface F, but its
  forced transverse witness has u(F)=4 a z/R^2. Thus it refutes only the
  triple-product-only reading, not any theorem with a regular witness.
- Reviewed the extrema envelope proof (all maximizers, differentiability
  a.e., absolute continuity), local ODE uniqueness, dense-line axis
  argument, period-matrix smoothness, analytic continuation in B time,
  and action variation sign. No Puiseux/image theorem is used.
- check_identities.py passed all 16 exact checks; run output is
  runs/check_identities.txt. It checks the resonant example, component
  Laplacian identity, pullback sign, action sign, and ABC control.
- Negative route: extending vacuum subharmonicity to force-free fails;
  the ABC field curl B=B has nonconstant F with an interior maximum
  (Delta F=-6 there). Lemma5's action obstruction also disappears for
  constant pressure. These two routes therefore do not finish the
  weak non-flux-C force-free exception. No promising further short
  argument or counterexample was found.

Remaining open: weak non-flux-C force-free with u vanishing on a closed
axis and all nearby lines closed; general MHS/force-free toroidal shells
without an axis; smooth all-closed MHS profiles flat to all orders at
turning points; degenerate-axis/singular-witness variants outside the
stated hypotheses. The standard flux-C regular-axis lane is answered.
