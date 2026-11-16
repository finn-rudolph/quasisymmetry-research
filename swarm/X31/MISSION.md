# X31: near-axis about genuinely 3D closed axes after M23: independent cross-check, then the third-order solution sets

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X31. Your cores
are 6-11 (`swarm/sw run X31 ...` pins them; msolve / Singular / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X31/`, run code only through `swarm/sw run X31`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X31/` and change
its output path before running it. msolve: expand all polynomials (no parentheses) and reduce every coefficient mod p
before writing a modular input (the reader misparses coefficients >= 2^63; `swarm/ORCH/referee_round3.md`, tool caveat).

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X8, X28, X30 and M23, then M23 completely (`result.md`, `theorem.md`,
`NOTES.md`), X28's `theorem.md`, `vacuum_reduction.md`, `higher_order_reduction.md`, `pressure_terminal.md`, and the
near-axis codes of P2 (`swarm/P2/nae.py`) and X8 (`swarm/X8/`).

M23 (Claude, ended) worked in X28's formal near-axis setting (regular closed axis, kappa > 0, eta nu != 0, prescribed
quasisymmetric B_n; with pressure on X28's particular beta branch):
- Vacuum third order <=> the 7 numbers (kappa, kappa', P, P', P'', T, T') (P = kappa'/kappa - nu sigma,
  T = tau + nu/kappa^2) follow an explicit rational vector field inside one polynomial hypersurface (1698 terms,
  `swarm/M23/runs/xi_polys.txt`). Helices are isolated solutions. Whether any closed non-planar axis passes vacuum third
  order is OPEN (a float64 search was inconclusive by construction; M23 estimates exact Taylor order 15-20 is needed).
- Zero-quadrupole class P = T = 0 (kappa^2 = A + B cos 2 nu s, tau = I2 - nu/kappa^2): vacuum fails third order; with
  pressure and current it passes third order identically (explicit constants), fourth order iff F4 = D4 = 0, and fifth
  order fails at all sampled points of that locus (numerical). Closed non-planar members exist numerically (closure
  1e-13): explicit closed axes pass third order with pressure. The class is isolated among third-order MHS solutions.
- M23's request: cross-check its closed examples (`swarm/M23/runs/closed_examples.json`, conventions in the file's
  note) with P2's / X8's independent near-axis code: the P4 residual should vanish to truncation error, P5 should not.

## Task

1. Independent cross-check of M23's closed examples with P2 / X8 code (or X28's exact engine): build each axis from its
   Bishop-frame data, verify closure to high precision (and, if feasible, an interval / Arb enclosure of the closing
   parameters), and verify that the near-axis hierarchy is solvable through third order with the given constants and
   not at fifth order (fourth order: report what you find). Any disagreement with M23 is important: post it at once.
2. The vacuum third-order solution set on closed axes: decide whether a closed non-planar axis passes vacuum third order.
   Use M23's flow + hypersurface reduction: exact Taylor/jet elimination at rational base points, the dimension of the
   local solution manifold, then closure (periodicity of curvature/torsion and closing of the Frenet frame). A proof of
   "only helices / circles locally" plus a closure argument, or an explicit closed axis (certified), are both results.
3. With pressure: are there third-order MHS solutions outside M23's zero-quadrupole class (M23's Lemma 9 shows the class
   is isolated, not that it is the only component)? If other families exist, test them at fourth and fifth order and
   for closed members.
4. As time allows: an exact decision of fifth order on the class (M23's `g0_level5.py` builds the models).
5. Write `swarm/X31/NOTES.md`, `swarm/X31/theorem.md` for proved statements, `swarm/X31/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / certified numerics / numerical). Formal expansions
   are not fields: say so.
