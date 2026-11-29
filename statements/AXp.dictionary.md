Last updated 2026-11-28 18:37 by M116 (Claude Opus 5.5)

# AXp.md: dictionary for referees and brief writers

`statements/AXp.md` is, byte for byte, `~/Code/astra-AXp/STATEMENT.md` (sha256 071d119a...). M114 wrote it; the
writer's record is `swarm/M114/NOTES.md` (with `MISSION.md`).

Timing:
- M114's last edit was at 01:35:07 on 28 Nov. It reworded the normalisation paragraph of 4.1 and added "(with P, l
  changed accordingly)"; no definition changed.
- That edit came after NOTES.md (01:34) and before the experiment started (01:35:50). The experiment read exactly
  this text.

## The graph fact it states

- (AX_p) [5120c321] (open), with parts (i), (ii-a) and (ii-b), in finite form.
- It is the input of Theorem A_p [190c9e49], proved as an implication; the pressure footing is accepted in outline.

## Form

M114 checked the form against the proof of Theorem A_p and the scope fact: M35 `theorem.md` Sec. 4 (Lemma F_p) and
Sec. 5 (Theorem A_p), and the scope fact [4b2a142b] (`swarm/X53/backbone.md` Sec. 4; `swarm/X53/REVIEW.md` verdict 6).
- **Stage.** Each part has its own stage L >= 5, which may depend on the parameter point. Only real jets count.
- **Parameter scope.** The elliptic pressure region of [4b2a142b]:
  - p0 != 0 for every part;
  - g0 (g0 - 4 hh + 4 s0) > 0 for (i);
  - g0 (g0 - 4 hh) > 0 for (ii-a) and (ii-b).

  The fact itself has no such restriction (all g0 != 0).
- **Conclusions.** They are exactly what Lemma F_p uses at the crossing: s^ = s^' = 0 and m_v'' = m_v''' = 0.
- **Jets of a solution.** The jets of an analytic solution, once normalised, lie in J_L for every L. The
  normalisation is a translation along l, a rotation about l, B -> alpha B, x -> lambda x with P and l transformed,
  and a constant added to psi. R4 vanishes on these jets because div u = 0 where P(psi) != 0 (M114 NOTES).

## Conventions (statement -> graph)

The source is M35's line system with pressure (M35 `theorem.md` Sec. 0); the engine is `qslib.engines.pcross`.

| Statement | Graph / engine |
|---|---|
| frame: B(0) = e_y, (N2) d_x B_y(0) = 1, (N3) psi(0) = d_x psi(0) = 0 | M35's normalisation at the crossing |
| jets (B, psi, P, l): B and psi of degree <= L-1 with the stated parities; P and l of degree <= L | M35's adapted unknowns: the line coordinates (B_y, B_z, psi and (psi_yy + psi_zz)/4 on the axis; names a_j, s_j, nr_j, ni_j, p_j, l_j). The other coefficients are slaved, uniquely for every p0 and h0 (`lambda_rank.py`) |
| conditions of stage <= L: the coefficients of degree <= L-2 of R1 = F curl B + P(psi) G + l(psi) F B, R2 = div B, R3 = B.grad psi, R4 = G.grad F | pcross's conditions E_n[X^r] with n + r <= L-1. R4 is M35's Qn; it is needed at the top degree for the stage to match the engine's |
| h0 = -d_x B_z(0), g0 = -2 d_z^2 psi(0), s0 = s(0), p0 = P(0), l0 = l(0); hh = h0 + (p0 + l0)/2 | the fact's h0, g0, s0, p0, l0; hh is M47's h^. The fact's notes also use c0 = p0 + l0; the statement does not |
| s(x) = S_u(e_x, B x e_x) on l | s_u = s^ + l(psi_0) a^2/2. It equals M35's s^ to first order, so s0 and s1 agree, which is all that (AX_p) and Lemma F_p use |
| m(x) = c(psi)(u_y + i u_z), with c = exp(int l) | exactly M35's m_v; n_j = nr_j + i ni_j |
| (ii-a): n2 = 0; (ii-b): s1 = 0 and n3 = 0 | (ii-a): nr2 (first target) and ni2 (second target; "chart B" in the fact at stage 10). (ii-b): s1, nr3, ni3 |
| the closing parenthetical: d_x^2 psi(0) = -(g0/2 - 2 hh + 2 s0), d_z^2 psi(0) = -g0/2 | Hess_perp psi = diag(-a_1, -g0/2) with a_1 = g0/2 - 2 h^ + 2 s0 ([4b2a142b]) |

## How it was checked against the code

All checks are exact over Q. The scripts are in `swarm/M114/` and the outputs in `swarm/M114/runs/`; the table of
runs is in `NOTES.md`, "Checks".
- **`cartelim.py L seed [sym|num] [h0,g0,s0,p0,l0]`**, written from the statement.
  - It shares only the line-coordinate parametrisation with the engine (M35 Sec. 0).
  - It solves the other Cartesian coefficients degree by degree. Constant pivots are asserted, the residuals are
    recomputed, and the parity-forbidden coefficients are asserted to vanish.
  - (1) Round trip: the parameters, d_y^2 psi(0) = 0, d_x^2 psi(0), s = s^ + l a^2/2 and m = m_v hold as polynomial
    identities.
  - (2) The ideal of the left-over conditions equals pcross's ideal, tested both ways: by substitution where both are
    triangular, otherwise by the same pivots and the same Q-span, or by Groebner bases in Singular.
- **`lambda_rank.py 7`** (`runs/lambda_rank.txt`): at degrees 0-7 (L <= 9) the pivot block has a non-zero constant
  determinant, independent of p0 and h0. So the slaving holds at every parameter point, not only at the random ones.
- **`statement_check.py jet.json`**: a second reader in sympy, written from the text. It runs on exact jets that
  cartelim exports (`JET=...`) and checks:
  - V_L, the parities, (N1)-(N3) and all the conditions;
  - the parameters, and s1, n2, n3 against the engine's values;
  - three negative controls per jet: changing one coefficient of B_x, psi or P must break a condition.

  Runs: `check_jet_L7_s7.txt`, `check_jet_L8_i.txt` (in the scope of (i)) and `check_jet_L8_killing.txt` (a Killing
  jet with s0 = 0).
- **`estruct.py`**: a helper that searches for pivots in the engine's conditions.
- **Results.** At L = 6, 7 and 8 the round trip passes and the ideals are equal. This holds at random parameters, on
  s0 = 0, on h0 = 0, and inside the scopes of (i) and (ii) (`L6_6`, `L7_7`, `L8_8`, `L8_28`, `L8_41`, `L8_42`,
  `L7_43_sym_...`, `L8_44_sym_...`, `L8_45_sym_...`, `L8_32_i`, `L8_31_iib`).
- **Open:**
  - At L = 9, the first stage with level-8 conditions, the ideals are shown equal only over Q(nr2, ni2, a2, nr3),
    that is, at the generic point of these four unknowns (`L9_s9_gen.txt`, `L9_s19_gen.txt`).
  - The full Groebner comparison in 9 variables mod 65521 did not finish: Singular was killed at 1500 s
    (`L9_s9_mod65521_UNFINISHED.txt`; its inputs are `stuck_L9_*.sing`).
  - Nothing was compared at L >= 10, where the graph's stage-10 and stage-11 evidence lies.
- **M114's open point.** The closing parenthetical of Sec. 5 (the inequalities say that the transverse Hessian of psi
  is definite) states a derived identity. M114 suggested striking it if it counts as a hint. It was kept, and the
  experiment ran with it.

Used by: `~/Code/astra-AXp/`; no review yet.
