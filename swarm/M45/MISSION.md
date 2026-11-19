Last updated 2026-11-19 00:13 by the orchestrator (Claude Opus 5.5)

# M45: Boozer quasisymmetry as a circle action (round 8, long shot)

You are lane M45 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K1, K3, K4, K9, K14, K16, K34 in particular), `PRIOR_ART.md` in this directory,
and `reports/guide.tex` Sec. 3.3 ("The general case far from symmetry") and the open questions Q5 (general case), Q7
(finite trigonometric degree).

## Question

Everything decided so far is local (jets at a point or along a symmetry line) or near symmetry; the general case far
from symmetry has met the same finite stage-10/11 core from every local angle (KNOWLEDGE K4). This lane tries a GLOBAL
angle that uses the torus topology from the start.

For a Boozer-quasisymmetric field with nested flux tori and integer helicity (M, N), the symmetry field u is tangent to
the flux surfaces, commutes with B, preserves |B|, psi and the volume, and its orbits close on every surface (straight
lines of rational direction in Boozer angles), with a period T(psi). Rescaled by a flux function, u generates a circle
action on the solid torus that preserves B, |B|, psi and volume (check: [f(psi) u, B] = 0 since B.grad psi = 0). The
orbits Seifert-fibre the solid torus, with the magnetic axis as a (possibly exceptional) fibre. Averaging the Euclidean
metric over the action gives an invariant metric for which u is Killing; the question becomes whether force balance,
quasisymmetry and FLATNESS of the Euclidean metric force all non-invariant Fourier modes (in the circle angle) of the
metric to vanish, i.e. u Killing for the Euclidean metric, hence a continuous Euclidean symmetry.

Related earlier work (read before starting; say what is new relative to it): C6 (flat metric first: adapted
coordinates (p, s, t) with u = d_s, B = d_t; the problem as "a flat metric of a given form depending on s beyond
relabelling"); M28 (Newton form X_tt = grad(p + B^2/2) in the field-line time; Lemma N, coupling of Fourier modes in the
symmetry time through grad P; Theorems Q and K2: orbits of trigonometric degree <= 2 force axisymmetry; routes R1-R6 and
why they returned to the local core); M20 (intrinsic frames; identities on closed u-orbits); M14 (on nested tori frame
symmetries of B/|B| are multiples of u); X15, X18, X25, X26 (rigidity near symmetric data).

## What to do

1. Set up the circle-action formulation precisely: the action, its fixed points and exceptional orbits (the axis; the
   QA case (M, N) = (1, 0) against QH), the invariant metric, the Fourier decomposition of the Euclidean metric in the
   circle angle, and the equations that flatness, force balance and quasisymmetry impose on the modes. State which of
   them are new relative to C6 and M28.
2. Find the cheapest decisive first test: for example the linearised problem at an invariant (Euclidean-symmetric)
   configuration for a single mode k != 0 (does flatness plus force balance force it to vanish, globally on the torus?),
   or the mode coupling at degree 3 (M28's first open case, Q7) in this formulation.
3. Aim for one of: (a) a theorem for a restricted but global class (bounded mode number, metrics close to invariant
   ones in a norm, a special Seifert type); (b) a precise reduction of the global problem to a system for the modes with
   its overdetermination analysed; (c) a precise reason why this route returns to the local core (for KNOWLEDGE).
4. Proofs written out in `theorem.md`; computations exact where they decide something.

## Deliverable and stop

`swarm/M45/theorem.md`, `result.md` with evidence levels. Stop at (a), (b) or (c), or when your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 0-3; 3 GB per run; one heavy run at a time (four lanes share 15 GB).
