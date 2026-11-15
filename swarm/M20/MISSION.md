# M20: vacuum class (b) on U in the intrinsic frame (F, G, chi): formal integrability, rigidity or existence

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md` (all sections), ID M20, cores 16-19
(`swarm/sw run M20 ...`; Singular / msolve / julia from the shell with `taskset -c 16-19` and a `timeout`).

Read first: `swarm/ORCH/vacuum_U_background.md` (the state of the question, written for this lane and three others),
then the sources it names. Three other lanes work on the same question from other sides at the same time: M21 (Claude:
identities among the 28 stage-10 conditions themselves), X15 (Codex: Lyapunov-Schmidt analysis at the symmetric locus),
X16 (Codex: solutions invariant under non-isometric groups, e.g. translation combined with chi-scaling). Read their
bulletin lines (`swarm/sw read M20`) now and then; use their results, do not duplicate them.

## Idea

On U the QS direction is determined by chi: u = grad F x grad G / W. In coordinates (F, G, chi) (valid on U), u is the
coordinate field d/dchi, three entries of the inverse metric are fixed (g^{chi chi} = F, g^{F chi} = G,
g^{G chi} = H), [u, B] = 0 and div u = 0 say that H and the volume W depend on (F, G) only, harmonicity becomes a
condition on H and W alone, and what is left is: a flat metric with these entries whose remaining entries g^{FF},
g^{FG}, g^{GG} may depend on chi. Symmetry is exactly chi-independence. (This is the orchestrator's derivation in the
background file; check it first.) Turning the problem into "which flat metrics of this shape exist" replaces the
jet bookkeeping in the Cartesian witness system by a geometric overdetermined PDE system to which the classical tools
apply: the structure equations of a flat 3-manifold in an adapted coframe, prolongation and involutivity (Cartan's
test, Cartan-Kaehler), the Spencer / Goldschmidt formal theory, compatibility conditions in closed form.

## Task

1. Verify the reformulation (or correct it), including what positivity and W != 0, G != 0 add. State it as a LEMMA
   with proof.
2. Analyse the formal integrability of the resulting system: find its compatibility conditions in closed form and
   decide one of
   (a) RIGIDITY: the conditions force d/dchi g^{ij} = 0 (to all orders, or to a finite order that already contradicts
       non-symmetry). This would be a theorem: no non-symmetric vacuum class-(b) germ at points of U. Check it
       against M18 Proposition 4: the proof must use G != 0 (at G = 0 non-symmetric stage-10 jets exist).
   (b) EXISTENCE: after finitely many prolongations the system is involutive with chi-dependent solutions; then
       Cartan-Kaehler gives local analytic non-symmetric vacuum QS fields on U. Exhibit the Cauchy data, and confirm
       on an explicit jet: compute its Cartesian jet and check M18's stage-10 and stage-11 conditions
       [Delta(u.grad F)]_6, _7 vanish there (exactly, or with an Arb certificate).
   (c) A precise reduction: the question equivalent to a smaller, explicitly stated system (e.g. ODEs or PDEs in two
       variables for the chi-dependence), with what is known about it.
3. Relate your conditions to the jet counts: M16's level counts and the "overdetermined by 5 at stage 10" must come
   out of your formulation; if they do not, find the discrepancy (it would point to an error somewhere).
4. Exact checks: sympy / Singular for the symbolic identities, the swarm's exact seeds (`swarm/M16/seeds.py`) and
   X3's / X12's certified stage-9 points (`swarm/X3/runs/`, `swarm/X12/runs/`) as test data.
5. Write `swarm/M20/theorem.md` (proved statements, with proofs), `NOTES.md` (status line at the top), `result.md`
   (what is established, evidence level of each item, what remains open).
