# X18: MHS class (b): local rigidity near symmetric equilibria (X15's rank criterion, with pressure)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X18. Your cores
are 6-11 (`swarm/sw run X18 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X18/`, run code only through `swarm/sw run X18`, no git, no installs, no network);
only you sync.

## Why

The search's target is a quasisymmetric MHS equilibrium WITH pressure. For vacuum fields X15 proved (refereed,
`swarm/ORCH/referee_round3.md` section X15; `swarm/X15/theorem.md` Theorem 1): at a symmetric jet s on the rank-two
stratum U where the Jacobian rank equals n_L minus the dimension of the explicit family N_L of jets with symmetric
(L-2)-projection, every nearby stage-L jet has symmetric (L-2)-projection, so every solution germ with L-jet near s is
Euclidean-symmetric. The rank condition holds at generic symmetric seeds (exact over Q). The MHS analogue would say:
quasisymmetric MHS equilibria near (regular) axisymmetric or helically symmetric ones are symmetric, locally, in the
class-(b) setting, an exact local statement of the classical perturbative no-go. Nobody has tried it.

## Read first

`swarm/ORCH/vacuum_U_background.md` (vacuum setting); X15's lane (`result.md`, `theorem.md`, `symmetric_geometry.md`,
`tail_geometry.md`, `certify_ranks.py`); the MHS jet machinery: M19 (`swarm/M19/result.md`, `theorem.md`: Cartesian
one-system with unknowns B, p, C(p), D(p), levels p_k -> k, B_k -> k+1, c_k -> k+1, d_k -> k+2; top symbol kernel L+7;
genuine conditions [Phi]_{L-4}; transfer rank L-1, and L-3 when the base strain S_u(0) = 0), the chart counts (M2, M9,
M15; referee sections), X7 / X10 (rank-one stratum, magnetically symmetric class-(b) germs: B symmetric but u not
Killing, all on dF ^ dG = 0, outside U) and X5 (an exact all-orders class-(b) germ of that kind). Other lanes running:
M20, M21 (Claude, vacuum stage 10 on U, structural), X17 (Codex, vacuum: X15's exceptional symmetric data). Read their
bulletin lines (`swarm/sw read X18`) now and then.

## Task

1. The symmetric MHS locus at the jet level: symmetric class-(b) equilibria (u Killing: rotation, translation, screw;
   Grad-Shafranov-type reductions with their free profiles) on the rank-two stratum U = {G != 0, dF ^ dG != 0}
   (F = |B|^2, G = B . grad F), with C != 0 or grad p != 0 as M19's class (b) requires. Parametrise Sym_L and its
   dimension (with proof).
2. Construct the MHS analogue of X15's family N_L (jets whose (L-2)-projection is symmetric) and its dimension. M19's
   transfer has rank L-3 at zero strain, but M19 also found 7 extra directions absorbed by older fibre directions:
   work out exactly what the family is (a proof, as in X15's `symmetric_geometry.md`), so that the inequality
   rank J_L(s) <= n_L - dim N_L and the implicit-function step go through.
3. Certify the rank criterion exactly (nonzero modular minors over Q-reductions, as `swarm/X15/certify_ranks.py`) at
   several rational symmetric MHS seeds on U (axisymmetric with pressure and non-zero C; helical), at the first stage L
   where it can hold and one or two beyond. Beware: the magnetically symmetric germs of X5/X7 lie at dF ^ dG = 0; the
   criterion must use the rank-two condition.
4. Outcomes: (a) a LEMMA "local rigidity near regular symmetric MHS points of U" with its exceptional set described as
   precisely as possible; or (b) the criterion fails at all seeds: then find out why (extra linearised non-symmetric
   jets at symmetric MHS backgrounds: what are they, do they persist to all orders, is there a nonlinear branch?) —
   a genuine branch of non-symmetric MHS jets with non-symmetric LOW part leaving the symmetric locus on U would be a
   major result (certify a point, as X3 / X12 / M18 did). Mind X15's tail effect: non-symmetry only in the top two
   levels does not count.
5. Write `swarm/X18/NOTES.md`, `swarm/X18/theorem.md` for proved statements, `swarm/X18/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
