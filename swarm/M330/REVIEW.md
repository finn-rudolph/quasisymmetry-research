# M330 proof review, session 2

**ACCEPTED for the arithmetic and the three downstream interfaces** at
`d2e60e5e6ae70ee381e7d86b0509c292eb63742c`, relative to `5dc99cb`.
The proof changes in [items 2, 4, 5 and 6](REVIEW_1.md) are sound. I found no new or inherited
`sorry`, named proof obligation, mathematical GAP or frozen statement change in these roots.
One session 1 evidence script broke in item 6. The nine registered outputs all reproduce.

## Finding to fix

[c03_probe.py, lines 105–107](c03_probe.py#L105-L107) still sets the old evaluator globals,
installs a zero-argument `lower` and calls `pe.collect()`. I reproduced exit 3 after the twelve
chain input comparisons, before either 19π comparison. [The evaluator](../../lean-pressure/gen/projected_eval.py#L71)
now takes `test, speed` and calls `lower(speed)`. Replace those three lines inside the loop with

```python
        pe.lower = lambda a: lower(a, True)
        p, t, WL, slots, value, L = pe.collect(test, speed)
```

In a disposable copy that change reproduced [c03_probe.txt](c03_probe.txt) byte for byte after its
two comment lines. The chain inputs remain independent of the restored coefficient in this
reconstruction. Five L slots and 26 factor occurrences depend on it, with none for B. This
diagnostic is separate from the generation and Lean proof of the certificates.

## Checks at the reviewed revision

- The targeted cached build passed (5,713 jobs) on cores 10–11 with a 4 GiB cap.

  ```sh
  SW_MEM_GB=4 swarm/sw lean-pressure M330 lake build QS.Proofs.FullSpeedTestChain QS.Proofs.HalfSpeedTestChain QS.Proofs.ThirdSpeedExclusionChain QS.Proofs.ConicFifthSlotsEval QS.Lib.CertLayout
  ```

- I ran [LaneUses.lean](LaneUses.lean) and extended [M330Axioms.lean](M330Axioms.lean) in scratch
  via `swarm/sw lean-pressure M330 lake lean`. The 26 results matched [axioms.txt](axioms.txt).
  The 11 chain theorems, two contractions and 11 library names use only `propext`,
  `Classical.choice` and `Quot.sound`. I also checked `unitPoint`, `RowLift.eval_const`
  and every theorem in the nine data modules. All 145 data theorems use only `propext`
  (4 certificate sums, 19 steps, 13 bounds, 2 pole identities, 105 slots and 2 contractions).
  The changed Lean sources show no holes or new trust mechanism.
- In an empty output directory in a temporary copy, I ran the X313 JSON generator and
  [integer replay](../X313/replay.py) through `swarm/sw run M330`. The 97,336 bytes had SHA-256
  `736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d`.
  All 11,615 products passed. I ran the six generators in [replay order](replay.sh), including
  both evaluator choices. All nine files matched HEAD, the checkout and their individual
  [register hashes](../../lean-pressure/STATEMENTS.md). Only the full certificate and the three
  conversions changed. The four JSON consumers check its digest directly. The pole and evaluator
  generators instead check against conversion data, a qualification to “every generator” in the register.
- As a separate arithmetic check I decoded the packed coefficients into integer Laurent polynomials
  by subtracting the inverse digits for A and ω. I expanded all 19 step sums with the lifted
  certificate inputs, including the output factors and signed remainder pairs. Every coefficient
  vanished. The output constants were nonzero throughout.

## Changes and interfaces

**2. Bivariate elimination.** In [projected_bivar.py](../../lean-pressure/gen/projected_bivar.py),
write $T=λω^{-2}$ and $P(z)=\sum_i c_i λ^i z^{m-i}$, where $M\,\mathrm{raw}(v)=\sum_i c_i ω^{2i}$.
The multiplier $MT^m$ and the signed $I-v$ correction give $P(T)$.
Since $\mathrm{relB}=dω^2(S-T)$, the second correction adds $P(S)-P(T)$.
The generator checks the identity, the absence of stripped factors and proportionality
to both X313 and the serialized input before copying A, clearing denominators and dividing by the gcd.

| Family and input order | Actual raw multipliers | Output constants |
|---|---|---|
| 23H Q, M, P | $4ω^{-6}, 8ω^{-8}, 16ω^{-11}$ | −1, −1, −1 |
| 26C Q, R, S | $3Aω^{-6}, 3Aω^{-8}, 3Aω^{-8}$ | −8, −512, −16 |

All six factor lists are empty. `Step.sound` never divides by the raw multiplier or by S.
The same two unit pairs suffice. The relation inputs at the stated r are still
$-960ω^3\,\mathrm{relB}$ and $4ω^2\,\mathrm{relB}$, respectively.

**4. Full speed.** At $I=0$, `rawF` (six times the residue) equals $3+2(A-A^{-1})ω^2>0$ for $A>1$.
Thus `rawF = 0` forces $I\ne0$ before [the chain](../../lean-pressure/QS/Proofs/FullSpeedTestChain.lean)
uses it for the pole or the conversion. The restored H identity first forces J to vanish,
then the restored L identity gives `Lreg = 0`.
`rawF_below` permits one `Step.sound_below` before the split. Both former F specializations equal
`rawF`, the three multipliers agree across branches and `in1F = in0F` by `rfl`.
The remaining six V substitutions have the corrected plus sign with the shared stored quotients.
Together with six branch conversions and `cF` this gives 13 steps. I and I² cancellation guards
remain in place, including when both branch conditions hold.

**5. Layout.** [CertStep](../../lean-pressure/QS/Lib/CertStep.lean) publicly imports
[CertLayout](../../lean-pressure/QS/Lib/CertLayout.lean). The latter needs only `RowLiftSound`
from QS. The step checker and its soundness argument are unchanged. The full chain uses
`RowLift.eval_const`. The export `QS.Products.mono_eq_prod_lt` resolves to
`QS.RowLift.mono_eq_prod_lt`. I checked qualified resolution and rewriting under
`open QS.Products`. Its type is the same up to binder names. Named arguments `A` and `N` would
now be `M` and `n`. Both downstream `ConicFifth` files use `mono_eq_prod_lt _ hm`.

**6. Points and generators.** I compared all 11 public chain signatures with the base revision
and proved equality of each new `pt1` with its old definition at every index in scratch.
The three private conversion points use the right tails. The two short `eA` proofs remain local.
The actual `simp […, pt1]` pattern works. `unitPoint_agree` covers indices below 5 only.
With the lane definitions of `vars`, `base` and `FifthValues.point` copied into scratch,
`eval_below` with `interval_cases` and `rfl` worked through index 4 for `base` and through
index 5 for full and half against `FifthValues.point`. In particular V is at 8 in `base`.
The shared helpers use X313's `lower` and `project`. Importing `projected_eval` with a JSON path
on the command line now works.

I compared the raw and relation definition lines byte for byte. I also ran each lane's actual
pivot generator in isolation with the regenerated M330 data. Each output matched the lane's
committed pivot module byte for byte.

| Consumer snapshot | Chain theorem | Inputs checked | Reproduced module |
|---|---|---|---|
| X328 `0ccfd8e` | `third_excluded` | `rawQ2, rawQ, rawR, rawS` via `conic_pivots.py` | `ThirdSpeedPivots` |
| X329 `d5482ca` | `regular_tests_excluded` | `rawF, rawD, Hreg, L83` and the `relV1` wave law | `FullSpeedPivots` |
| X330 `8021db7` | `half_B_excluded` | `rawQ, rawM, rawP, Breg` | `HalfSpeedPivots` |

The [calculation note](../../lean-pressure/CALCULATIONS.md#L402) now agrees with the four
frozen entries on `swarm` at `594bdf8`. [step_terms.py](step_terms.py) reproduced 2,081 → 713,
996 → 396 and 2,740 → 2,647 coefficient/code pairs for 23H, 26C and 23F.
The interleaved [CPU samples](build_times.txt) support the reported conversion means.
The chain timings span different loads. The older 10–20% estimate still lacks an isolated
conversion linter comparison.

## Remaining simplifications and scope

- **Shorter generator, identical data.** I tested Horner evaluation for both $P(S)$ and
  its divided difference at S and T. Start `target, qB = {}, {}`. For `i = 0, …, m` update
  `qB = add(target, mul(T, qB))` first, then
  `target = add(mul(S, target), scale(c.get(i, {}), lam ** i))`.
  Keep the final $1/(dω^2)$ scaling. This replaces both power tables and the nested sum.
  Both conversion files remained byte-identical. The duplicate step emitters could also be shared.
- **Optional elimination of the A copy.** A scratch trial kept A at 0 and placed r at 5.
  Map certificate code $m$ to $m\bmod256+256^5\lfloor m/256\rfloor$.
  Two applications of `mono_split` at 1 and 5 and `mono_lt_256` give the evaluation lemma.
  Dropping `relA`, its six multipliers and the two `eA` proofs left 608 and 277 pairs.
  Both exclusions passed with standard axioms. I checked both conversions and chains together
  in one scratch module per variant with cached imports and `lake lean`, in order old, trial,
  trial, old. Wall seconds were 6.14, 6.01, 6.24, 6.08, CPU seconds 9.91, 8.89, 9.83, 9.85,
  and maximum process RSS 1,405,472, 1,393,004, 1,394,144, 1,408,780 KiB. The extra layout
  lemma reduces the tables by 224 pairs with little measured time benefit. I would keep the present layout
  unless another consumer also needs that map.
- The optional product checker trials and unrelated layout migrations from item 5 remain
  untested here. Leave items 1 and 3 pending X333's choice of slot data. The contractions
  certify stored slots. Connecting the actual P5 rows and 19π to the exclusions remains with
  the application lanes. I did not rebuild their large lower jets. No package audit or
  comparator ran here. ORCH checks the combined revision before merge.
