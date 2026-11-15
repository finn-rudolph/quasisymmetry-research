# X27: stellarator-symmetric quasisymmetric fields: the symmetry-line jets (vacuum stage 11, MHS stage 12) and the
# degenerate cases

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X27. Your cores
are 0-5 (`swarm/sw run X27 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X27/`, run code only through `swarm/sw run X27`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X27/` and change
its output path before running it.

## Why

Practically all quasisymmetric designs are stellarator-symmetric: invariant under rotations by pi about lines
perpendicular to the magnetic axis. Each such symmetry line crosses every flux surface. At a point of a symmetry line
the field's jet is invariant (chi odd, u anti-invariant under the rotation by pi about e_x), G = B . grad F vanishes
there (G is odd), so these points lie OUTSIDE U and the rigidity work on U does not reach them; but the invariant jet
problem has about half the unknowns. Counts (vacuum, M18, accepted; `swarm/M18/result.md` Sec. 2-4, `theorem.md`
Prop. 4, `inv_counts.py`, `inv_cont.py`, `trace_inv.py`, `certify_inv10.py`): invariant genuine conditions
0,0,0,0,2,2,6,6,12,12,20 (L = 1..11); invariant stage 10 = 12 conditions on a 13-dim quotient (a one-parameter family,
found and certified at one point: a non-symmetric rank-two stage-10 jet with G = 0); invariant stage 11 = 20 conditions on
a 9-dim quotient. M18's numerics along the family found no stage-11 jet with dF ^ dG != 0 and non-zero strain (the
obstruction falls only towards the rank-one stratum or zero strain). M18's conditional consequence: if no such
invariant stage-11 jet exists, every analytic stellarator-symmetric vacuum class-(b) field has, on each symmetry line,
F constant along the line, or dG = 0 on it, or S_u = 0 on it; these degenerate cases were never analysed. With
pressure (M19, accepted; `swarm/M19/result.md`, `invsolve.py`, `inv12.py`): dim Z_6^inv = 31, dim pi_6(Z_10)^inv = 12,
stage 11 expected dimension +1, stage 12 -10; one homotopy reached stage 10 and stalled at stage 11.

Also read: `swarm/ORCH/vacuum_U_background.md`; the referee notes on M16, M18, M19, X15, X24; X15's tail effect
(non-symmetry only in the top two levels does not count); M21's Lemma A / X24's MHS strain form (the conditions are
linear in the strain). Other lanes running: M20, M21 (Claude, vacuum stage 10 on U), X28 (Codex, near-axis). Read their
bulletin lines (`swarm/sw read X27`) now and then.

## Task

1. Vacuum, exactly: describe the invariant stage-10 variety (all components, not only M18's branch; exact elimination
   on the invariant system, which is far smaller than the general one; F_p at several primes, then Q where feasible),
   and decide invariant stage 11 on it: is there an invariant stage-11 jet with dF ^ dG != 0 and non-zero strain in its
   LOW part? Real points matter: track complex-only solutions separately.
2. If none: prove M18's conditional consequence as a theorem, then analyse the three degenerate cases for a field with
   nested flux tori and |B| varying on them (the symmetry line crosses all surfaces and the magnetic axis): F constant
   along the line; dG = 0 on it; S_u = 0 on it (does zero strain on a line propagate, e.g. by finite type, or force a
   Killing field?). The goal is a theorem of the form "no stellarator-symmetric vacuum quasisymmetric field with nested
   tori and |B| varying on them", or a precise statement of which degenerate case survives. If some exist: certify one
   (Arb / interval contraction) and test stage 12.
3. With pressure: the same at stage 12 on symmetry lines (M19's counts), as far as you get.
4. Write `swarm/X27/NOTES.md`, `swarm/X27/theorem.md` for proved statements, `swarm/X27/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
