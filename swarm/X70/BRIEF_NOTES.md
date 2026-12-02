# X70 brief notes (brief writer, 2 Dec): no brief written

The lane as given, "field and pressure on a foliation of tori" (`rounds/R14/strategy/astra.md` proposal 1), does not
pass the critic's test, and its exceptional case is already covered. I wrote no `BRIEF.md`. Alternatives are at the
end.

**Closest earlier work.**
- C6 Lemma 2 (`swarm/C6/lemma2_branchA.md`; ACCEPTED, `swarm/P1/NOTES.md` referee R18): on a shell where the QS
  direction is an intrinsic isometry and u.grad|grad p| = 0, the symmetry is Euclidean.
- M45's one-torus test (fact 4db99d57 and the facts after it): a linearised single-torus test on axisymmetric tori.
- X24 (fact b43c8219): free profiles break two-generation finite type for MHS.
- Perrella, Pfefferle and Stoyanov (2022), Theorem 7: the weighted Hodge theory and the straightening of field lines
  that astra's construction uses.
- X66 (the orchestrator's brief for the same lane, dropped after 2 min): nothing kept.

**First test** (run by a sub-agent of mine, core 19, under 2.5 GB; scripts and outputs in `brief/`: `torus.py`,
`test_ratios.py` (+ `test_ratios_N48.txt`), `generic_census.py` (+ `.txt`), `linear_allratios.py` (+ two `.txt`),
`solovev.py` (+ `.txt`)).
- The setup is correct (by hand). beta = B^flat|_torus is closed because J.n = 0, and m*beta is closed because
  div B = 0. The Boozer test is the linear dependence of beta ^ dF / dA and gamma ^ dF / dA. The normal force
  balance is (L_N B^flat)(B) = -p', which is astra's j = -p'/a^2 - (a'/a) F_0. Nothing here needs p' != 0
  beyond J.n = 0.
- Generic tori pass no ratio (numerical, Fourier collocation, PDE residual about 1e-12, N = 32 and 48 agree to
  1e-4). On 23 random tori the smallest normalised singular value over all ratios is between 0.13 and 0.73. The
  sextic is not identically zero, and its real roots move from one point pair to the next. So "at most six" is only
  an upper bound; a QS torus is one on which one ratio passes.
- Symmetric controls pass every ratio (to 1e-14). Non-symmetric tori with exactly one passing ratio exist and are
  easy to build (phi(x) with m(y)). I found no torus that passes every ratio without a symmetry. To first order
  around two symmetric tori, "all ratios pass" survives only perturbations that keep the symmetry (singular-value
  gap 10^5). This supports astra's dichotomy; it does not check her written proof.
- Solov'ev control (exact, sympy): (L_N B^flat)(B) = 8 + 2c = -p'. This reproduces astra's p' = -(8 + 2c). With
  a' = 0 it does not exercise the reconstruction of a(t).

**Why it fails the critic's test.**
- **The all-ratios branch is already excluded.** It gives a circle isometry of (g, m), and the QS direction is then
  that isometry, so L_u g = 0 and u.grad|grad p| = 0. That is C6 Lemma 2's class (Euclidean symmetry); astra says
  so herself. The dichotomy only recognises C6's class from one torus.
- **The ordinary branch is a reformulation, not a reduction.** Every non-symmetric QS equilibrium lives there. Success
  would say that B and p are fixed by the foliation, up to finitely many choices and constants. That is the
  Grad-Shafranov fact (p' and I I' fixed where R^2 varies on a surface) carried to general tori. The profile freedom
  of X24 does not disappear; it moves into the foliation. A counterexample can still live on any ordinary foliation,
  and about that place we learn only that its equations can be written without profiles.

**Likely failure point** (had it run). Nowhere mathematically: the dichotomy is probably true. It would succeed and
settle nothing.

**Recommendation: do not launch X70 as posed.** If the user wants a pressure lane in this slot (astra, cores 12-15),
here are three options, in my order of preference.
1. **The pressure near-axis hierarchy in M126's form** (`fable.md` P3). Every vacuum method of this round (X67's closure
   identities, the ends at infinity proposed for X68) acts on M126's reduced system [7f4c1a9f]. Pressure has no such
   system, although with pressure closed non-planar axes pass third order [e9ddaa30] and fail only at fifth on the known
   families [1c5c866f]. Question: with pressure, which level is the first overdetermined one, how many constants does it
   carry, and does Lemma 4.2 (higher multipoles algebraic) survive? M126's referee names the MHS analogue of Lemma 4.2
   as the missing step (`swarm/M126/REVIEW.md`, Tools, first item). Controls: Solov'ev, and M23's two families. Critic's
   test: it excludes nothing. It defines the place where a counterexample with pressure must live near its axis, as an
   explicit reduced system, and says whether the R14 methods transfer. Astra's foliation language (beta, m*beta, j in
   span{1, F}) is a natural way to write it.
2. **The stellarator-symmetric pressure class** (`opus.md` P2): first the footing of Theorem A_p (the pressure line
   system, M35, accepted in outline), then the obstruction count of (AX_p) with free profile tails at stages 11-12
   over its whole domain, mod p at random points, with a feasibility estimate for one full-domain run. Critic's test:
   if it holds on the whole domain, a counterexample with pressure must break stellarator symmetry, have C = 0, a
   degenerate axis or closed lines. These are explicit hypotheses, not exceptional data. If the free-tail obstruction
   vanishes somewhere, that set is the first concrete place where a counterexample with pressure could live. This is
   computation on the jet route; it needs the cluster, not 1 GB.
3. **The rigidity question on the ordinary branch**, the only form of X70 that answers the critic. On a shell with
   p' != 0, QS with one helicity on every torus, and j in span{1, F_0}, together with the embedding relations of the
   foliation in R^3 (how g and m change along the normal flow): is the QS direction forced to be an isometry of
   (g, m), so that C6 applies? This is the original problem with pressure restated. I see no 4-hour first lane for it
   that is not a neighbourhood or linearised result (M45 already did the linearised single-torus version).
