# M129: closure of the axis in R^3 at finite W

Brief by the orchestrator. The user chose this lane from the R14 strategy panel on 2 Dec.

## Why this lane

The conjecture (N) [2f15dd88] says h_F >= 0 for a quasisymmetric vacuum germ along a closed axis. Two panelists found
independently that the closing of the axis in R^3 must be the input (`rounds/R14/strategy/opus.md` Sec. 1 item 4;
`fable.md` Sec. 1 point 1):
- An elliptic helical vacuum field, taken modulo one pitch, is an exact quasisymmetric vacuum field with a closed
  elliptic axis on R^2 x S^1. Its axis data are periodic and h_F < 0 (M126 Cor. 3.1).
- So every argument that uses only periodic axis data and the local equations fails. That covers the loop identities
  (S4.1) and (LM) and the mean identities of M126 Sec. 4.
- A proof must use that the axis closes in R^3 itself. So far only X65's closure moments do, at first order near
  planar curves (`swarm/X65/REVIEW.md`).

**Use this as a filter.** Test every candidate argument against the helix in the screw quotient. If the argument
would also hold there, it cannot prove (N).

## The question, in three steps

1. **A signed tangent projection** (`rounds/R14/strategy/astra.md`, proposal 2). In M126's Bishop notation put
   w = W_0/4 = Im(conj(K) g), Omega = sqrt(-h_F) and A = (|g|^2 + Omega^2 |K|^2)/(2w).
   - Astra reads A = (1/2) T·(curl u) off M126's first-order identities. Check this.
   - On an elliptic axis, |A| >= Omega > 0 with a fixed sign.
   - **Does level 4 force a constant vector P with P·T = A along every real elliptic level-4 arc?** If it does, then
     on a closed axis 0 = P·(Gamma(L) - Gamma(0)) = integral of A ds, which is impossible. That proves (N) at every
     W != 0, special values included.
   - On tau != 0 the condition is equivalent to R = tau U' - tau' U + tau^3 A'/kappa = 0, with U = (A'/kappa)' + kappa A.
     Try to derive R = 0 from Xi_4 = const and its first flow derivatives, with all seven constants free.
   - Control: X31's closed embedded curve passes levels 2-3 with h_F = -1 and has R = 3 A tau kappa' != 0, so level 4
     must be what excludes it (astra.md, proposal 2).
   - An exact admissible real level-4 jet with R != 0 ends this step.
2. **If step 1 fails: a rank count** (`opus.md`, P3).
   - The closure map Gamma -> SE(3) gives six conditions with no constants. Their linearisation pairs the curve's
     normals with the Euclidean Killing fields; X65's three identities are the planar case.
   - Can pairing the level-3 and level-4 identities (with the reality square of M126 Sec. 4(3) and (S4.1)) against
     these six functionals eliminate the seven constants and leave a signed relation with no constants? Decide it by
     a count before computing.
3. **If neither closes: the negative.** Look for a closed curve in R^3 with real, periodic, non-Killing data of
   levels <= 4 and h_F < 0, in the cheapest class (curves with a discrete rotational symmetry, where the closure
   functionals lose rank). That would show that no near-axis argument at level 4 proves (N), and that (R4) is not the
   question.

## The critic's test (`rounds/R14/critic.md`)

State in `result.md` where a counterexample could still live after your result.
- If step 1 succeeds: nowhere with W != 0 on the axis.
- If step 2 succeeds: only where the closure functionals lose rank. Name that class.

## Known results (do not re-derive)

- **M126's hierarchy and its review:** `swarm/M126/lane/result.md` (levels 2-4, Prop. 7.1, Thm 3, Cor. 3.1, Sec. 4)
  and `swarm/M126/REVIEW.md`.
- **Levels 3-4 in operator form:** `reports/geometric.tex` (Theorem levels34) and `swarm/X60/lane/result.md`.
- **X63:** level 3 has no local first integral at W != 0.
- **X65:** the closure moments, and the scalar Bochner identity is insufficient.
- **X31's closed curve:** `swarm/X31/closure_proof.md`.
- **X64 and its review:** level-4 polynomials in `swarm/X64/lane/` (`r4_mod.py`, `polys/`).

## How to work

Geometry and beauty first: the space curve and its frame, the Euclidean Killing fields, the closure map, the curve
of metrics. No Taylor patchwork and no long case analyses. Computer algebra only for exact checks a reader can rerun
in seconds.

## Setup

- Model: Opus at max effort.
- Cores 4-7: run with `SW_CORES=4-7 swarm/sw run M129 ...` (whole GB in SW_MEM_GB).
- Memory: 2 GB in total.
- Time limit: 4 hours from the start.
- No cluster.
- Rules: `rules/LANE.md`.
- `result.md`: statements, complete proofs or exact counterexamples, what failed and its exact scope, and the
  critic's test.
