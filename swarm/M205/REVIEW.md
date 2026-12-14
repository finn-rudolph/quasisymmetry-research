# M205 proof review

**ACCEPTED for Q₂, C₃₂ and Q₃. GAP open for C₄₃.** The four-way identification and the
joint physical reduction still depend on `QS.PressureInput.c43_input`. This is a genuine
gap in the formalization. I found no defect in the mathematical statement of 19.

## Check at e8337ca61b31159d62da95786cae06214ffb4a9f

I ran `SW_MEM_GB=4 SW_CORES=12-15 SW_TIMEOUT=3600 swarm/sw lean-pressure M205 check.sh`
at the requested HEAD with the existing Lake cache and no comparator. **PASS**, exit 0.
The register had 91 rows, 70 frozen, with 257 project files. All frozen hashes matched.
The forbidden-construct scan had zero hits. The build including tests succeeded with
29 declarations using `sorry` directly. The axiom audit covered 4,375 declarations.
Of the 29, 28 are pre-existing proof stubs in the table below and one is new in M205.

The diff from the launch commit `6f0c38e` preserves M201's proposition, the M200 data
and all frozen files. The three new data rows are drafts. I matched their SHA-256
digests to the register and regenerated all three byte for byte with
`swarm/sw run M205 lean-pressure/gen/pressure_input_tables.py --emit` on a temporary
copy of the generator and its inputs. **No frozen changes proposed.**

## M205 declarations

The checker lists only names ending in `.proof` in its statement table. For the library
declarations I read its axiom output and ran its `qsCheckSorries` traversal on all six
roots via `swarm/sw lean-pressure M205 lake env lean --stdin`. Names below are in
`QS.PressureInput`. Source paths are relative to `lean-pressure/`.

| Declaration | Result | Proved or sole `sorry` dependency |
|---|---|---|
| `q2_input` | `inputValue d jet_Q2_0 l = 3 * Pressure.Q d 2 l` | proved |
| `c32_input` | `inputValue d jet_C32_0 l = 24 * Pressure.C d 3 2 l` | proved |
| `q3_input` | `inputValue d jet_Q3_0 l = 12 * Pressure.Q d 3 l` | proved |
| `c43_input` | `inputValue d jet_C43_0 l = 360 * Pressure.C d 4 3 l` | `c43_input` itself |
| `inputIdentification` | `QS.PressureRowModel.InputIdentification` | `c43_input` |
| `physical_reduced_identified` | reduced C, M, N vanish on ℝ given `D.HasPressureRows c` and zero shear jets | `c43_input` |

The first four rows quantify over every `d : PressureData`, every `J : Set ℝ` with
`d.RegularOn J` and `d.RatesOn J`, and every `l ∈ J`, under `PilotRegime d`
(`j₂ = j₄ = b 0 3 = 0`). Regularity supplies openness, positive curvature,
nonzero `n`, smoothness and the oscillator laws. The rates constrain `k` and `x`.
There is no assumption that any Q or C vanishes. The three proofs in
[`PressureInputQ2.lean`](../../lean-pressure/QS/Lib/PressureInputQ2.lean#L42) and
[`PressureInputRow3.lean`](../../lean-pressure/QS/Lib/PressureInputRow3.lean#L62) use only
`propext`, `Classical.choice` and `Quot.sound`. Writing `Tₘ` for the terminal polynomial
after solving degree m, the jets equal `3n [u]T₂`, `24 [v²]T₃` and `24n [u²]T₃`,
respectively, since `Qₘ = (m−1)n Cₘ₀`.

I also tested the downstream application in Lean on stdin. Given the same hypotheses
and `P4`, rewriting its three zero rows by the identities supplies M201's
`C_of_inputs` and `M_of_inputs` on all of J. The resulting pair of conclusions used
only the three allowed axioms. `N_of_inputs` additionally needs a vanishing C₄₃ jet.
The physical wrapper takes `HasPressureRows` as a hypothesis. This already supplies
regularity, rates, `b 0 3 = 0` via compatibility, and P6. Neither the algebraic
identities nor the wrapper depend on `QS.PressureRows.proof`. Deriving those physical
hypotheses from an equilibrium remains separate.

## New sorry and GAP

**Valid smaller obligation, plausible and still open.** The entire proof of
`c43_input` in [PressureInputIdentification.lean, lines 32–33](../../lean-pressure/QS/Lib/PressureInputIdentification.lean#L32)
is the sole new `sorry`. It is exactly the fourth conjunct of
[InputsIdentifiedOn](../../lean-pressure/QS/Lib/PressureRowModelRows.lean#L172)
with the original quantifiers and hypotheses of `InputIdentification`. Its caller
supplies them directly. It asks for one coefficient equality even where C₄₃ is
nonzero. The first three conjuncts are independently discharged.

The gap is real. `pilotIns_ok` stops at table degree 3 and `rep_radial` at degree 2.
The new coefficient is `[v³]` of the degree-four terminal calculation, so the
differentiated covector needs terms through degree 4. The following corrections to
[result.md §3](result.md#3-what-c43_input-needs) narrow the remaining work.

- **Profile degrees (lines 80–88).** `InsOk` at 4 requires density, longitudinal
  and speed through 4, angular and radial through 3
  ([PressureInputShape.lean](../../lean-pressure/QS/Lib/PressureInputShape.lean#L60)).
  In [PressureSources.lean](../../lean-pressure/QS/Defs/PressureSources.lean#L29),
  `I₆` and `pp4` multiply `q²` in angular and pressure slope, with `q = u² + v²`.
  The former first enters longitudinal at degree 6. The latter cannot contribute
  to the cubic radial source. The `mean₄` term of `combined` multiplies `q³`,
  and the centering term with `mean₄` in `particular` starts at degree 4.
  All three can be omitted here. The required addition to `combined` in this
  regime is `−(pp2 + pp · μ₂) q² / 4`, where μ₂ is the mean of the quadratic
  density. Include the quartic strengths and both cubic pairs, with sine slots
  `b₃₁` and `b₃₃` for frequencies 1 and 3. Index these pairs by degree and frequency
  so the (3,1) pair stays distinct from (1,1).
- **Last pivot and rates.** Put `F = beforeFree d 4 (shape d 3)`. The last pivot
  adds only `f u⁴` to the binormal. The difference in `Xl` is divisible by
  `u⁴` because D acts coefficientwise. The changes in `W` and `Xu` are divisible
  by `u³`, and `Xv` is unchanged. Thus both changes in `Pu,Pv` are divisible
  by `u³`, so their curl has zero `[v³]` coefficient. It suffices to prove in Lean
  that `5 C₄₃ = [u v³] Pv(d,F) − 4 [v⁴] Pu(d,F)` and check those two entries.
  The cubic transported modes enter the covector at degree 4 and the Euler
  expression at 5, so they never enter F. This avoids differentiating those
  modes. The replay below adds the P6 and T6 rates and declares the quartic
  strengths and `pp2` constant.
  Its match supports this route. The coefficient lemma, extended input proofs
  and degree-four kernel check are still needed.

## Controls

- The build covers `QS/Tests/PressureInputControls.lean`, including a changed Q₂
  coefficient and a doubled scale. In `PressureInputTable.lean`, `Rep … none`
  is vacuously true. Both `eqvO` and `finalCheck` reject `none`, so failed operations
  supply no equality.
- `swarm/sw run M205 lean-pressure/gen/pressure_input_tables.py --check` passed
  (1.4 s). The original input yielded three true results and doubling I₂ gave
  three false results. **Minor test weakness** at [line 593](../../lean-pressure/gen/pressure_input_tables.py#L593)
  of the generator. `not all(res)` requires only one failure. Use `not any(res)`
  to enforce the three failures claimed at `result.md:72–74`. This affects the
  regression test only.
- `swarm/sw run M205 swarm/M201/dict_check.py` passed (3.4 s). All seven exact
  plateau samples agreed, including C₄₃. All four negative controls disagreed
  on C₄₃. The symbolic replay below checks the whole coefficient modulo the
  two inverse relations. Both Python checks are controls only.

## Graph evidence

For [b29712d1](../../knowledge/graph/b29712d1.md), the new Lean evidence covers the
first three scaled input identities on the pilot domain above. The fourth identity,
the joint reduction and the physical derivation of 19 remain outside this verdict.

Lean: QS.PressureInput.q2_input, commit e8337ca61b31159d62da95786cae06214ffb4a9f, check passed

Lean: QS.PressureInput.c32_input, commit e8337ca61b31159d62da95786cae06214ffb4a9f, check passed

Lean: QS.PressureInput.q3_input, commit e8337ca61b31159d62da95786cae06214ffb4a9f, check passed

## Package status table

All 37 entries are frozen. Nine are proved. For each unfinished entry the right column
gives the exact Lean name from the audit, including the `.proof` suffix the summary
shortens. Each of the 28 reaches only its own stub. None uses `c43_input`.

| Frozen statement proof | Proved or named `sorry` dependency |
|---|---|
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | `QS.AngularDefect_witness.proof` |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity.proof` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | `QS.AxialStrength.proof` |
| `QS.AxialStrength_witness.proof` | `QS.AxialStrength_witness.proof` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | `QS.CoreActionExtension.proof` |
| `QS.CoreActionExtension_witness.proof` | `QS.CoreActionExtension_witness.proof` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk.proof` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness.proof` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile.proof` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | `QS.MagneticTimeAnalytic.proof` |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness.proof` |
| `QS.PeriodicMomentRigidity.proof` | `QS.PeriodicMomentRigidity.proof` |
| `QS.PeriodicMomentRigidity_witness.proof` | `QS.PeriodicMomentRigidity_witness.proof` |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity.proof` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity.proof` |
| `QS.PressureRows.proof` | `QS.PressureRows.proof` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness.proof` |
| `QS.PrimitiveRanks.proof` | `QS.PrimitiveRanks.proof` |
| `QS.PrimitiveRanks_witness.proof` | `QS.PrimitiveRanks_witness.proof` |
| `QS.RadialTransport.proof` | `QS.RadialTransport.proof` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness.proof` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | `QS.RegularAngularAction_witness.proof` |
| `QS.SingularDefectBounds.proof` | `QS.SingularDefectBounds.proof` |
| `QS.SingularDefectBounds_witness.proof` | `QS.SingularDefectBounds_witness.proof` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroHessianCircle.proof` |
| `QS.ZeroHessianCircle_witness.proof` | `QS.ZeroHessianCircle_witness.proof` |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments.proof` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness.proof` |

## Referee control for C₄₃

Run from the checkout root. This extends the lane's Python tables in memory.
Slots 39–43 are the quartic strength `B₄₀`, the two cubic sines, P7 and T7.
The cubic pressure source is the degree-three part of slope times density,
since the centering terms are even. The run took 16 s and printed
`[16694, 13702, 6138] 3576 3576 3576`. The three sizes count terms in F.
The last counts are the jet, its reduction and the reduced table entry.
The scaled comparison passed at 360 and failed at 359 as expected.

```bash
SW_MEM_GB=4 SW_CORES=12-15 swarm/sw run M205 - <<'PY'
import sys
sys.path.insert(0, "lean-pressure/gen")
import pressure_input_tables as t
from pressure_input_tables import *

# Bound every digit of both factors before adding packed exponents.
def checked_mul(p, r):
    for poly in (p, r):
        assert all(max(m.to_bytes(64, "little")) < 128 for m in poly)
    return pmul(p, r)
t.pmul = checked_mul

P = PIns()
old = P.b
P.b = lambda i, j: var(30+j if j else 39) if i+j == 4 else old(i,j)
I = Ins(4, P)
def mul(x, y): return mulO(4, x, y)
s = addO(cO(P.pp2), mul(cO(P.pp), mean2O(I.density)))
h4 = mul(cstO(4, const(-1)), mul(s, powO(4, qO, 2)))
I.density = addO(I.density, h4)
I.longitudinal = addO(I.longitudinal, h4)
f = hcO(3, mul(slopeO(3, P), I.density))
a = mul(cstO(9, pscale(P.ni, -1)), addO(mul(cO(const(10)), RO(f)), RO(RO(RO(f)))))
def pair(m, i, j):
    x, y = harmonicO(m)
    return addO(mul(cO(var(i)), x), mul(cO(var(j)), y))
modes = addO(mul(qO, pair(1,23,40)), pair(3,24,41))
I.radial = addO(I.radial, addO(a, modes))
RS.extend([(11, var(42)), (18, var(43))])
ALLOWED.update([11,18,31,32,33,34,38,39])
F = bfO(4, I, 4, stages()["X3"])
T = terminalO(4, I, F, 4)
J = jet("C43")
assert entry_ok(T, (0,3), J, 360, 0)
assert not entry_ok(T, (0,3), J, 359, 0)
print([size(z) for z in F], len(J), len(pred(J)), len(pred(T[1][0,3])))
PY
```
