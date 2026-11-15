# X10 result

**Finished with proved exclusions under explicit hypotheses. No FOUND.**
The intended analytic, regular-axis, flux-C class-(b) application is
settled: rank one is impossible, and rank-two jets occur on an open
dense set. A broader weak force-free exception remains open.

All positive results below have complete written proofs in theorem.md.
"Weak QS" in those proofs requires a single-valued C2 witness u with
div u=div B=0, B cross u=grad psi, u(|B|^2)=0, regular on each compact
flux torus. The axis results require B nonzero, u extending C2, and a
C3 flux function with positive definite transverse Hessian at the axis.
Pressure is p=P(psi).

| Item | Established result | Evidence |
|---|---|---|
| Thm1 | On a connected compact weak-QS torus fibration, dF wedge dG=0 implies either every torus is isodynamic or every torus has exactly the same min/max F. | LEMMA, smooth hand proof |
| Cor2 | A nonisodynamic such family cannot shrink to any compact constant-F core while remaining rank one. | LEMMA, smooth hand proof |
| Thm3 | On a regular closed equilibrium axis, C=u.B=c(psi) forces nonzero u and constant F on the axis; hence rank one is excluded. Dense-line tori accumulating at the axis also suffice. | LEMMA, smooth hand proof |
| Thm4 | Vacuum rank one is impossible even on a compact regular weak-QS toroidal shell without an axis. | LEMMA, common maximum + subharmonicity |
| Lemma5 | Analytic rank-one closed-line families have constant B-flow period, magnetic action, and F(t) profile up to time shift. Action variation is A'=-T P'. | LEMMA, analytic hand proof |
| Thm6 | Analytic MHS with pressure gradient in a collar of a regular closed axis excludes rank one even without flux-C and without irrationality. | LEMMA, closed-line/dense-line dichotomy + action |
| Cor7 | Strong force-free, or weak force-free with flux-C, excludes rank one near a regular closed axis. | LEMMA, dC=-lambda dpsi in the strong case |
| Cor8 | In each proved analytic setting, {dF wedge dG!=0, G!=0} is open dense. A transverse magnetic Killing symmetry is impossible there; in the strong nonzero-C case magnetic symmetry forces u Killing. | LEMMA, analyticity + X7 Lemma2 argument |
| Example9 | Pure toroidal vacuum on nested Euclidean tori is a rank-one counterexample to the triple-product-only reading, with varying surface F. It has no regular transverse QS witness for those surfaces. | Exact analytic example and symbolic checks |

Here F=|B|^2, G=B(F). No numerical evidence is used for these results.
The proof uses compact extrema and local scalar ODE uniqueness, avoiding
any assumption about a globally irreducible analytic image curve or a
single-valued global G=g(F).

## Consequences for the search

The rank-two vacuum stage-10 and MHS stage-11 charts are relevant on an
open dense subset of an analytic solution **when their other hypotheses
also hold** (notably the flux-profile and nonzero-C assumptions). The
transverse magnetically symmetric locus S_b does not supply a toroidal
loophole in these proved settings. This does not prove any stage-count
obstruction, does not turn all weak class-(c) fields into class (b), and
does not justify a uniform positive numerical guard on the determinant.

## Still open / limits

1. Full weak force-free with u=0 on the axis, non-flux C, all nearby
   field lines closed, and F varying on the axis. If analytic and rank
   one, it must have common period/action/waveform; the axis curvature
   vanishes at every extremum of its F. These conditions do not yet
   prove nonexistence. Thus the broadest full-witness claim in the
   mission is not asserted without an additional hypothesis here.
2. General MHS or force-free toroidal shells without an axis. Vacuum
   shells are excluded, as are analytic nonconstant-pressure shells
   with smooth fixed-winding closed-line families. The general shell
   question remains unanswered.
3. Smooth nonanalytic closed-line MHS with infinitely flat extrema,
   degenerate axes, or witnesses that do not extend regularly to the
   axis lie outside the relevant parts of the proof. Thm1 itself is
   smooth and allows flat extrema.

Why the remaining force-free case was not closed: its pressure is
constant, so the action identity supplies no contradiction; and F is
not subharmonic. An exact ABC-field control in theorem.md/checks shows
that a force-free F can have an interior nonconstant maximum. No further
promising exclusion or explicit toroidal counterexample was found.

## Files and reproduction

- theorem.md: definitions, all proofs, counterexample, limits.
- NOTES.md: work history, proof choices, completed audit, remaining gaps.
- check_identities.py: 16 exact SymPy sanity checks; all passed.
- runs/check_identities.txt: captured output (small text file).

Reproduce from the repository root:

    swarm/sw run X10 swarm/X10/check_identities.py

All computations ended successfully. No packages were installed and no
network was used. Research outputs were written only inside swarm/X10;
git/bulletin writes were performed only by swarm/sw sync.
