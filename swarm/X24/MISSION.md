# X24: MHS class (b) on U far from symmetry: the strain form of the genuine conditions, finite type, the nonlinear core

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X24. Your cores
are 6-11 (`swarm/sw run X24 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X24/`, run code only through `swarm/sw run X24`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X24/` and change
its output path before running it.

## Why

The search's target has pressure. Near symmetry it is now settled locally (X18: rigidity near regular symmetric
equilibria; X20 / X22: the exceptions). Far from symmetry the MHS question is "stage 11 on U": M19 (refereed) wrote the
genuine level-L conditions as the Taylor coefficients [Phi]_{L-4} of one scalar, and X11's numerical searches stalled.

For the VACUUM case, M21 (a Claude lane, paused, NOT yet refereed) found structure that may carry over:
- Lemma A: for harmonic chi and any u, exactly
  Delta(u.grad F) = 2 div(S grad F) + 4 Hess(chi) : (B.grad) S + 4 Hess(chi) : grad(e_br) - grad F . grad(e_div),
  S = sym grad u, e_br = [u, B], e_div = div u; so on solutions of the lower stages the genuine conditions are the
  Taylor coefficients of a FIRST-ORDER LINEAR operator in the strain S with coefficients depending on chi only.
- Prop. C2 / Cor. D, E: the junk directions are absorbed two levels up iff an explicit factor a Q kappa W0 != 0
  (Q the Hopf differential of the level surface), so the system is of FINITE TYPE: level n >= 6 is determined at
  stage n+2, and stage 10 = an explicit 14-dim absorbed space + 14 genuine conditions on the 3-jet. What is left is a
  finite-dimensional nonlinear core (levels 3-5; 12 unknowns, 24 equations per 2-jet).
Read `swarm/M21/theorem.md`, `swarm/M21/NOTES.md` (its RESUME HERE section lists what is proved and what is only mod p),
and M20's `NOTES.md` (intrinsic frame, the first hidden condition in closed form). Do not edit their directories.

## Task

1. Verify M21's Lemma A independently (exact symbolic identity) before you use it. Then find the MHS analogue: write
   M19's Phi (`swarm/M19/theorem.md` Lemma 1) as a linear operator in the strain of the pressure witness u (or of
   u/a(p), see X18) plus terms vanishing on the lower stages, with pressure and current-profile corrections. Prove it
   and check it exactly (as M19 checked Lemma 1).
2. Transfer and finite type for MHS: compute the first- and second-generation transfer on U in closed form (M19 Lemma
   2 has the pressure-stream part; M18 Lemma 2 and M21 C2 are the vacuum models), find the degeneracy factors, and
   decide whether MHS class (b) on U is of finite type (some level determined two levels up). If it is, reduce stage
   11 (and every later stage) to an explicit finite-dimensional nonlinear core on the low jet, as M21's Cor. E does
   for vacuum, with its size.
3. If the core is small enough, decide it for fixed rational 2-jets exactly (msolve / Singular over F_p at several
   primes; saturate by the U guards and the strain), and say what that covers. Otherwise give the core explicitly
   (equations saved, sizes, degrees) so that a big-memory run can take it (`swarm/K1/MISSION.md` is the model brief).
4. Write `swarm/X24/NOTES.md`, `swarm/X24/theorem.md` for proved statements, `swarm/X24/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
