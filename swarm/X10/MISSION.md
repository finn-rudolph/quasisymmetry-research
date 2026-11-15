# X10: the rank-one stratum dF ^ dG = 0 cannot carry nested quasisymmetric tori (prove or refute)

Codex lane (round 3, continued). Protocol: `swarm/README.md`, all sections, with your ID X10. Your cores are 12-15.
This is mainly a proof lane; computations only as checks (sympy; python-flint is available in `.venv`).

## Why (read `swarm/ORCH/referee_round3.md` sections M8, M16, X3, X5, X7 and `swarm/X7/theorem.md` Lemma 2)

Notation: F = |B|^2, G = B.grad F. X7's Lemma 2 (refereed): if B has a Euclidean Killing symmetry K independent of
the quasisymmetry field u, then dF ^ dG = 0; on the rank-two stratum {dF ^ dG != 0} a magnetic symmetry forces u to
be (a flux multiple of) a Killing field. So the magnetically symmetric class-(b) fields (X4/X5's germ, X7's vacuum
families) all live in the rank-one stratum, and the local stage counts (MHS chart stage 11, vacuum stage 10; M15,
M16, X3, X5) are made on the rank-two stratum. L4 left "dF ^ dG == 0 with G not == 0" uncovered. If the rank-one
stratum is impossible for a toroidal solution, then every solution of the problem has dF ^ dG != 0 on an open dense
set, and the local counts are exactly the relevant ones.

## Task

Prove (or refute, with an explicit example) a statement of this form, with exact hypotheses:

**Claim.** Let B be a real-analytic weakly quasisymmetric field (vacuum, force-free, or MHS with grad p != 0) on a
solid torus foliated by nested flux tori around a regular closed magnetic axis, with |B| not constant on the
surfaces. Then dF ^ dG is not identically zero.

Orchestrator's sketch (unchecked; use it or replace it): on a QS torus, in Boozer-type coordinates F = F(psi, chi)
with chi the helical angle, and G = c(psi) F F_chi (from B.grad chi being proportional to |B|^2 on the surface), so
on each torus (F, G) traces a closed loop Gamma_psi. dF ^ dG == 0 in 3D means the image of the whole region is one
analytic curve Gamma, containing every Gamma_psi. Near the axis F tends to the constant on-axis value (L4: C != 0
forces |B| constant along a regular axis), so Gamma_psi shrinks to the point (B0^2, 0). Each loop goes up and down in
F, with G > 0 and G < 0 on the two halves and G = 0 at its turning points F_min(psi), F_max(psi). If Gamma is the
zero set of an analytic function, these turning points form a continuum of points of Gamma on {G = 0}, which forces
Gamma to contain a segment of {G = 0}, hence G == 0 (isodynamic), contradiction. Make this rigorous: the local
structure of a one-dimensional real-analytic image (Puiseux branches, cusps, several branches through (B0^2, 0)),
what weak QS gives exactly (the Boozer/helical form on irrational tori, L1's local lemma), what happens on rational
tori, whether "regular axis" can be weakened, and whether analyticity is needed. Also consider the case with no axis
(a shell of nested tori), where the shrinking argument is unavailable: is rank one possible there?

Then state the consequence precisely: under the hypotheses, the jets of a solution at points of an open dense set lie
in the rank-two stratum, where (X7 Lemma 2) magnetic symmetry implies symmetry; so the stage counts on the rank-two
stratum are the relevant ones, and S_b is irrelevant for the problem.

## Output

`swarm/X10/theorem.md` (statement, hypotheses, complete proof, or the counterexample), `swarm/X10/NOTES.md`,
scripts for any checks, and `swarm/X10/result.md` with each item's status.
