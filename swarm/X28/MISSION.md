# X28: the near-axis expansion, structurally: M10's fourth-order obstruction in closed form, and the third-order
# (Garren-Boozer) solvability conditions about a genuinely 3D axis

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X28. Your cores
are 6-11 (`swarm/sw run X28 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X28/`, run code only through `swarm/sw run X28`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X28/` and change
its output path before running it.

## Why

The near-axis expansion (Boozer coordinates, expansion in the distance from a closed magnetic axis; coefficients are
periodic functions of the toroidal angle) turns quasisymmetry with a regular magnetic axis into a hierarchy of ODE
problems on a circle. An order at which the hierarchy is inconsistent for EVERY admissible axis would be a nonexistence
theorem for quasisymmetric equilibria with a regular magnetic axis (smooth solutions have formal near-axis expansions).
The swarm has only numerical evidence so far. Read: P2 (`swarm/P2/`, `nae.py`: the tower P_N), M3 (`swarm/M3/`,
`quadratic_form.md`), M10 (`swarm/M10/result.md`, `m10tools.py`, `odep.py`, the pickles), X8 (`swarm/X8/result.md`,
`terminal_reduction.md`, `function_count.md`, `method.md`), M13 (`swarm/M13/`), the referee notes on M3, M10, X8, M13,
and `refs/near_axis_quasisymmetry.tex` (the reference paper's near-axis section).

- Nearly circular axes (M10, accepted as a count): at fourth order (P_5, mode n = 2, stellarator-symmetric bases) the
  Lyapunov-Schmidt obstruction o depends only on (etabar, iota0, p'(0)): o = Phi(etabar, iota0, p'(0)) has 4
  components, so zeros are not expected; numerically |Phi| -> 0 only as iota0, p'(0) -> 0. The factorisation was checked
  at three points only.
- Genuinely 3D axis, vacuum (X8, accepted): exact terminal compatibility C_N with an explicit formula
  (N C_N = sum_{a+b=N} [a D_a . x_{b,theta} - b D_{a,theta} . x_b], highest harmonics cancel, N-1 functions of phi);
  nominal cumulative balance +1, -1, -4 at physical orders 2, 3, 4 (third order overdetermined by one function of phi);
  a resolved positive stationary residual at third order in one QA basin; fourth order unresolved.

## Task

1. (Quick, nearly circular axes.) Compute M10's fourth-order obstruction Phi(etabar, iota0, p'(0)) in closed form
   (exact symbolic or exact rational interpolation along the stellarator-symmetric bifurcation locus), prove the
   factorisation through these three numbers, and decide its zeros: none with iota0 != 0 (a theorem: an O(eps)
   non-circular deformation of an axisymmetric near-axis base cannot be quasisymmetric through fourth order), or the
   explicit zero set. Other modes n and asymmetric bases if time allows.
2. (Main target, genuinely 3D axis.) Write the third-order solvability conditions as explicit ODE / integral conditions
   on the axis (curvature, torsion, their derivatives) and the constants, vacuum first (X8's setting), then with
   pressure. Eliminate the lower-order unknowns (the first- and second-order equations are solvable: Riccati-type sigma
   equation, etc.). Look for a structural reason for inconsistency: a Fredholm-alternative integral over the period that
   is sign-definite, a conserved quantity, or an exact identity forcing the axis to be planar / circular (symmetric).
   Or find axes that satisfy them (then go to fourth order, where X8's count is -4).
3. State precisely what is proved (with hypotheses: regular axis, non-vanishing curvature or not, stellarator symmetry
   or not, vacuum or pressure) and what remains. Write `swarm/X28/NOTES.md`, `swarm/X28/theorem.md`, and
   `swarm/X28/result.md` with each claim's evidence level. Formal expansions are not fields: say so.
