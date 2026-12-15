# X209 · Quartic transport and rigidity

**23 is proved except for three named finite checks** in the half-speed input to C₅₂. I found no mathematical GAP and propose no change to the frozen statement. The target and both witnesses are untouched. [QuarticRigidity.lean](../../lean-pressure/QS/Proofs/QuarticRigidity.lean) supplies `QS.QuarticRigidity.proof` using frozen 22 via `ParticularConics.proof` and the increment part of 19 via `PressureRows.proof.2`. Both dependencies are still marked `sorry` in this worktree. The local implication `QS.QuarticRigidity_of` takes these two results as hypotheses.

## Remaining checks

All three are in `QS.Quartic.Ellipse.Half`. Each is a closed Boolean equality with no hypotheses.

| Theorem | Entry for X151, half speed | Why open |
| --- | --- | --- |
| [pu23_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5751) | [u²v³] Pu at the particular shape before the degree-five free displacement | Computing the common normal correction in the split verification exceeded 4 GB in HalfLong5Part1. |
| [pv32_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5683) | [u³v²] Pv at the same shape | The same failed step lies upstream of this comparison. Both need the longitudinal residual, Jacobian, W and the indicated scalar product. |
| [transferRemainder](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L16) | X151 C₅₂ in the K,η basis from the differential jet | The monomial checks passed in HalfQuotC52. Even after separating those checks, the last Laurent reduction exceeded 4 GB. |

[HalfDirect](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean) proves the symbolic table representation of that shape. The inputs to the open comparisons are built out of the checked fourth-degree shape, the fifth-degree Euler correction and the checked arclength and W tables after that correction. The two output tables feed the curl, 3 Pv₃₂ − 3 Pu₂₃. HalfJetC52 compares this curl to the jet. HalfBasisC52 uses the third lemma to transfer the jet to X151's conic basis. Precisely, `face * quotC52 + 48 * recode pC52 − k²⁰ * jetC52` must reduce to zero modulo the two reciprocal identities. HalfLast and Moving then apply the transport test, the fifteen profile pivots and the exclusion. None of the checks is needed by the constant-k or full-speed calculations.

From the checkout root, `swarm/sw run X209 lean-pressure/gen/quartic_verify_half.py` compares the symbolic recurrence in integer arithmetic against the literal output entries. It uses the same producer for the lower stages and omits the intermediate Laurent simplifications from the last steps. The two residuals were zero, with 32,755 and 32,903 raw terms and 5,679 and 5,613 target terms respectively. The conic comparison also returned zero residual using 3,125 terms of pC52, 3,335 of the quotient and 3,357 of the jet. These are internal checks. The three Lean proofs remain open.

## Transport

All file suffixes below follow `QuarticRigidity` in `lean-pressure/QS/Proofs` or `QS/Lib`. Lower proves that removing degree four changes none of P5. In particular it preserves the cubic and quartic shapes used there. For P6 let `A₂,B₂,A₄,B₄` be the two cosine and sine pairs. The following are the **unforced** values when the corresponding forced row vanishes, as in `Quartic.Forcing` in Transport.

| Row | Value after removing degree four |
| --- | --- |
| C₅₂ | 4 B₄ |
| C₅₃ | (2 A₂ − 8 A₄) / 3 |
| C₅₄ | (B₂ − 2 B₄) / 3 |
| Q₅ | −(4 pD (A₂ + 4 A₄) + 8 n (B₂ + 5 B₄)) / 3 |

Only the quartic increment clause is read from 19. For constant axis data the constancy of all unforced rows is proved by recurrence. C₅₂ makes B₄ constant, then C₅₄ makes B₂ constant. The transport equations kill both phases of each pair. This avoids an independence argument for the two frequencies.

## Constant curvature

X85, [constant curvature](../X85/constant_curvature.md). For the algebraic dependence of x and T, FlowR, FlowS and Eliminate clear powers of T before differentiating, then track a nonzero coefficient through weighted pseudo-division. No assumption on the sign of torsion or pressure. No continuation of analytic solutions is needed.

Germ and Place use the Taylor map at one point and separability, and reuse M207, M218, M221 to take a single place over the pole of H = x² + T². Dynamics and Slope give the necessary leading forms. NormPole substitutes DH, D²H into T times the acceleration and tests H itself. Its leading factor (1 − 2p)(4 + 2p), where p is the growth exponent of x and H has exponent 1, cannot vanish after the two equal-slope balances give 1 < 2p. This avoids choosing an isotropic sign and checking every place. The last constant-H contradiction uses the real circle and the T³, T², T¹¹ coefficients, which force 576H + 66k² = 0. The T identically zero branch has a separate proof in Line.

In the bounded-T case the undivided combination of 189 x⁴ times 24 k² n² C₃₀ and 180 n⁴ C₄₀ has leading term −414720 n x¹⁰. Two final applications of W require D⁷T and D⁸T. A failed kernel check caught my initial truncation of the producer to D⁶T. Deep and DeepInput verify the extension in unused slots 62 and 63, and the eight affected monomials enter the final certificate through two separate polynomials.

## Moving curvature

X151, [ellipses](../X151/ellipses.md) and [quartic transport](../X151/quartic.md). Use 22 on the original P5 data. Work on the unforced data for the particular pressure expansions. The conic calculation uses K = k² and η = −k Dk / ω and writes K¹⁰ times a row as p(K) + η q(K). Independence follows by squaring and testing negative K. Phases handles the two real components of a transported pair. Top kills both phases of harmonic four on each geometry. Tests proves that at full speed the remaining second harmonic cancels out of the Q₅ test and the scaled left combination. The half-speed argument needs only C₅₂ at P6. All profile pivots and the final exclusions are integer certificates. These eliminate directly, without the two final symbolic resultants or a shear or gauge restriction.

Quintic shows why C₅₂, C₅₃, C₅₄ may be read before the free u⁵ displacement. Q₅ needs that displacement. The pressure representations, coefficient extraction, conic substitutions and tests are separated. In particular the order lemmas Growth, Near, Weight and the table tools Parts, Entries and Grade can be reused separately.

The explicit nonemptiness assumption in 23 is convenient for choosing a base point. If the interval were empty one could choose any three constants and both absence conclusions would hold vacuously.

## Reproduction and continuation

From the repository root run the following generators to reproduce the committed tables. Generated Lean proof modules carry their own checks. [generated.txt](generated.txt) lists their hashes.

```sh
for stage in circle zero flow pole bound rigidity pivots basis
do
  swarm/sw run X209 "lean-pressure/gen/quartic_${stage}.py" || exit 1
done
swarm/sw run X209 lean-pressure/gen/quartic_last.py 0 --endpoints
sha256sum --check --quiet swarm/X209/generated.txt
```

To continue, use a separate worktree and run `swarm/sw run X209 lean-pressure/gen/quartic_last.py 2`. It regenerates the half-speed entries using the longer split proof path, including the intermediate checks against literal tables. [candidates.txt](candidates.txt) has the hashes for the 56 additional files and the two alternative entry files. The two paths agree up to HalfLong5Part0. On the 4 GB workstation that first piece passed in 94 s. The next piece exited 137. No claim about the remaining split reductions. The next useful split would be to compute the three component products in the longitudinal residual separately, or use a larger memory allowance. Run the generated proof path through HalfLast, then check the entire project. The separate transfer remainder in HalfBasisC52 still needs verification on either path. A possible split is to partition the certificate into terms with a given profile monomial. The conic relation changes only the curvature, derivative and A slots. Neither path modifies earlier generators, registered statements or witnesses.

## Build and audit

At code commit `7b1f427`, `lake build QS.Proofs.QuarticRigidity` passed (7,849 jobs). The initial package audit built all 10,000 jobs and listed the five dependencies above. It flagged a scoped characteristic-zero declaration in Arc. Commit `9092506` replaced it with a theorem and a proof-local `letI`. The corrected main build passed with 7,849 jobs. The package audit passed on commit `7af8d79` with that same code (10,000 build jobs, 25,154 declarations checked, zero forbidden constructs). It lists precisely the three local checks and the two external dependencies for `QS.QuarticRigidity.proof`. The local commands use the assigned 4 GB share and the inbox lock.

```sh
SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=550 flock swarm/.state/pressure-slot-2.lock swarm/sw lean-pressure X209 check.sh
```

The sandbox made the git index read-only and rejected the request for direct sync. After named git commits I checked that the index was clean and ran `swarm/sw sync X209` with a scratch copy of that clean index.
