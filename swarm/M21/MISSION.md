# M21: vacuum stage 10 on U: an identity among the 28 conditions

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md` (all sections), ID M21, cores 12-15
(`swarm/sw run M21 ...`; Singular / msolve / julia from the shell with `taskset -c 12-15` and a `timeout`).

Read first: `swarm/ORCH/vacuum_U_background.md` (the state of the question, written for this lane and three others),
then the sources it names, in particular `swarm/M18/theorem.md`, `swarm/M18/result.md` (Sec. 5, suggested next
steps), `swarm/X12/result.md` and `swarm/X13/result.md`. Three other lanes work on the same question from other sides at
the same time: M20 (Claude: the intrinsic frame (F, G, chi), flat metrics, formal integrability), X15 (Codex:
Lyapunov-Schmidt analysis at the symmetric locus), X16 (Codex: solutions invariant under non-isometric groups). Read
their bulletin lines (`swarm/sw read M21`) now and then; use their results, do not duplicate them.

## Why this has a chance

The previous structural successes in this search (M11's identity for Theorem B, X2's Lemma D3, M18's Lemma 1) came
from finding the right identity, not from bigger computations. Stage 10 is now 28 explicit cubic conditions
[Delta(u.grad F)]_6 = 0 on the stage-9 set Z_9 (33-dim, 23 after gauge), overdetermined by 5 by count, with the only
known zeros explained by a continuous symmetry (u Killing) or by a discrete one at G = 0 (M18 Proposition 4). A proof
that they force symmetry on U must use G != 0 and, by M18 Lemma 2, will likely use the strain S_u and a real (not
complex) argument. Brute-force elimination failed (X13: msolve crash on a 17-variable model with a FIXED 2-jet).

## Task

1. Find structure in the 28 conditions on Z_9 cap U. Possible routes (yours to choose or replace):
   - M18's suggestion: the second-generation transfer (how the 5 junk directions of level L-2 enter the level-L
     conditions) in closed form, as Lemma 2 did for the first generation; does it have a real degeneracy locus on U?
   - Rewrite Phi = Delta(u . grad F) using u(g(B,B)) = (L_u g)(B,B) + 2 g([u,B],B) and the witness equations, so that
     the stage-10 conditions read as conditions on the strain S_u and its derivatives along the jet (a Killing-type
     prolongation: S_u = 0 propagates?). Find the combination of the 28 that is "pure strain" at leading order.
   - Representation theory: decompose the 28 = P_6 under the stabiliser of (B0, u0) / weights after M18's normal form
     and see which components can be reached by the free stage-9 directions and which are forced.
   - Real positivity: a sum-of-squares identity of the form sum c_i Phi_i = |S_u-type quantity|^2 * (G-type factor) +
     (terms vanishing on Z_9), which would force the strain to vanish.
2. Decide stage 10 on U if you can: a proof that Z_10 cap U is contained in the symmetric locus (LEMMA with written
   proof; computer-checked identities are acceptable parts if exact), or an explicit non-symmetric stage-10 jet on U
   (certify it with an Arb / interval contraction as X3, X12, M18 did; then evaluate stage 11, [Phi]_7).
3. If neither, the strongest exact partial statement you can prove (e.g. rigidity on an explicit open subset of U
   larger than X12's boxes, or for a whole class of 2-jets), and a precise statement of what blocks the rest.
4. Write `swarm/M21/theorem.md` (proved statements, with proofs), `NOTES.md` (status line at the top), `result.md`
   (what is established, evidence level of each item, what remains open).
