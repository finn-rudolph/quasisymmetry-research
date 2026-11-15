# X23: classify the exceptional symmetric data (axisymmetric first), vacuum and with pressure

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X23. Your cores
are 0-5 (`swarm/sw run X23 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X23/`, run code only through `swarm/sw run X23`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X23/` and change
its output path before running it.

## Why

Near symmetric solutions the picture is now: rigidity at regular symmetric points (X15 vacuum, X18 with pressure; both
independently audited by X21), and a set of EXCEPTIONAL symmetric solutions where the linearisation has non-symmetric
modes to all orders. Known exceptions: X17's translation family (Gaussian) and axisymmetric chi = phi + arsinh(z/R)
(k^2 = 1); X19's chi = C(phi + k arsinh(z/R)), k^2 = 1/11; X20's pressure exceptions (an axisymmetric equilibrium with
hyperboloidal pressure surfaces and the Gaussian translation family with pressure). Nobody knows how large the
exceptional set is. If it can be described completely, "no non-symmetric quasisymmetric germ near any symmetric one
except near this explicit list" becomes a statement, and the remaining nonlinear work (X22, running) has a finite
target. Axisymmetric data matter most: they are the symmetric fields that carry flux tori.

Read: `swarm/ORCH/referee_round3.md` sections X15-X21; X17 (`theorem.md`, `translation.md`, `rotation_invariant.md`,
`rotation_spectrum.md`, `spectral_limits.md`: V(B) is of finite type, order 9, dim <= 36, when W != 0 and the
tracefree transverse Hessian is non-zero); X19 (`axis_profiles.md`, `axis_profiles_audit.md`, `profiles_resonance.py`);
X20 (`strain_reduction.md`: at symmetric equilibria the linearisation modulo symmetric directions is
V(B)/Killing, V(B) = {v : div v = 0, (sym grad v) B = 0}; `pressure_exception.md`, `full_spectrum.md`); X15
`linear_modes.md`. Another lane, X22, works on the nonlinear question at the known exceptions; read its bulletin lines
(`swarm/sw read X23`) and do not duplicate it.

## Task

1. Exceptional = V(B) contains a non-Killing field (with B on U). Using finite type, turn this into a finite
   differential-algebraic condition on the symmetric data. Axisymmetric vacuum: chi = C phi + f(R, z), f axisymmetric
   harmonic (Lie_K decomposition of V(B) into angular modes e^{i n phi}, including generalised modes; X17's spectral
   theorem). Axisymmetric with pressure: X18's generalised Grad-Shafranov data (psi, P, I).
2. Classify as far as you can: e.g. all exceptional f in a natural finite-parameter class first (separable / spheroidal
   / homogeneous profiles, low-degree harmonic polynomials plus C phi), then in general (the exceptional locus as the
   zero set of explicit invariants; its codimension in the space of axisymmetric germs; whether it is a finite union
   of explicit families like X17's and X19's). Then helical and translation data if time allows.
3. Report each exceptional family exactly (formulas, mode, U guards, checked symbolically) and each excluded class
   with a proof. State precisely what remains unclassified.
4. Write `swarm/X23/NOTES.md`, `swarm/X23/theorem.md` for proved statements, `swarm/X23/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
