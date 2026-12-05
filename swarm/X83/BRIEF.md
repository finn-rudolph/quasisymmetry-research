# X83: (T) by the uniform programme, with a finite case tree

Brief by the second brief writer (4 Dec; the first stopped at 21:33 before writing one). Problem from the user and the
orchestrator: P3 of `rounds/R16/STRATEGY.md`, after the three referee addenda of 3-4 Dec in `swarm/X78/REVIEW.md`.

## The problem

**(T)** [a6f912ca]: for every choice of the lower constants and of w_0 != 0, the fixed-w_0 chart K Kb Q Qb != 0
carries no irreducible X-invariant subvariety S of dimension >= 2 on which Phi = (w_0, Xi_4, M, L) is constant. Here X
is the level-<=4 flow and Phi its level-5 first integrals [d5aef20e]. With the algebraic case excluded [c398917b],
(T) is equivalent to (R5) on that chart [4033d044]. (R5) gives (N) on W != 0 without any symmetry assumption
(M126 Cor. 3.1).

At generic constants (T) has CLAIM evidence (sections at two primes, a probability bound for threefolds; see
[a6f912ca]). What is open is uniformity in the constants.

**The uniform programme.** t = 1/k is nonconstant on S (X75, CLAIM), so S has primes (divisorial valuations) over
t = 0. Every such prime is invariant ([29f45d4d] (a), CLAIM). Classify the primes by how D acts on the valuation ring
and by pole orders: logarithmically regular or not; the pole orders of the positions c, d, of the centre x and of
the spin z = 2(c - d) - beta t. Exclude each class by a local valuation argument whose final contradiction does not
depend on the constants, or forces a residue that varies to be constant. If every class is excluded, S cannot
exist. Notation and the classes are in [29f45d4d].

**The task.**

1. Write the case tree to depth 2. Give every node, the results that close it with their grades, the CLAIM inputs it
   rests on, and the nodes that are open.
2. Prove that the tree is finite, or name the node where it branches without end.
3. Close open nodes. The first open node is the varying-centre square-root wall (below). The first test suggests it
   closes at the residue level, except on one explicit low-weight stratum of the constants.

**Early test of failure** (STRATEGY P3). The programme is a patchwork if either:

- the open nodes increase at depth 2; or
- a node depends on the constants other than through finitely many of lowest weight.

Then stop it, record where and why, and say so: (T) then rests on other routes and on evidence.

## What is known

**Closed, ACCEPTED** (statements and scope in `swarm/X78/REVIEW.md`: addendum 2026-12-04, C7 and C8; addendum
2026-12-04 (second), verdicts 5(a) and 5(b)):

- constant centre at a logarithmically regular prime with bounded quadrupoles [a5f03b8f];
- C7: no prime with p = 1 and bounded centre at a generic position prime of a threefold that is generically finite
  over the positions;
- logarithmically regular primes at h_F != 0:
  - x and Dk/k are bounded;
  - z has exactly the pole order of sqrt(k) (the square-root wall);
  - the centre residue X is not constant (5(a), and C8 on the wall);
  - so only the wall with varying centre is left;
- at h_F = 0, by-products of the same computations:
  - x and Dk/k are bounded;
  - the spin pole order w is at most 2, and w = 2 is impossible;
  - 1 < w < 2 forces X = 0.

**Accepted in outline, on X75's CLAIM inputs** (X78 REVIEW, verdicts 1, 2, 4, 7):

- a threefold dominates the positions (t, c, d), with degree <= 17;
- at its generic position prime p >= 1, with m = p only at m = p = 1, omega_F = 4, l_FG = -2 omega_G;
- formal separatrices, Reeb stability and tree fibres on surfaces.

**CLAIM inputs the tree rests on:**

- X75 verdict 9 (`swarm/X75/orbit_closure.md`): dim S <= 3, the velocity-boundary classification, the degree bound
  23, and t nonconstant. The bound 23 also bounds the ramification, hence the denominators of the pole orders. X78
  used it for the tie sweep through e = 23 (`swarm/X78/irregular_ties.md`);
- X75's velocity-leading field for p > 1.

**Open nodes as the referees list them:**

- the varying-centre wall at h_F != 0;
- h_F = 0, logarithmically regular:
  - X = 0 with 1 < w < 2;
  - 0 < w < 1;
  - the wall w = 1;
  - bounded positions with X = 0;
- at p = 1: polar centres m = p = 1, and intermediate centres 0 < -v(x) < 1;
- p > 1, including the supercritical tie p - m_+ = 1/2 with omega_F != 4;
- surfaces and non-generic primes. C7 uses two algebraically independent position residues, which a surface lacks.
  Also open there: polar leaves with infinite holonomy, and non-tree fibres.

The strata K Kb = 0 and one-sided Q = 0 are outside (T).

**Tools that work at every ramification index** (X78 REVIEW, addendum 2026-12-04, "What a lane on (T) ... can build
on"):

- the normal-minor lemma;
- divided syzygies, once and twice;
- the level curve at infinity;
- the Taylor homomorphism with the exponent semigroup and the isolation of q^1;
- the log-degree bound at the first resonance;
- residue elimination with the derivation applied before passing to Q(B);
- the varying-centre continuation of 5(b).

Engines that read only the raw rows (`swarm/X64/lane/polys/C3.txt`, `swarm/X73/brief/res_L45.json`):

- faces and the Taylor engine: `swarm/X78/review/cont/wall/own_engine.py`, `own_face.py`;
- transverse jets: `swarm/X78/review/v5/own_logjets.py`;
- critical-scale rows: `swarm/X78/review/cont/critical/own_rows.py`, `own_axis2.py`.

**First test: the varying-centre wall** (brief writer; CLAIM: mod 32003 and 65521, one engine, unrefereed; scripts and
outputs in `brief/`, all of it reproduced by `bash swarm/X83/brief/run_first_test.sh` in about 1 min).

- **The system.** Residue unknowns X, B = Z^2 (Z = Tz a unit), L = res Dk/k, P = res Dz/z. Scale h_F to 1. Then
  D_0 X = 1 - X^2, D_0 B = B(2P - L), and X varies, so X is transcendental over the constants. The 13 wall faces
  with X free are in `brief/vwall_faces.txt`, made by `brief/vwall_faces.py` from the referee's engine. C3 and W11
  agree with `swarm/X78/logarithmic_unbounded.md` lines 76-88.
- **W and M.** As at X = 1, they are linear in D_0 L, D_0 P with determinant -B(B - 1)(B - 4). Off B = 1, 4 they
  define a residue vector field V on (X, B, L, P).
- **The constants drop out.** They are D_0-constants, so along the residue they become polynomials in X with
  constant coefficients:
  - hFF, omega_F, omega_G enter C3, H31, H32, H43, H44 (and products in H30, H42) only through
    q(X) = omega_F X^2 + 2 omega_G X + hFF;
  - hFFF, l_FF, l_FG, l_GG enter H30, H41, H42 only through
    r(X) = hFFF + 6 l_FG X + 3(l_FF + l_GG) X^2 + 2 l_FG X^3;
  - the top constants enter H40 only.

  H32 gives q and H42 gives r as functions of the state. Then q''' = 0 and
  r' - X r'' + (X^2 - 1) r'''/2 = 0 (d/dX = V/(1 - X^2)), together with H43 and H41 after substitution, are
  equations free of the constants. C3, H31, H44, H33 and H30 become identities.
- **N = W31 factors.** After W and M, N = (B - 1) F G8 with F = BL - BP - BX - 2L + 4X, which is V-invariant, and an
  irreducible G8 of degree 8 (`brief/vwall_N.out`). At X = 1, F is C8's linear factor.
- **Results, for every complex value of the constants.** Only N, q''' = 0, H43 and H41 are used, with their
  V-derivatives; H40 and the r-condition are not needed off B = 1, 4. The saturation is by B(B - 1)(B - 4)(1 - X^2).
  - **Branch F.** The solution set has dimension 2. Closed under V, it drops to dimension 1, then 0, then the unit
    ideal after three rounds (`brief/vwall_branch_F_inv.out`, 10 s).
  - **Branch G8.** With one round of V-derivatives, the fibre over a random X = X0 is empty: at two values of X0
    mod 32003 and one mod 65521. Without that round the fibre is a curve. So no component on which X varies
    survives (`brief/vwall_slices.out`, 1 s each).

    This slice test is also run on F, where it agrees.
  - **B = 1** (B constant, so P = L/2): the unit ideal at both primes, with q and r as unknown jets
    (`brief/vwall_exc_B1_*.out`).
  - **B = 4: one survivor.** The residue trajectory (B, L, P) = (4, 4X/3, 2X/3) solves every face, H40 included,
    with all 12 constants as unknowns. It exists only on the stratum, in units h_F = 1:
    - hFF = hFFF = 3;
    - omega_F = omega_G = l_FG = hFFFF = m_FFG = m_FGG = m_GGG = 0;
    - l_FF = -l_GG = m_FFF/3, with m_FFF free.

    Files: `brief/vwall_exc_B4_direct5_*.out` (five rounds of D_0) and `brief/vwall_exc_B4_*.out` (q, r jets).

    As X -> ±1 it tends to C8's equilibrium (B, L) = (4, 4/3) and its mirror. C8 excluded that equilibrium at the
    first transverse layer, through H40. A guess, unchecked: 5(b)'s varying-centre continuation may carry C8's
    exclusion over, since this p^0 trajectory is explicit.
- **Reading.** At the residue level the node closes for all constants except one explicit trajectory. That trajectory
  lives on a stratum fixed by constants of low weight, plus a one-parameter family in the top weight, and it needs
  one transverse layer. This is the pattern P3 hopes for.

  Not yet done:
  - everything over Q;
  - the transverse layer at B = 4;
  - a full invariant-part computation on G8, instead of the slice test.

## What is wanted

- The tree (task 1) and the finiteness question (task 2), answered plainly. A tree that is finite but rests on CLAIM
  inputs is worth having: say which.
- Every node closed by the lane: a written proof, or an exact computation over Q with the guards stated. The
  varying-centre wall first: branches F and G8, B = 1, and B = 4 with its survivor. Then its place in the tree: the
  log-regular branch at h_F != 0 would then be closed in full.
- For every open node: its residue unknowns, how the constants enter (which, and at what weight), and the first
  equation that does not close.

**If it succeeds** (finite tree, all nodes closed): (T) holds at all constants, so (R5) holds on the guarded chart
and (N) on W != 0. This is proved only once X75 verdict 9 (CLAIM) is upgraded too. A counterexample could then still
live only:

- on the strata off the chart: K Kb = 0, one-sided Q = 0;
- at W = 0 on the axis ((AX0));
- with pressure;
- among smooth non-analytic fields.

**If it fails at a node:** that node is where exceptional constants can live, with an explicit description. This is
what the dense eliminations could not give. The strategy's odds for this route are 20-25 % within three rounds.

## Angle

STRATEGY P3: the leading parts at infinity do not contain the constants. The constants enter through lower layers,
lowest weight first, so the cases should form a tree whose nodes are free of the constants. The first test adds a
device for nodes where a residue varies: constants are D_0-constants, so they become polynomials in the varying
residue with constant coefficients, and they can be eliminated by differentiation.

## Setup

In the repository. Astra (Codex), effort xhigh. Cores 0-7, memory 3 GB on the workstation; heavy steps go to the
cluster, which the lane has. Time limit 4 h from 4 Dec 22:25.

## Reading

- `rounds/R16/STRATEGY.md`, P3 (one paragraph).
- Graph: a6f912ca, 29f45d4d, a5f03b8f, d5aef20e, 4033d044.
- `swarm/X78/REVIEW.md`:
  - addendum 2026-12-04, sections "C7: the reading", "C8: the reading", "Open questions", "What a lane on (T) ... can
    build on";
  - addendum 2026-12-04 (second), "The reading of (b)", "Verdicts", "Open questions".
- `swarm/X78/stationary_wall.md`, `logarithmic_unbounded.md` (lines 1-70, 76-88), `critical_faces.md`,
  `irregular_position.md`, `irregular_ties.md`, `polar_geometry.md`.
- `swarm/X75/orbit_closure.md` (the inputs of the tree's root).
- `brief/vwall_branch.py`, `brief/vwall_exc.py` and their outputs.
