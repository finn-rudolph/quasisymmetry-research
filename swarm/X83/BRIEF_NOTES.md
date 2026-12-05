# X83 brief notes (second brief writer, 4 Dec 22:4x)

**Closest earlier work.**

- **X78** (lane, 3 Dec, with three referee addenda on 3-4 Dec; `swarm/X78/result.md`, `REVIEW.md`). It reduced
  threefold closures and the logarithmically regular primes. Graded results:
  - ACCEPTED: the constant centre [a5f03b8f], C7, C8, verdicts 5(a) and 5(b);
  - accepted in outline: dominance and p >= 1.

  It stopped with the open nodes listed in the brief. The last addendum names the varying-centre square-root wall as
  the first open node, with its residue unknowns and its engines.
- **X75**: the velocity-boundary classification (CLAIM) and (R5) for algebraic orbits.
- **M140** (R16): finite uniform forms of (T), (D'_J). That is another route, an elimination in 14 unknowns with
  the constants as unknowns. It is not this lane's.
- **The first brief writer of X83** (stopped 21:33):
  - the 13 wall faces with the centre free (`brief/vwall_faces.py`);
  - at one random rational profile, the residue faces give the unit ideal (`brief/vwall_p32003_seed1.out`);
  - N and its V-derivative share a component.

  I kept its faces script (rerun: identical faces). I deleted its 15 MB Singular log, two empty logs and two
  outputs that `brief/vwall_N.out` supersedes (`vwall_N_d1_p32003.out`, and `vwall_N_d2_p32003.out`, unfinished).

**What is new.** P3's frame (one tree, a finiteness question, an early stop). The first test also adds a device for
nodes where a residue varies. The constants are D_0-constants, so along the varying centre X they become polynomials
in X with constant coefficients: q(X) for hFF, omega_F, omega_G and r(X) for the next weight. They are then
eliminated by differentiating in X. The result is uniform in the constants, with no sampled profile.

**First test** (CLAIM, mod 32003 and 65521; about 1 h; `brief/run_first_test.sh` reproduces it in 1 min).

- On the varying-centre wall at h_F != 0, W and M give a residue field V off B = 0, 1, 4.
- N factors as (B - 1) F G8.
- **Branch F:** the unit ideal after three rounds of V-derivatives.
- **Branch G8:** no component on which X varies (slice test at three random X0, two primes).
- **B = 1:** the unit ideal.
- **B = 4:** one survivor. The trajectory is (B, L, P) = (4, 4X/3, 2X/3) on the stratum
  hFF = hFFF = 3, omega_F = omega_G = l_FG = hFFFF = m_FFG = m_FGG = m_GGG = 0, l_FF = -l_GG = m_FFF/3 (h_F = 1).
  It tends to C8's equilibrium (4, 4/3) as X -> ±1, so it needs a transverse layer.

So the first open node behaves as P3 hopes: it closes for all constants except on an explicit low-weight stratum.
This is the opposite of the early test of failure at this node.

The test does not use H40 or the r-condition off B = 1, 4. It is not exact, and G8 has only the slice test.

**Likely failure point.** Surfaces and non-generic primes:

- C7's exclusions use two algebraically independent position residues. A surface's residue field has transcendence
  degree 1, so the level curve at infinity and the extraction of powers of c fail there (X78 REVIEW, addendum
  2026-12-04, open question 1).
- X78's first review judged that the global configurations (polar leaves with infinite holonomy, non-tree fibres)
  are not reached by local arguments at a prime.

If the tree branches without end, I expect it to be there. Two other weak points:

- the device of the first test needs a varying residue, which the h_F = 0 nodes with X = 0 lack;
- p > 1 rests on X75's velocity-leading field (CLAIM).

In 4 h I expect the tree, the varying-centre wall made exact, and a finiteness verdict at most for threefolds.

**Critic's question.** If the lane succeeds fully, counterexamples remain possible only:

- off the guarded chart (K Kb = 0, one-sided Q = 0);
- at W = 0 on the axis;
- with pressure;
- among smooth non-analytic fields;
- and, until X75 verdict 9 is upgraded, behind its CLAIM inputs.

That is a strict shrinking of the exceptional set: the exceptional constants of (T) disappear. If it fails, the
failing node is an explicit address for exceptional constants, which no dense elimination has given.

**Recommendation: launch.** The first node closes in the way P3 needs, and the tools are ACCEPTED and reusable.

Changes against the problem as given:

- task 3 (close open nodes) added after the tree, with the first node's state from the first test, so that the lane
  starts from it rather than redoing it;
- exactness over Q asked for every closure;
- "for every open node: how the constants enter" asked for, which is the strategy's test made concrete.
