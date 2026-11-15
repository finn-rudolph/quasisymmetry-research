# X17: vacuum class (b): rigidity near EVERY symmetric point of U (the exceptional symmetric data left by X15)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X17. Your cores
are 0-5 (`swarm/sw run X17 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X17/`, run code only through `swarm/sw run X17`, no git, no installs, no network);
only you sync.

Read first: `swarm/ORCH/vacuum_U_background.md`, then X15's whole lane (`swarm/X15/result.md`, `theorem.md`,
`symmetric_geometry.md`, `tail_geometry.md`, `linear_modes.md`, `NOTES.md`) and the referee note on it
(`swarm/ORCH/referee_round3.md`, section X15). Other lanes running: M20 (Claude: intrinsic frame (F, G, chi)), M21
(Claude: identities among the 28 stage-10 conditions), X16 (Codex: solutions invariant under non-isometric groups).
Read their bulletin lines (`swarm/sw read X17`) now and then.

## Where X15 left it

X15 Theorem 1 (accepted): for L >= 6 and a symmetric jet s in Sym_L cap U, rank J_L(s) <= n_L - (3L+14), and if
equality (R_L) holds then near s every stage-L jet has symmetric (L-2)-projection; so every vacuum class-(b) germ
with L-jet near s is Euclidean-symmetric. (R_9), (R_10), (R_11) are certified exactly at three rational seeds, so
rigidity holds near an open dense part of the symmetric locus. Not covered: the exceptional symmetric data, where
(R_L) fails. Rigidity near s needs (R_L) for SOME L >= 6, so the real exceptional set is

    Exc = {s in Sym cap U : (R_L) fails for every L >= 6}.

## Task

1. Understand rank loss at symmetric data. ker J_L(s) / T N_L consists of linearised stage-L jets whose
   (L-2)-projection is not infinitesimally symmetric. Relate them to X15's linearisation (Delta f = 0, div v = 0,
   S_v B = 0, K f = -B.v; the reduction to V(B) = {div v = 0, S_v B = 0}), and find the conditions on the symmetric
   data (Killing generator: rotation, translation, screw with pitch h; the 2D harmonic profile; the base point) under
   which (R_L) fails. Use exact computation on parametrised symmetric families (rational parameters, symbolic in a
   few parameters, or mod p with interpolation) to locate Exc_L for L = 9..12 and see whether it shrinks with L.
2. Decide: (a) Exc cap U is empty: a proof, e.g. a structural argument that a linearised non-symmetric jet surviving
   to all L would give a non-Killing formal solution of V(B) of a kind that is impossible on U, combined with a
   finite-determinacy bound; then rigidity holds near every symmetric point of U (state it as a theorem). Or
   (b) Exc cap U is non-empty: describe it exactly, and do the nonlinear analysis there (Lyapunov-Schmidt in the
   extra kernel, blown up in the strain as M18 Lemma 2 suggests): either rigidity still holds (higher-order terms),
   or a genuine branch of non-symmetric jets with non-symmetric LOW part leaves the symmetric locus: then certify a
   point of it on U (Arb / interval contraction) and test the next stage with M18's [Delta(u.grad F)]_{L-4}.
   Mind X15's tail effect: non-symmetry only in the top two levels does not count.
3. Write `swarm/X17/NOTES.md`, `swarm/X17/theorem.md` for proved statements, `swarm/X17/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
