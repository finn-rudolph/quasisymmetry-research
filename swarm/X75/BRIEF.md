# X75: (R5) with nonconstant curvature: the poles of the curvature at level 5, and the orbits in E_6

Brief by the brief writer (3 Dec). Problem from the user and the orchestrator: (R5) [4033d044] in its open case,
nonconstant curvature at level 5. This is a development lane on X73's open questions.

## The problem

Definitions are in `statements/N_closed_axis.md` (QS germ, constants, "Level n") and M126 `lane/result.md` Sec. 4.1
and 7. A **solution of levels <= 5** is the axis data (K, g, Q) on an arc with W != 0, together with twelve
constants. The levels-<=4 part is an integral curve of M126's flow X (Prop. 7.1) with the lower constants (h_F, h_FF,
omega_F, omega_G, l_FF, l_FG, l_GG) and Xi_4 = h_FFF constant. Level 5 holds iff the rational functions
Phi = (w_0, Xi_4, M, L) are constant along the orbit [d5aef20e].

**(R5):** is every solution of levels <= 5 Killing? Real data are what (N) needs.

The constant-curvature case is settled: constant curvature implies Killing at all constants [90f798f4]. Hence (R5)
holds iff the curvature k = K Kbar is constant along every level-5 solution. Two cases remain open; settle as much
of them as you can, at all constants:

1. **Algebraic orbits with nonconstant k.** A nonconstant k on the compact normalization of an algebraic orbit has a
   pole, so excluding every pole type of k at level 5 forces constant curvature. By X73's table [58f63063] there are
   three pole types: alternative 1 (x, l bounded, x^2 -> h_F), alternative 2 (l^2/k -> -1, bounded x and torsion)
   and alternative 3 (x unbounded; three residues with lower-constant conditions). For real elliptic constants off
   the hypersurface 81 h_F l_FG + 23 (h_F omega_F + h_FF) omega_G = 0 and the three alternative-3 loci, only
   alternative 2 can occur. Exclude alternative 2 at level 5 at all constants, then alternatives 1 and 3 on their
   loci. The zeros of k (the branches A^2 = 1, (B - A)^2 = 1) are a fallback if a pole type survives.
2. **Orbits whose Zariski closure has dimension >= 2.** These lie in E_6 = {rank d(Phi, D Phi) <= 6} [145cd31a].
   The target is **"no moving orbit lies in E_6"**, which says every level-5 orbit is algebraic. "E_6 is empty" is
   stronger than needed and may be false: D w_0 = 0, so d(Phi, D Phi) has 13 nonzero rows on the 8-dimensional
   quotient. Rank <= 6 then has expected codimension (13-6)(8-6) = 14. That is more than 8 at fixed constants, but
   less than the 15 dimensions of state times lower constants. Adding D^2 Phi gives an expected codimension of 26.
   This is a heuristic count. A moving orbit in E_6 has an X-invariant closure S with dim S >= 2 on which Phi is
   constant. All orbits in S are then level-5 solutions with the same constants.

## What is known (pointers; do not re-derive)

- **The flow and the level-5 functions.** X64's export `swarm/X64/lane/r4_exact.json` (Q2, Qb2, ImQQ3, Xi; state K0,
  Kb0, g0, gb0, Q0, Qb0, Q1, Qb1, J, Bishop gauge; the right-hand side is in `swarm/X73/brief/rank_test.py`,
  `orbit`). The level-4 and level-5 rows are in `swarm/X73/brief/res_L45.json`. An independent engine
  (`swarm/X73/review/indep_engine.py`) confirmed both on general axes. M and L are defined by X73 `fibers.md`,
  Lemma 1 and the compatibility lemma.
- **X73's results.** Algebraicity off E_6, the dimension bounds and properness of E_7 at all constants
  ([145cd31a]; `fibers.md`). The table of zeros and poles of k with its proofs ([58f63063]; `curvature_ends.md`,
  `small_curvature.md`; intrinsic variables and certificates in `curvature_pole.py`,
  `curvature_ends_certificate.py`). Constant curvature ([90f798f4]; `constant_curvature.md`). Q = Qbar = 0
  ([8af2d63b]). X73's technique for "all constants" uses state scalings whose highest parts contain no lower
  constant (`fibers.md`, uniform properness).
- **Brief writer's first test** (scripts and outputs in `brief/`; exact mod p = 67108837 unless marked; internally
  checked, unrefereed):
  - *Alternative 2 is the principal Painleve balance of X* (exact over Q(i), constant-free; `alt2_kovalevskaya.py`).
    In complex arclength sigma = s - s_0, Bishop gauge: K, Kbar, g, gbar, Q, Qbar have simple poles, Q1, Qbar1 double
    poles and J is o(sigma^-4). With gauge c = 1 the leading coefficients are K = 1, Kbar = -4, g = x_0,
    gbar = -4 x_0, Q = -1/8, Qbar = -2, Q1 = 1/8, Qbar1 = 2, with x_0 free; then k ~ -4/sigma^2. Only omega_G enters
    the dominant part (in DJ), and the exponents do not depend on the constants. The Kovalevskaya exponents are -1,
    0, 0, 1, 1, 2, 2, 3, 4, so the family is full-dimensional and generic orbits of X have such poles. Excluding alternative 2 therefore means excluding the
    generic behaviour of the levels-<=4 flow.
  - *Logarithms* (`alt2_laurent.py`, `alt2_constprobe.py`; CLAIM, a few random constant points). The resonances 2, 3
    and 4 each carry one compatibility condition, and each fails generically:
    - O2 is quadratic in an order-1 coefficient and involves h_F, h_FF, omega_F, omega_G.
    - O3 is linear in an order-2 coefficient and also involves the l's.
    - O4 remains after O2 and O3 are repaired.

    The other resonance-2 direction is w_0 and is always compatible. So the log-free Laurent solutions form a
    family with 3 free parameters at fixed constants and w_0, plus s_0. At a place of an algebraic orbit one expects
    no logarithms and sigma to be a local parameter, so the pole has order 2. Prove what you use.
  - *Phi along log-free solutions* (two points, seeds 2 and 4: `alt2_logfree_point_{2,4}.txt`; CLAIM). Controls:
    w_0 is constant to the precision computed. Xi_4 is regular: level 4 puts no polar condition here. **M (all four
    components) and L have poles of order exactly 8.** The 4x4 cubic-recovery determinant has valuation -4 instead of
    its nominal -14, since a - b ~ sigma^2. So level 5 puts up to 40 polar conditions on a family with 3 parameters
    plus the constants: alternative 2 is expected to die at level 5, while level 4 alone leaves it alive. The leading
    polar coefficients are not universal multiples of one vector; they depend on the point.
- **The degree count alone does not close the algebraic case.** D is a meromorphic vector field on the
  normalization, and the sum of its orders is 2 - 2g. Its order is +1 at an alternative-1 pole, 0 at a log-free
  alternative-2 pole of order 2, 0 at a simple zero of k with B != 0, and positive at equilibria in the closure.
  Genus 0 with two positive places is therefore consistent, as in the helical case. The count can help only after
  every place type is known, including those where the orbit leaves the chart while k stays finite.

## What is wanted

- **Primary.** A proof at all constants that no solution of levels <= 5 has an alternative-2 pole of k. Use exact
  leading parts in which the lower constants do not occur, or another uniform argument, not sampled constants.
  - What we learn if it works: for real elliptic constants off the explicit hypersurface and the alternative-3
    loci, every algebraic level-5 orbit has constant curvature and is Killing.
  - Where a counterexample could still live: transcendental orbits in E_6 (upper values of dimension <= 3), the
    explicit lower loci, and the complex strata K Kbar = 0 and one-sided Q = 0 [4033d044].
  - Then do the same for alternatives 1 and 3. That completes the algebraic case at all constants.
- **Secondary.** Progress on E_6. Rule out a moving orbit in E_6, or confine it to an explicit locus. Or measure:
  for example dim Z, Z = {D Phi = 0}, or the rank locus with D^2 Phi, at random constants mod p, and a constant-free
  top-part version.
  - The alternative-2 analysis may reach transcendental orbits as well. If no psi-series solution at alternative
    2, with or without logarithms, has Phi constant, then no level-5 orbit, algebraic or not, meets the principal
    balance. Its closure then avoids the open alternative-2 stratum at infinity. Judge whether that leads anywhere.
- **If it fails.** A log-free alternative-2 solution along which the polar parts of M and L vanish is an explicit
  local level-5 germ through a pole of k. Give it exactly. It is the object to test at level 6 or globally. If the
  polar system is consistent on a positive-dimensional set at all constants, say so: then the local route at
  alternative 2 is closed and a global argument is needed.
- `result.md` answers the critic's test (`rules/BRIEF_REPO.md`): where a counterexample can still live after your
  result, as an explicit set.

## Angle

X73's open questions and next steps: the poles and zeros of the curvature, and E_6. Prefer structure to case
lists. A valuation or weight argument that holds at all constants is worth more than more balances. Computation
serves exact checks and decisions between routes. A statement on sampled constants says nothing about isolated
exceptional values; P* (M132) is one.

## Setup

- Agent: Astra (gpt-6.2-astra), maximum effort, in the repository (`swarm/ORCH/codex_lane.sh`). Rules:
  `rules/LANE.md`, `rules/COMMON.md`.
- Cores 0-3 (`swarm/sw run X75 ...`), memory 3 GB (`SW_MEM_GB=3`). Beside you: M132's referee (cores 4-7), M136's brief
  writer and then lane (8-11), the independent lane X76 (12-15).
- Time limit: 4 hours from the start, 3 Dec 08:40.
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).

## Reading

`statements/N_closed_axis.md`; M126 `lane/result.md` Sec. 4.1, 7 (Prop. 7.1); X73 `result.md`, `fibers.md`,
`curvature_ends.md`, `small_curvature.md`; this lane's `brief/` scripts and outputs.
