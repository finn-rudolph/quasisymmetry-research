# M23: quasisymmetry about a genuinely 3D magnetic axis: a global (Fredholm / sign) argument for X28's axis conditions

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M23. Your cores are 16-19
(`swarm/sw run M23 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 16-19` and a `timeout`).
Memory: SW_MEM_GB at most 2 and no heavy elimination runs of your own: two Codex lanes (X29, X30) run exact algebra
alongside you and the machine has about 8 GB free. If you need a large exact computation, write the model to a file in
`swarm/M23/runs/`, describe it in NOTES.md and post an ASK line on the bulletin; the orchestrator will run it.

## Why

The near-axis expansion turns quasisymmetry with a regular magnetic axis into a hierarchy of ODE problems on the axis.
If the hierarchy is inconsistent at some order for every closed non-planar axis, no quasisymmetric equilibrium with a
regular magnetic axis exists (smooth fields have formal near-axis expansions; formal expansions are not fields, but
an obstruction to the formal expansion is an obstruction to the field). This is the Garren-Boozer question. The swarm
has it for nearly circular axes only (X30, running alongside you: eta = +-1, stellarator-symmetric, mode-2 first
variations, exact over Q; general eta in progress). This lane goes after a general closed axis.

## Where things stand (read these)

- X28 (`swarm/X28/theorem.md` first, then `vacuum_reduction.md`, `higher_order_reduction.md`, `pressure_terminal.md`,
  `audit_reduction.md`, `result.md`, `NOTES.md`; referee notes `swarm/ORCH/referee_round3.md` sections M3, M10, X8,
  X28, X30):
  - Theorem A: for a smooth regular closed axis with non-vanishing curvature, eta nu != 0, after the periodic Riccati
    equation sigma' + nu(1 + sigma^2 + (eta/kappa)^4) + 2 g tau (eta/kappa)^2 = 0, compatibility at level n is
    exactly f_n = (n+1) c1 / [n(n-1) nu d], c2 = ... = c_{n-1} = 0, (n-1) nu c0 + c1' + 2(a'/a + nu sigma) c1 = 0
    (a = eta/kappa, d = 1/a). Second order leaves one scalar ODE condition on the axis, third order adds two, fourth
    adds three. No unknown shape functions remain.
  - Theorem B: the pressure version (beta eliminated on the phi-independent branch; resonances excluded).
  - Theorem C: nu * integral(1 + sigma^2 + eta^4/kappa^4) dphi = -2 eta^2 * integral tau/kappa^2 ds; planar axes
    force nu = 0.
  - X28's own limits: "the positive Fredholm weight does not give a sign for its forcing"; a non-closed helical
    control satisfies the local third-order equations exactly, so closure of the axis (or another global property)
    must enter any exclusion.
- X8 (`swarm/X8/result.md`, `terminal_reduction.md`, `function_count.md`): nominal balance +1, -1, -4 at orders 2, 3, 4;
  a resolved positive third-order residual minimum in one stellarator-symmetric QA basin (numerical).
- M10 (`swarm/M10/result.md`), M3 (`swarm/M3/quadratic_form.md`), P2 (`swarm/P2/nae.py`), M13, and
  `refs/near_axis_quasisymmetry.tex` (the reference paper's near-axis section).

## Task

1. Make the first overdetermined order explicit as a statement about closed curves: write the conditions of Theorem A
   (vacuum first) as equations in kappa, tau, sigma and the constants, eliminate what can be eliminated, and find out
   what the conditions say about the axis geometry (an ODE system for (kappa, tau), first integrals, a phase-plane
   picture). The helical control shows the local equations have solutions; the question is whether any solution is a
   closed non-planar curve (the Frenet frame must close up, including the rotation of the frame after one period).
2. Look for a global identity: a combination of the conditions with a periodic weight (from the adjoint of the
   linearised Riccati operator, the weight in Theorem C, or the closure conditions) whose period integral has a sign
   unless the axis is planar or a circle; or a conserved quantity of the axis ODE incompatible with closure. A theorem
   "no closed non-planar axis passes order k" under stated hypotheses (vacuum; stellarator symmetry or not; resonances
   excluded) is the goal. If instead closed axes pass third order, describe the family exactly and go to fourth order.
3. With pressure (Theorem B), as far as the vacuum argument carries over.
4. Secondary, cheap, stop if nothing comes within a few hours: a global integral identity on a flux torus from M21's
   strain form of the conditions (`swarm/M21/result.md`, Lemma A: Delta(u . grad F) = 2 div(S grad F) +
   4 Hess(chi) : grad_B S + ...) and, in vacuum, the subharmonicity of |B|^2 (Rellich / Pohozaev type). M4 tried an
   integral identity before the strain form existed and found it fails at linear level (referee notes, section M4):
   read why first.

Coordinate with X30 through the bulletin (`swarm/sw read M23`); do not redo its nearly-circular computations, but use
them as a test: any general identity must reproduce X30's eta = +-1 obstruction in the nearly circular limit. Write
`swarm/M23/NOTES.md` (status line at top), `swarm/M23/theorem.md` for proved statements, `swarm/M23/result.md` with
each claim's evidence level (exact over Q / exact mod p at several primes / numerical). Formal expansions are not
fields: say so.
