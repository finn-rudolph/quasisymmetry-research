# X15: vacuum class (b) on U near the symmetric locus: Lyapunov-Schmidt, linearised modes, local rigidity or a branch

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X15. Your cores
are 0-5 (`swarm/sw run X15 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X15/`, run code only through `swarm/sw run X15`, no git, no installs, no network);
only you sync.

Read first: `swarm/ORCH/vacuum_U_background.md` (the state of the question, written for this lane and three others),
then the sources it names, in particular `swarm/M16/result.md` (calibration at the axisymmetric seed: rank 12-13),
`swarm/M18/theorem.md` (Lemma 2: the symmetric directions are seen only through the strain), `swarm/X12/result.md`
(continuations that ran towards the symmetric locus). Other lanes at the same time: M20 (Claude: intrinsic frame
(F, G, chi), formal integrability), M21 (Claude: identities among the 28 stage-10 conditions), X16 (Codex: solutions
invariant under non-isometric groups). Read their bulletin lines (`swarm/sw read X15`) now and then.

## The question for this lane

Non-symmetric stage-10 jets on U, if they exist, either lie away from the symmetric locus Sym (u Killing) or accumulate
at it. Decide the second alternative exactly: does a branch of non-symmetric solutions leave Sym cap U?

## Task

1. Describe Sym cap U at the jet level: symmetric solutions (u = rotation, screw or translation generator scaled so
   that u.B = 1, chi invariant) with G != 0 and dF ^ dG != 0; their stage-9 jets form a subvariety Sym_9 of Z_9.
   Parametrise it (axisymmetric and helical families) and give its dimension modulo gauge.
2. Linearise. At points s of Sym_9 cap U compute exactly (over Q or Q(parameters), or mod several primes with a
   reconstruction argument) the derivative of the 28 stage-10 conditions [Delta(u.grad F)]_6 on T_s Z_9 modulo
   T_s Sym_9, its rank and kernel, as functions of the symmetric data. Equivalent infinite-order view: linearised
   non-symmetric deformations of an exact symmetric vacuum field separate into Fourier modes e^{i n phi} along the
   Killing angle; for each mode the linearised system is a PDE in two variables (the analogue of P1/M8's hidden
   condition O_2 for MHS). Decide at which order the linearised non-symmetric modes are obstructed, for all n if
   possible.
3. Nonlinear: if the linearisation has a kernel normal to Sym, carry the Lyapunov-Schmidt reduction to the order
   needed (M18 Lemma 2 says the reduction is singular in the strain: blow up in the strain amplitude), and decide
   whether a real branch into U exists.
4. Outcomes, any of which is a result: (a) a LEMMA "there is a neighbourhood of Sym_9 cap U in Z_9 (explicit or
   germ-level) containing no non-symmetric stage-10 jet" (local rigidity near symmetry); (b) a branch: then certify a
   non-symmetric stage-10 jet on U on it (Arb / interval contraction, as X3 / X12 / M18 did) and test stage 11
   ([Delta(u.grad F)]_7 on Z_10); (c) a precise statement of which symmetric data the answer depends on and what
   blocks the rest.
5. Write `swarm/X15/NOTES.md`, `swarm/X15/theorem.md` for proved statements, `swarm/X15/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
