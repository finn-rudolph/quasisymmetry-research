# X26: every tokamak-like equilibrium, not just Solov'ev: genericity of regular points and the exceptional conditions

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X26. Your cores
are 0-5 (`swarm/sw run X26 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X26/`, run code only through `swarm/sw run X26`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X26/` and change
its output path before running it.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X18, X20-X25, then X25 completely (`result.md`, `theorem.md`,
`global_corollary.md`, `solovev_theorem.md`, `solovev_modes.md`, `toroidal_analysis.md`, `pressure_modes.md`,
`solovev_certificate.py`), X18 (`theorem.md`, `symmetric_geometry.md`, `certify_ranks.py`) and X23's propagation lemma.
Other lane running: X24 (MHS far from symmetry); read its bulletin lines (`swarm/sw read X26`).

- X18 + X25 global corollary (accepted): if an analytic axisymmetric equilibrium B0 (class (b): dp != 0, C != 0; on U:
  G != 0, dF ^ dG != 0) satisfies X18's rank criterion (R_L) at ONE point p, then every analytic quasisymmetric
  equilibrium whose L-jet at p is close enough to B0's, and which has a compact regular pressure surface, is
  axisymmetric. X25 verified (R_9) exactly for the Solov'ev equilibrium psi = (R^2-1)^2 + 2R^2z^2 at (1, 1/2), and
  proved global-mode rigidity for all Solov'ev c > 0.
- So for a general tokamak-like equilibrium (elliptic circular magnetic axis, compact nested tori, analytic P(psi),
  I(psi)) the question is whether it has at least one regular point. The exceptional set Exc_9 is a proper analytic
  subset of the symmetric jets (X18, X21: the symmetric jet manifold is connected and (R_9) holds somewhere), so
  "generic equilibria have regular points" is expected; nobody has proved it for a precise class, or found what the
  exceptional-everywhere equilibria are.

## Task

1. Make the genericity precise and prove it: in a natural space of tokamak-like equilibria (e.g. analytic Grad-Shafranov
   solutions near an elliptic magnetic axis, parametrised by near-axis data and the profile coefficients of P and I;
   or the Cauchy data of X18's symmetric parametrisation), show that the equilibria having NO regular point (in the
   region where the class-(b) and U hypotheses hold) form a set of infinite codimension, or at least a proper analytic
   subset, and give the explicit first conditions. A natural route: the near-axis expansion of the stage-9 Jacobian
   minor along points approaching the axis (the axis itself is excluded: dp = 0 there), whose leading coefficients are
   polynomials in the axis / profile data.
2. Identify the exceptional-everywhere equilibria (if any) explicitly and decide whether they can have nested compact
   tori and the regularity hypotheses. X20's hyperboloidal exception has non-compact surfaces; X25's Solov'ev family is
   regular. If exceptional tokamak-like equilibria exist, they are the only places near axisymmetry where an exact
   quasisymmetric torus could hide: describe them exactly.
3. State the resulting theorem cleanly ("for every axisymmetric equilibrium in class ... outside the explicit set ...,
   no analytic quasisymmetric equilibrium with a compact regular pressure surface lies in a jet neighbourhood of it,
   except axisymmetric ones") with every hypothesis, and check it on two or three further explicit equilibria
   (e.g. other Solov'ev-type polynomial solutions with I non-constant, or a Herrnegger-Maschke type solution) with exact
   rank certificates.
4. Write `swarm/X26/NOTES.md`, `swarm/X26/theorem.md` for proved statements, `swarm/X26/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
