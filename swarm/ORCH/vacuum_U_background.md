# Vacuum class (b) on the rank-two stratum U: where things stand (15 Nov 2026, for lanes M20, M21, X15, X16)

Orchestrator's summary for the four lanes started on 15 Nov. The refereed sources are `reports/quasisymmetry.tex`
(Section `sec:round3`) and `swarm/ORCH/referee_round3.md` (sections M16, X3, X7, X10, M18, X12, X13); read those for
anything you use. Statements marked "orchestrator's derivation" below are NOT refereed: check them before relying on
them.

## The question

Vacuum, weakly quasisymmetric, class (b) (C = u.B a non-zero flux function, normalised to 1), locally:

    E:  Delta chi = 0,   div u = 0,   [u, grad chi] = 0,   u . grad chi = 1,       B = grad chi.

(M16 Sec. 1, accepted.) Then u(F) = 0 and u(G) = 0 follow, F = |B|^2, G = B . grad F. Symmetric <=> u Killing <=>
S_u := sym grad u == 0. U = {G != 0, dF ^ dG != 0}. By X7 Lemma 2 + X10 (refereed): a vacuum QS field with nested
toroidal flux surfaces around a regular axis and |B| varying on them has its jets in U on an open dense set, and on U
a magnetic (Euclidean) symmetry forces u Killing. So the local question is:

    Is there a germ (formal, or analytic) of a solution of E at a point of U with u not Killing?

"No" (a rigidity theorem on U, even only at the level of formal jets) would settle the vacuum part of the search
locally. "Yes" would decide the first open stage (stage 10, below) and every later one.

## Jets (M16's levels: chi_k has level k, u_{k-1} has level k; stage L = all equations of level <= L)

- Exact structure (M16, accepted): symbol kernel L + 5, C(L-1,2) syzygies, C(L-2,2) genuine conditions at level L
  (1, 3, 6, 10, 15, 21, 28, 36 at L = 4..11); gauge 5-dim (rotations, x-scaling, chi-scaling).
- Non-symmetric jets exist through stage 9: dim Z_L = 28, 35, 40, 42, 40, 33 at L = 4..9 (M16, float, clean ranks);
  certified real non-symmetric stage-9 jets on U (X3; X12 a second one; Arb/interval contraction certificates).
- Stage 10: 28 conditions on a 23-dim quotient of Z_9: overdetermined by 5. This is a COUNT, not a proof; the symmetric
  locus is a coincidence of exactly this kind (rank 12-13 there).
- M18 Lemma 1 (accepted; X12 proved it at every level L >= 4): on Z_{L-1} the genuine level-L conditions are exactly
  the degree-(L-4) Taylor coefficients of Phi = Delta(u . grad |grad chi|^2), computed from the stage-(L-1) jet. Stage
  10 = {[Phi]_6 = 0} on Z_9: 28 cubic polynomials, no projector, no level-10 unknowns. Key identity: for curl-free B,
  u . grad F = B . grad(u . B - 1) + B . [u, B].
- M18 Lemma 2 (accepted): first-generation transfer; on U its rank is L - 1 iff the base-point strain S_u(0) != 0, and
  L - 3 iff S_u(0) = 0 (the symmetric, u0-invariant kernel directions are visible only through the strain). Over C the
  rank drops on the quadric (a^2+2)^2 s^2 + 4(a^2+1) t^2 = 0, which has no real points: a purely complex-algebraic proof
  may meet complex solutions there.
- M18 Lemma 3 (accepted): no non-trivial isometry fixing a point fixes a jet in U.
- M18 Proposition 4 (certified): a non-symmetric, rank-two, stellarator-symmetric stage-10 jet with G(0) = 0 (just
  outside U). So any rigidity proof at stage 10 MUST use G != 0.
- X12 (certified): two open regions of Z_9 cap U do not extend to stage 10 (around X3's point, infinity radius 0.01,
  residual >= 3.27; around X12's own point, radius 1e-10). Searches: no zero, no global minimum; endpoints at guards.
- X13 (exact over Q, Bezout certificate): one explicit 3-jet on U does not extend even to stage 9. Its 17-variable
  F_p model of stage 10 with a fixed 2-jet (`swarm/X13/runs/full2_p32003_L10.json`, localized
  `full2_rank_p32003.json`) crashed msolve under a 6 GB cap. Brute-force elimination of the full problem is not
  feasible on this machine.

## chi-only form (M16, not rechecked by the referee)

On {dF ^ dG != 0}: u = e/W with e = grad F x grad G, W = e . B = det(grad F, grad G, grad chi) (W != 0 there since
u . B = 1). With H := B . grad G: [u, B] = 0 <=> T := det(grad F, grad G, grad H) = 0, and div u = 0 <=>
Q := det(grad F, grad G, grad W) = 0. So E on U <=> {Delta chi = 0, T = 0, Q = 0} for chi alone.

## Orchestrator's derivation (unchecked): the intrinsic frame on U

Take (F, G, chi) as coordinates (legitimate where W != 0). Then u = d/dchi (u(F) = u(G) = 0, u(chi) = 1). With
g^{ij} = grad x^i . grad x^j: g^{chi chi} = F, g^{F chi} = G, g^{G chi} = H. [u, B] = 0 <=> H = H(F, G);
div u = 0 <=> det(g^{ij}) = W^2 with W = W(F, G); then Delta chi = 0 <=> d_F(G/W) + d_G(H/W) = 0, a condition on
functions of (F, G) only. The remaining unknowns are g^{FF}, g^{FG}, g^{GG} as functions of (F, G, chi), tied by the
determinant, and the metric must be FLAT (Riemann = 0). Symmetric <=> these do not depend on chi.

## Useful identities

- For any vector fields: u(g(B,B)) = (L_u g)(B,B) + 2 g([u,B], B), and L_u g = 2 S_u. So on solutions S_u(B,B) = 0.
- div[u, B] = u . grad(div B) - B . grad(div u) for curl-free B (the syzygy).
- Symmetric solutions on U exist (axisymmetric and helical vacuum fields with |B| varying); the swarm's exact seeds
  are in `swarm/M16/seeds.py`.

## Tools and rules

python-flint 0.9 in `.venv` (nmod_mat, fmpz/fmpq_mat, Arb, mpoly), sympy, mpmath, jax, Singular 4.4, msolve 0.11,
Julia 1.12 + HomotopyContinuation.jl (precompiled; batch work into one script). Code from other lanes is reused by
path; copy scripts that write into their own directories before running them. Memory: one heavy job per lane at a
time, SW_MEM_GB at most 4 (the machine has 15 GB and four lanes run).
