Last updated 2026-11-22 00:45 by the brief writer of M66 (Claude Opus 5.5)

You are lane M66 (Claude). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

# M66: the stage-10 obstruction at general (non-invariant) axis-type jets, and what it says about Theorem G / G*

Kind: **exploration lane** (no required result). Model: Fable (Claude) at maximum effort. Cores 8-11
(`swarm/.state/M66.cores`), 3 GB (`swarm/sw run M66 ...`; another lane is running: do not raise `SW_MEM_GB`). No
cluster. Read `PRIOR_ART.md` (this directory) first: it lists the earlier attempts and the first test, run already.

The project's aim (the user's words) is "not to forcefully prove some rigorous statement, but to understand the
structure of the problem". The user ranks exploring ideas above mod-p or plane computations. This lane is about
structure.

## 1. The question

Round 9 explained the stage-10 obstruction at stellarator-symmetric (half-turn-invariant) crossing jets: stage 10 is
the re-centring condition, triangular in the z-exponent, with cokernel 5 and explicit functionals, the same canonical
image at every stage, and a count model in which stage 9 is square and stage 10 adds the first excess. What is the
corresponding structure at GENERAL axis-type jets with W(0) != 0 (vacuum, no symmetry), the setting of Theorem G
[6493f896] and Theorem G* [d9e8e3c6], whose finite inputs are (AXG'_L) [1da07e86], (AXG_10) [2d14d9a0] and (A*_L)
[2a32ce71]? What survives without the symmetry, what the odd sector adds, and what this says about excluding strain
S_u(0) != 0 at stage 10, in particular on M36's real component Y' of stage-9 jets with strain.

Two facts frame the question (details in `PRIOR_ART.md`):
- **The count is settled at sample jets** (first test, `prior/`): 9 fibre directions, the z-free rows always
  filled, rank 7 on the z-type rows, cokernel 3, 8, 14, 21 at stages 8-11, triangular 3 + 2 + 2 at z-exponents
  1, 2, 3; at invariant jets 5 + 9 (invariant + odd) at stage 10; the same at M36's two certified real jets on Y',
  whose 6-jets do not extend (relative residual 5e-2). Do not re-derive the count; start from it.
- **(AXG_10) and (A*_10) contain (AX)(i).** Their restriction to invariant jets is (AX)(i) (A = 0 on invariant jets,
  referee_round3 M37), which is open and walled (K63, K71). No general-jet structure decides (AXG_10) without it.
  So the useful questions are: what does the NON-invariant part of (AXG_10) / (A*_10) reduce to, with (AX)(i) kept
  as an explicit hypothesis; and is there a structural reason why stage 10 excludes strain off the invariant family
  (or why it cannot, so that another stage or another statement is needed)?

## 2. What is known (pointers; read the files, not this summary)

- Theorem G (arcs) needs (AXG'_L) for some L; (AXG'_9) is false (M36: certified real stage-9 jets with strain off
  the symmetric type, also elliptic). Theorem G* (closed axes) needs (A*_L); (A*_9) is false through the invariant
  family. M37 T.2: what Theorem G really needs is that no curve of the stage-L variety with strain is tangent to the
  re-centring velocity v. `swarm/M32/theorem.md` Sec. 3-4, `swarm/M36/theorem.md`, `swarm/M37/theorem.md` Sec. 1-4,
  `swarm/ORCH/referee_round3.md` (M36, M37).
- Stage-9 set with strain: components of dimension 3 in the 14-dimensional reduced space (5 parameters of the 2-jet
  (P, T = -h, u11, u12, u21) and 9 unknowns): the invariant family Y_inv and Y' (smooth of dimension 26 = 3 + 23 in
  coefficient space, image 3-dimensional of high degree, many sheets over (T, u12, u21); meets the symmetric type in
  a real curve). Stage 10: 14 more equations. M36's stage-10 defect rho_10 > 0 at 186 real points of Y' (float);
  M37's Prop. T fails on Y' except on a curve C, where stage 10 still fails (float). Exact two-parameter slices did
  not finish (TS10e, 22 h). `knowledge/attempts.md`, section "(AXG_10) / (A*_10)"; K5.
- Re-centring: M32 Lemma 5 and Prop. 6, M37 Prop. T (the 2-jet part); at invariant crossing jets the whole stage-10
  condition is M(y) xi(y) = 0 [d23b8cb5] (M63 `result.md` Sec. 3: a hand proof by translation covariance and a
  rotation rho; check whether it uses the symmetry). K28 left the 7 z-free rows at general jets open; the first test
  shows they never obstruct.
- Invariant structure: [584ee5f0], [f306189d], [eaaacfba], [7ba570a5], [97381efd]; the dictionary and the syzygy
  [892a2711], [d3987f71]; K71 (meaning, not a decision), K72.
- Y' as a pitchfork branch: at stage 9 the odd system is square (M32's M(e); U12), so non-invariant branches may
  leave the invariant family along H = {det M = 0} (M40 `result.md` Sec. 6 step 5; real points of H: [773c608c], M56,
  M65 `result.md` Sec. 4, unrefereed). Never checked that Y' is such a branch.
- Complex pivots: M65 `result.md` Sec. 2.2 and N3 (unrefereed) predicts that in the general family the leading
  pivots are complex numbers (strain, Hess_perp chi) whose norms are definite over R. The first test agrees at
  the points tested: the z^3 block drops rank on the complex strain cone u11 = +-i s2 (by 1) and at S = 0 (by 2); the
  fibre jumps on h^2 + P^2 = 0 and on W = 0 (`PRIOR_ART.md`, item 5).

## 3. What is wanted (directions, not a programme: follow what turns out to be structural; add your own)

A. **Name the general obstruction.** The analogue of M63 and X39 at general 2-jets: the fibre directions (the five
   invariant ones and their odd partners; at level 8 the seven elements of ker T_9: g(Re, Im zeta^8), s(Re, Im
   zeta^8), s(x^8), kk(Re, Im zeta^7) + stream; at level 7 the two directions invisible at stage 9), their columns on
   the 21 z-type rows as identities in the 2-jet (and the 3-4-jet where they enter), the pivots (are they the real g
   = W(0)/2, a complex Hess_perp chi and the complex strain?), the 14 functionals (which have constant coefficients;
   which are axis derivatives of lower ones), and, if it extends, the canonical image at every stage. Prove or
   disprove the general re-centring identity: for all 21 z-type monomials c [Phi_6(y)]_(a,b,c) =
   [D Phi_5(y)[xi(y)]]_(a,b,c-1) with xi the full re-centring vector at a general axis-type jet, so that stage 10 is
   "xi(y) is tangent to the stage-9 scheme" and M37's Prop. T is its 2-jet projection.
B. **The odd sector near the invariant family.** At invariant stage-9 jets the odd sector is square at stage 9
   (3 + 3 functions on 4 odd unknowns and (P, u11)) and gets 9 new functions at stage 10. Is the linearised odd
   stage-10 system injective at every invariant stage-9 jet (a "(TR_10)"), and if not, where (only on H, and there
   only where the 9 new odd rows vanish on the kernel vector)? If it holds with an explicit failure set, then near
   the invariant family every stage-10 jet is invariant and (AXG_10) there reduces to (AX)(i); say exactly what is
   proved and what is pointwise. Real points of H (M56, M65) are concrete test points. What does this say about Y'
   as the pitchfork branch?
C. **Y' away from the invariant family.** What the 14 functions do on Y': how many are independent along Y' (rank of
   their differential on the 3-fold), which graded pieces (z-exponent, invariant-type or odd-type) already fail at
   M36's real jets, how Prop. T's two conditions (M37's curve C) sit inside the 14, and whether a structural argument
   (positivity from complex pivots, M65 N3; first integrals, M37 Prop. F) excludes real non-invariant jets at stage
   10, or only a pointwise one is possible.
D. **The strata where the structure changes**: S = 0 (the z^3 rows lose their pivots; M36: rho_10 -> 0 with the
   strain; U11), W = 0 (fibre 10; jets with strain extend there, X7, M36), Hess_perp chi = 0 (fibre 11), and
   (A*_10)'s hypersurface A = 0. Count functions minus unknowns there (K9) and say whether some stratum needs a
   later stage or another statement.
E. **What this says about (AXG_10) / (A*_10) and Theorem G / G*:** a reduction (exactly which statement remains
   besides (AX)(i), on which set), or a reason why none exists; whether M37's arc formulation (T.2) or the maximum
   formulation of G* is the better finite statement in the light of the structure.

## 4. What we learn

- If it works: the general case is understood in the same terms as the invariant one; the obstruction that removes
  strain off the symmetric type is named (and, ideally, the non-invariant part of (AXG_10) is reduced to (AX)(i) plus
  an explicit, small statement), so Theorem G / G* depend on the same bottleneck as Theorem 1 and nothing else.
- If it fails: we learn where the analogy breaks (the odd sector not triangular, pivots that vanish on real sets, no
  general re-centring identity, an odd rigidity that fails on a real set), which tells whether (AXG_10) is the right
  finite statement for the general case or needs another stage or another formulation.

## 5. Required reading

`PRIOR_ART.md` (this directory) and the list in its "Required reading" section, in particular: K5, K9, K28, K45, K71,
K72, K7, K20, K25, K46 (`knowledge/INDEX.md`); `knowledge/attempts.md` sections "(AXG_10) / (A*_10)" and "Q5"; the
facts listed there (`swarm/sw facts show <id>`); `swarm/M32/theorem.md` Sec. 3-4; `swarm/M36/theorem.md`;
`swarm/M37/theorem.md` Sec. 1-4; `swarm/ORCH/referee_round3.md` sections M36, M37; `swarm/M63/result.md` Sec. 2-5,
9-10; `swarm/X39/structure.md` Sec. 2; `swarm/M64/result.md` Sec. 1.1, 6; `swarm/M18/theorem.md` Lemmas 1-2;
`swarm/M40/result.md` Sec. 6; `swarm/M65/result.md` Sec. 2.2, 7; `rounds/R9/IDEAS.md` I16, I5, U2, U11, U12.

Tools (read before writing new ones): `prior/general_pooled.py` (general pooled engine: fibre and image at any 2-jet,
seconds; options in its docstring; `prior/run_all.sh` reproduces the logs); `swarm/M63/review/ref_engine.py` (named
directions, parameters symbolic, python-flint; invariant only: generalise it as a second engine);
`swarm/X39/review/ref_pooled.py`, `swarm/X39/allstage_symbolic.py` (all stages); `swarm/M36/jetsys.py`, `jetlib.py`,
`refine.py`, `cert9.py` and the jets `swarm/M36/runs/real_jet9_{a,ell}.json`, samples `runs/s9_seed2.npz`,
`runs/samp_A.npz` (local files; float or mpmath, real points of Y'); `swarm/M37/c1_trcurve.py` (the curve C);
`swarm/M40/m40_engine.py` (the invariant odd system M(y)); M56's and M65's real jets on H.

## 6. Standards

- Evidence words of `rules/COMMON.md`. Identities in the jet with the parameters symbolic (2-jet at least) are the
  target; ranks at points are CLAIM for all jets (K20: points miss exceptional sets). Counts are heuristics (K9).
- A decisive claim (a general identity, an injectivity statement, a reduction) needs a second engine: the pooled
  engine against a named-direction engine (generalised from `ref_engine.py`), and M36's `jetsys` as a numeric third
  where useful; or a hand proof re-derived independently. Negative controls in every checker.
- Real jets: exact or multiprecision data (40-digit rationals of M36's certified jets worked); float64 gives wrong
  ranks at real jets (K46). A float search for stage-10 jets is not a route (K25).
- Jets are not fields; a statement at stage L is a statement about jets. Say which hypotheses ((AX)(i), W != 0,
  S != 0, real) each conclusion uses, with a case table for any reduction (K33).

## 7. Limits and stop criterion

- Cores 8-11, 3 GB, `swarm/sw run M66 ...`; one heavy process at a time. No cluster requests; no msolve campaigns
  or plane eliminations (the user ranks ideas above them; TS10e shows the cost). Do not try to decide (AX)(i).
- Stop when the directions you chose are explored (the general obstruction described, and its consequence for
  (AXG_10) / (A*_10) stated as a reduction, an obstacle, or "no reduction, because ..."), or when your context is
  nearly used up. Before stopping: `result.md` with what was tried, observed and suggested (evidence words), the
  section "What this says about the structure", new ideas and unexplained observations, and suggested next routes
  and uses of your tools; `NOTES.md` kept current throughout (`rules/LANE.md`).
