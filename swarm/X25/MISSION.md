# X25: exceptional AXISYMMETRIC equilibria with nested flux tori: do they exist? (and the global rigidity corollary)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X25. Your cores
are 0-5 (`swarm/sw run X25 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X25/`, run code only through `swarm/sw run X25`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X25/` and change
its output path before running it.

## Why this is the near-symmetry question that matters for tori

A bounded solid torus in R^3 admits only rotations as continuous Euclidean symmetries, and axisymmetric VACUUM fields
carry no nested flux tori. So the symmetric equilibria next to which a toroidal quasisymmetric equilibrium could hide
are axisymmetric equilibria with pressure / current (tokamak-like: p = P(psi), B = (e_phi x grad psi + I(psi) e_phi)/R,
Grad-Shafranov). Round 4 proved (refereed and independently audited, `swarm/ORCH/referee_round3.md` sections X18,
X20-X23): near a REGULAR symmetric equilibrium on U (rank criterion (R_L) of X18), every quasisymmetric germ is
symmetric; the criterion fails exactly where the linearisation has extra modes, i.e. where
V(B) = {v : div v = 0, (sym grad v) B = 0} contains a non-Killing field (X20 Theorem 1); one regular centre propagates
to the whole germ (X23's spatial propagation lemma). Known exceptional axisymmetric equilibria (X20, X23): only the
hyperboloidal family t = sqrt(4(z-z0)^2 - 2R^2), whose pressure surfaces are non-compact.

Read: X18, X20, X22, X23 completely (`result.md`, `theorem.md` and the files they cite; in X23 especially
`pressure_classification.md`, `finite_criterion.md`, the propagation lemma), X17's `spectral_limits.md` (finite type
in vacuum), and the referee notes. Other lane running: X24 (MHS far from symmetry); read its bulletin lines
(`swarm/sw read X25`).

## Task

1. The global corollary, stated and proved carefully (hypotheses: analyticity, class (b) with dp != 0 and C != 0,
   a point of U, the sense of "close"): if an axisymmetric equilibrium B0 is regular at one point p of U (X18's
   criterion), then every analytic quasisymmetric equilibrium whose L-jet at p is close enough to that of B0 is
   axisymmetric on its whole (connected) domain. Then: B0 is exceptional at EVERY point iff V(B0) contains a
   non-Killing field on an open set (via X23's propagation lemma). So the toroidal near-symmetry question is exactly:
   do axisymmetric equilibria with nested toroidal flux surfaces (and the regularity hypotheses on some open set)
   with a non-Killing element of V(B) exist?
2. Attack that question. Use the Lie_K decomposition of V(B) into angular modes e^{i n phi} (on a solid torus modes
   must be single-valued: integer n; X19's angular-averaging argument uses this), the finite-type / connection
   structure (vacuum: X17, X23; establish what holds with pressure: X23 says no general pressure finite-type theorem
   exists yet), and the Grad-Shafranov data (psi, P, I). Targets, any of which is a result: (a) a proof that no
   axisymmetric equilibrium with a closed poloidal flux surface (a nested torus) on which the hypotheses hold has a
   non-Killing V(B) element (then: near every such tokamak-like equilibrium, analytic QS equilibria are axisymmetric);
   (b) the precise conditions (an explicit ODE/PDE on (psi, P, I)) under which it has one, and explicit examples if
   they exist, with or without compact surfaces; (c) the classes you can decide (e.g. Solov'ev equilibria, linear
   P and I^2, near-axis expansions about a circular magnetic axis) and what remains.
3. Write `swarm/X25/NOTES.md`, `swarm/X25/theorem.md` for proved statements, `swarm/X25/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
