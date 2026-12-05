# X88: dim S <= 3, the orbit-closure dimension bound under (T)

The problem is `swarm/X86/REVIEW.md`, Next steps 2: X75's orbit-closure dimension bound (X75 REVIEW, verdict 9;
graph [29f45d4d] (a), CLAIM). Re-derive it, or certify it, in the form (T) [a6f912ca] uses. Then do the same for
X75's velocity inputs to X78's threefold reduction, which come from the same computation.

## The problem

**Setting** (X75 `orbit_closure.md`, X64's coordinates):
- Fix arbitrary complex lower constants and w_0 != 0. Normalize delta = w_0/(2i) = 1 by the spatial dilation.
- Work on the 7-dimensional fixed-w_0 frame quotient, with coordinates t = 1/k, a, c, d, u, v, eta, on the chart
  K Kb Q Qb != 0 (so t c d != 0).
- D is the level-<=4 field. Phi = (w_0, Xi_4, M, L) are the level-5 first integrals [d5aef20e]. The positions are
  (t, c, d).

**(D3).** Let S be an irreducible D-invariant subvariety of this chart on which Phi is constant and t is not constant.
Then dim S <= 3.

Constant t means constant curvature, and then D = 0 on S by [90f798f4]. (D3) is all that (T) needs. X75 proves
more: dim V(D^n Xi_4 : n >= 1) <= 3, upper values of dimension <= 1, and the truncation order 5547. None of these is
needed here.

**A route already written in X75** (all of it CLAIM; verify it, repair it, or replace it):
- **(I) dim S <= 2 dim B**, where B is the closure of the position image.
  - Over the position field, (a, u, v) are affine in the velocities (Dt/t, Dc, Dd) (`orbit_closure.md`, the display
    after the theorem "How many independent Frenet positions must vary").
  - eta is algebraic over the positions and velocities: Xi_4 is quadratic in J, with unit top coefficient
    ([7f4c1a9f], ACCEPTED).
  - (Dt, Dc, Dd) is tangent to B.
  - Hence dim S = 4 forces dim B >= 2, and dim S >= 5 forces dim B = 3. The position-curve case dim B = 1 is
    therefore not needed.
- **(III) dim B = 2 implies dim S <= 3** (`orbit_closure.md`, "A position surface cannot carry a four-dimensional
  closure"; `position_curve.py surface|cylinder`).
  - When cd is algebraic over C(t), the argument is the lambda-coefficient of C_3.
  - Otherwise it uses the ray Dt = 0 at top homogeneous velocity order, h = A + Bq with A in {0, 1}, and the
    cylinder coefficients 64(c + 2Ec) and -392c.
- **(IV) dim B = 3 implies that the generic fibre of S over the positions is finite** (`mixed_velocity.md`).
  - The fibre lies in the following scheme in the velocities (a, u, v, z), z^2 = j: at a generic position and fixed
    profiles, the zero scheme of Xi_4 - h_FFF, the seven level-5 rows and their first two D-derivatives. The upper
    profiles are set to the values of Phi on S.
  - That scheme's projective closure (homogenized before any specialization) has Hilbert function at most that of a
    profile-free top model: (t, c, d) = T(1, 3, 5), velocities scaled by T, T^-1 -> 0.
  - At p = 65537 and 65521 the top model has Hilbert polynomial 4n + 72.
  - The two conics h = a = 0, (i z^2 - u(u+v))(i z^2 + v(u+v)) = 0 lie in every fibre and already account for the
    linear coefficient 4. So the affine part contains no curve.

**Secondary: X75's inputs to X78's threefold reduction.** X78's verdicts 1, 2 and 4 are accepted in outline only as
reductions to these inputs, so (T)'s threefold half still has CLAIM inputs until they are certified too:
- **(V) degree <= 23 (21 if omega_F = 4)** of a dominant threefold over C(t, c, d). This is (IV)'s computation plus
  the exact boundary Hilbert polynomials 4n + 26 over Q(G) and 4n + 30 at G = 0 (`velocity_boundary_hilbert.py`).
- **(VI) the velocity-boundary classification and the velocity-leading field** (`velocity_ends.md`): the two conics
  at a = 0, the two isolated directions at a = 1, and the principal field.

## What is known

- X75's certificates rerun identically, about 1 s each, on the workstation. Rerun script and outputs:
  `swarm/X88/brief/rerun.sh`, `swarm/X88/brief/rerun/`.
  - In the top model at both primes the affine part is empty (unit ideal at h = 1). The excess 72 - 30 sits at
    h = 0.
  - Emptiness does not transfer to the generic fibre; finiteness does (X75 `mixed_velocity.md`, last paragraph).
- The transfer principle (projective upper semicontinuity of Hilbert functions and fibre lengths) is valid as X75
  states it (X75 REVIEW, verdict 9). The following were not checked independently: the hand steps of (III), the top
  model, and the bounds 23 and dim <= 3.
- **Where X75's inputs come from:**
  - the flow from X73's `rank_test.py` and `fiber_rank.py` (X64's export of M126's field);
  - the rows from X73's `pole_symbols.py`.
  - An engine independent from the equations on starts from the raw rows `swarm/X64/lane/polys/C3.txt` and
    `swarm/X73/brief/res_L45.json`, with its own dictionary.
  - Already validated against several lanes: the X84 referee's Frenet jet-ring engine `swarm/X84/review/eng.py`
    (dictionary in its docstring). Also available: the X78 referee's Bishop engine `swarm/X78/review/product_case.py`.
- Under (T) at h_F != 0 everything else is closed at outline grade or better (`swarm/X86/REVIEW.md`, "What follows
  for (T)"): the threefold tree, the surfaces, X84 V6 and V7, and the ratios F/(VL) = 1, -1/3.

## What is wanted

1. A written proof of (D3) a referee can check line by line. Every computation it uses must be reproduced in an
   engine independent of the X75 code path.
   - The top model in (IV) is profile-free. Compute its Hilbert polynomial exactly over Q(i) if that is feasible:
     then no modular transfer is needed. Otherwise compute it at two primes and write the transfer out.
   - Check that the top model is a specialization of the very generators used for the generic fibre, with nominal
     degrees and T-powers that hold at all profiles.
   - Write out the hand steps of (III). In particular: why restricting to the ray Dt = 0 at top order is legitimate,
     and which terms of C_3 are divisible by Dt.
2. Then (V) and (VI), with the same engine.

Give each statement's evidence and engine. You may take another route, or find a shorter proof: (D3) is the target,
not X75's text.

- **If it works:** (D3) and X75's velocity inputs become refereeable. (T) at h_F != 0 would then rest only on inputs
  graded accepted in outline or better. A counterexample to (T) could then live only in a gap in one of those
  inputs, at h_F = 0 (whose tree is open), or off (T)'s chart (K Kb = 0 identically, or one-sided Q = 0).
- **If it fails:**
  - If (III) fails, a fourfold over a position surface with the full tangent velocity fibre survives. That lies
    outside X78's tree, which assumes dim S = 3. Name it with its first surviving equations.
  - If (IV) fails (an own top model with linear coefficient > 4, conics not contained, or a top model that differs
    from X75's), then finiteness of the generic velocity fibre fails, together with the degree bounds 23 and 17 and
    X78's ramification bounds.
  - A top model that differs from X73's `principal_part` also touches [145cd31a], which uses the same export. Report
    it at once (`URGENT` in the status line).

Not your task: the height-three theorem, the position-curve case, the D^7 Xi_4 slice, the truncation 5547, upper-value
bounds, X84 V6 and V7, the ratios, h_F = 0, surfaces, the graph merge.

## Setup

In the repository, with the cluster. Astra (Codex), effort max. Cores 0-7, 3 GB on the workstation (`swarm/sw run
X88`); heavy steps go to the cluster. Time limit 4 h.

## Reading

- `rules/LANE.md`.
- `swarm/X75/orbit_closure.md`: the sections "How many independent Frenet positions must vary" and "A position
  surface cannot carry a four-dimensional closure".
- `swarm/X75/mixed_velocity.md`, `swarm/X75/velocity_ends.md`, and their scripts (`mixed_velocity.py`,
  `position_curve.py`, `velocity_ends.py`, `velocity_ends_finite.py`, `velocity_boundary_hilbert.py`).
- Graph: [a6f912ca], [29f45d4d], [7f4c1a9f] (`swarm/sw facts show <id>`). For the row sources: M126
  `swarm/M126/lane/result.md`, Proposition 7.1.
