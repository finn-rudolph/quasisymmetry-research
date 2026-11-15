# X16: vacuum class (b): solutions invariant under non-isometric groups (exact non-symmetric germs on U, or obstructions)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X16. Your cores
are 6-11 (`swarm/sw run X16 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X16/`, run code only through `swarm/sw run X16`, no git, no installs, no network);
only you sync.

Read first: `swarm/ORCH/vacuum_U_background.md` (the state of the question, written for this lane and three others),
then the sources it names. Also `swarm/X4/result.md` (an explicit translation-invariant class-(b) MHS family found by an
ansatz) and `swarm/X7/result.md` (vacuum fields with B symmetric and u not Killing: all rank one, outside U). Other
lanes at the same time: M20 (Claude: intrinsic frame (F, G, chi)), M21 (Claude: identities among the 28 stage-10
conditions), X15 (Codex: Lyapunov-Schmidt at the symmetric locus). Read their bulletin lines (`swarm/sw read X16`) now
and then.

## Idea (orchestrator's, check it)

The system E (Delta chi = 0, div u = 0, [u, grad chi] = 0, u . grad chi = 1) is invariant under isometries, under
chi -> chi + c, and under the scalings chi -> mu chi, u -> u/mu and x -> lam x, chi -> lam^m chi, u -> lam^(1-m) u.
Solutions invariant under a one-parameter group that combines an isometry with a chi-scaling are NOT Euclidean-
symmetric (B is rescaled, not preserved), and u need not be Killing. Examples:
- translation + chi-scaling: chi = e^{a z} f(x, y), u = e^{-a z} v(x, y)   (Helmholtz f_xx + f_yy + a^2 f = 0);
- rotation + chi-scaling: chi = e^{k phi} f(r, z), u = e^{-k phi} v(r, z) (frame components);
- screw motion + chi-scaling; homothety: chi homogeneous of degree m, u of degree 1 - m; spiral similarity
  (homothety + rotation) with chi-scaling; and the two-parameter abelian group {rotation about an axis, homothety}
  with independent chi-scalings, which reduces to ODEs in the polar angle.
(Invariance under an isometry combined with chi -> chi + c gives a symmetric B and is excluded; any two-parameter
group containing an isometry with trivial chi-scaling is excluded.) Each such ansatz reduces E to a system in two
variables (or ODEs), whose jets at a point are far smaller than the 3D jets that defeated X13's elimination.

## Task

1. Determine the Lie point symmetries of E (at least confirm the list above, and look for more, e.g. in the chi-only
   form of the background file). List the one- and two-parameter subgroups whose invariant solutions would be
   non-symmetric (B with no continuous Euclidean symmetry and u not Killing).
2. For each reduction: derive the reduced system exactly, compute its formal (Taylor) solution structure at a point
   in exact arithmetic (dimensions per order, first obstruction), and decide whether non-symmetric solutions with
   G != 0, dF ^ dG != 0 exist: formally to all orders (with a proof, e.g. the reduced system is involutive /
   Cauchy-Kovalevskaya after prolongation), as an explicit closed-form solution, or not at all (an exact obstruction
   at a stated order).
3. If you find a solution: verify that it solves E exactly (symbolic), that it lies in U at some point, that u is not
   Killing and B has no continuous Euclidean symmetry (X7's Killing test), and that its 3D jets satisfy M18's stage-10
   and stage-11 conditions [Delta(u.grad F)]_6, _7. That decides stage 10 on U (positively) and is a major result:
   post it as FOUND only after these checks, with the formula. Then examine its global behaviour: flux surfaces
   (level sets of the flux function psi with B x u = grad psi), whether any are tori, what |B| does on them.
4. If every reduction is obstructed, report the exact orders and the obstructions; these are also results (they rule
   out a natural class of candidates).
5. Write `swarm/X16/NOTES.md`, `swarm/X16/theorem.md` for proved statements, `swarm/X16/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical).
