# X324 · 19π in the orthonormal frame

**The three tests can use the actual fourth shape, with both poles retained.**
For the statement use [NL1a](NL1a.md). For the proof use
[NL1b](NL1b.md). Both agree with [X325 at 10d83f5](../M329/x325/swarm/X325/result.md).
The 06:20 instruction keeps P5 and the 06:18 approval places the fixed data
in one registered Defs row. All files here are scratch work for the proof
writers. The main Lean project was left unchanged.

## Results and evidence

- **CLAIM, written proof for review.** [NL1b §§1–6](NL1b.md) derives the
  projections on a regular connected open subarc directly from 19. It uses
  the stated wave and compatibility, including the zero cubic strength
  coefficient. The internal calculation works before any lower pivots.
  [§7](NL1b.md#7-exact-map-for-the-m279-evaluator-files) gives a specialized
  alternative with P5. Neither version assumes P6 or Π.
- **Exact, internally checked.** The [fixed statement data](ConicFifthValues.lean)
  contain 388, 496 and 90 terms at scales 270, 540 and 60. They agree with
  [literal evaluation of 19](emit_values.txt) and with the [calculation from
  shape 4 only](raw_contract.txt). The draft bundle [comparison](prepare_draft.txt)
  checks the same definition bodies. The [slot convention](NL1a.md) includes
  the change from b to η. In particular use **+4Aω** on the odd C₅₃ coefficient
  of the D3 tuple.
- **Exact, internally checked.** [chain_check.py](chain_check.py) derives
  [16 solves per speed](chain_check.txt) and [all solved values and residue
  quotients](chain_values.txt). For type 1, the actual Q₄ slots give
  $3ω^2 F = Q_4[-1]-(A/2)Q_4[-2]$. Thus F vanishes without dividing by
  $I_2$. With all poles retained the chain inputs are $6F,30D,9H,360L$
  modulo F. For type 2 the inputs are $Q,10M,5P,1440B$ exactly.
  The comparisons read the actual M279 integer lists.
- **Exact, internally checked.** [All 195 weights](weights.txt) agree with
  [X313 after conversion](adjoint.txt). [Every factor and ordered product](factors.txt)
  in both M279 evaluators is recovered from the orthonormal lower shape,
  including all aliases in [L](factors_L.txt) and [B](factors_B.txt).
  [pole.py](pole.py) computes the correction to the regular L evaluator on
  **shape 2 only**, and [compares every changed weighted entry](pole.txt)
  with the change in the fourth shape. This avoids assuming H vanishes.
- **Exact, internally checked.** [direct_check.py](direct_check.py) compares
  each scalar step with the literal recursion on all symbolic parameters
  and [24 rational instances](direct_check.txt). A separate [Taylor
  implementation](jet_check.py) checks [24 rational jets](jet_check.txt)
  at both turns and on both sheets. Sampling tests the implementation.
  The symbolic identities establish parameter coverage.
- **Exact, scratch Lean.** The [replay](replay_lean.txt) checks the general
  linear and free steps, the signed-shift calculus, all three expansion
  witnesses and all 195 weights on arbitrary arrays, using standard axioms.
  [FifthTransfer](FifthTransfer.lean) checks P6 ⇒ P5 ∧ Π and the conic
  exclusion using 19π and 23F/H. In particular the universal tests need
  existence of a triple from 19π. Its theorem `of_tables` takes the seven
  lower tables and the three projected equalities. These are conditional
  reductions of the actual draft.
- **Exact, scratch Lean.** A stronger reduction is now available.
  [FifthBase](FifthBase.lean) verifies `BaseCheck → ConicFifthSlots`
  with [standard axioms](base_lean.txt). The 17 fields per speed are
  the 12 homogeneous displacement parts of shape four and the five
  unweighted scalar sources in [NL1b §8](NL1b.md#reducing-93-physical-inputs-to-17-base-fields).
  All 150 velocity and derivative checks, the four physical product
  identities, the 44 support bounds, 180 exact list filters, 9,632 signed
  summands, and three contractions are downstream of these fields.
  The [type 1](lower_1.txt) and [type 2](lower_2.txt) inventories include
  every unselected atom. [Replay instructions](NL1b.md#9-checks-estimates-and-replay)
  give the order and generators. I checked that all six relevant files
  in the main checkout agree byte for byte with the supplied X325 copy.

## Structure

**Exact for these graded identities, heuristic for implementation cost.**
Pull back by $u=k^4 U',v=k^2 V'$. The lower displacement has grades $3,3,4$,
the four lower residuals have $4,2,0,-2$ and the pre-free curl has $-4$.
Every derivative costs two powers of k. Thus $K^{10}$ suffices without
a cancellation argument, even on the more singular type 2.
[valuation.txt](valuation.txt) checks every contributing edge and factor
against these grades. The [linearized solve](FifthResponse.lean) and
[table operations](FifthTables.lean) implement the same grading.
In these coordinates the generic projection only needs 106 or 74 distinct
input keys. There is no need to form a degree-five displacement table.
This is a way to shorten the formal ending. It does not change the
equilibrium classification or the graph.

## Limits and failure modes

- Erasing quartics separately in each selected slot fails. Seven type 1 and
  two type 2 curl inputs change in the [raw audit](raw_contract.txt). They
  cancel in the projection. The type 2 pure scalar sources contribute
  $-4ω^2 V/5$, so dropping all scalar sources would also fail.
- Deleting the fourth pole before applying L would leave a correction
  $-ρ\,\mathrm{qJ}/14400$ after the early pivots. P5 alone does not give
  H as an extra zero hypothesis. The regular representative works after
  restoring the pole or inside the exclusion argument in the proper order.
- A formal polynomial identity on pivots is separate from showing that
  every compatible subarc has those pivots. The [consumers](NL1a.md#4-consumers)
  describe that step. The rational checks include instances without P5.
- The complete Lean instantiation of 19π remains P19π's task. No self-review
  grade is claimed.

## Next steps

Start with the orthonormal lower shape and scalar source tables shared with
T2/T3. Use the [order and exact interface in NL1b §8](NL1b.md#8-suggested-lean-assembly).
For cost planning see [§9](NL1b.md#9-checks-estimates-and-replay). A first
integration pass should allow a proof-writer shift and a cluster node
with 128–256 GB for the existing lower-table style. This is a heuristic
allocation based on the wave-free sizes. The true cost with waves and
the cost of proving the concrete table equalities remain open.
The separate route (a) was not pursued. Its main advantage would be reuse
of a complete degree-five evaluator if the sparse connection proves more
expensive. The public statement allows either route.
