# The signed section at the star

Use revision `4639910`. The common statements live in
`QS.ParticularAlg.Fast.Branch.Signed.StarSeries`, over
`{K : Type} [Field K] [Algebra ℂ K]`. The [inputs](REGISTER.md)
and `QS.Proofs.AlgStarSection` are shared by 13 and 20.

## ORCH handoff to X272

At `c2973f9` all existing AlgStar and AlgSigned modules agree with
X271. For the common proof add the following modules from `4639910`.

* `QS.Proofs.AlgStar` followed by each of Tests, Axes, Mixed,
  Compare, Initial, Read, Unique, Compute and Direct
* `QS.Lib.AlgStarMixedCheck`, `QS.Data.AlgStarMixed` and
  `QS.Data.AlgStarAxes`
* The two data rows from the pressure register and generators
  `gen/alg_star_mixed.py` and `gen/alg_star_axes.py`

Use the matching build artifacts for AlgStarCompute and AlgStarDirect
from 33419023 and the X275 mixed check from 33343829. In
`TransverseCenterProducts` import `QS.Proofs.AlgStarTests`. The proof of
`Signed.star_tests` is `i.tests c f q`. The shared file for 20 is
unnecessary to this import. At integration merge both assigned proofs
and their import with X281's `TiltCurve.quadratic` and its import.

## X272 and secondary sites

Use `Input K` in the order x t a b s y d h. First six entries are
PowerSeries K, last two K. The common theorem in `QS.Proofs.AlgStarTests` is

```lean
theorem Input.tests (p : Input K) (c : p.Center) (f : p.Flow) (q : p.Laws) :
    p.slots.Products ∧ p.slots.Axes
```

`p.M` is 16 times the pole-free polynomial of X153 S, and
`p.residual` is 480 times its N. Both come from Lift('u') after
the signed substitution. Use `p.Flow` for all three sites. The star
centre and the three pressure laws are separate. On the other sites
only the two logarithmic laws are relevant. The formula for d and h
in 20 is `profileD` and `profileH` on `constants d s`.
For 13 take d=2-e, h=13d²/16-53d/16-9c30+29/8.
`QS.Proofs.AlgStarM` gives the R comparison for 13 and 20.

## X275

`QS.Proofs.AlgStarMixed` provides the implication

```lean
theorem Constraints.products {l : Slots K} {d h : K} (q : Constraints l d h) :
    l.Products
```

See `Constraints` at the bottom of AlgStarSection. `residualRow i`
is exactly denominator i times G.F[i] from X158's force(generate(11)).
The first 12 entries are R₀ through R₁₁ after both pivots. The last
12 are the differentiated N₀ through N₁₁. `wRow` is exactly 2304
times G.extra[1]. Codes are ascending, digit 0 = X as agreed.
No content removed. See the [earlier notes](NOTES.md) for matrix inputs.

## X276

`QS.Proofs.AlgStarN` supplies the following in
`QS.ParticularAlg.Fast.Branch.Signed.Path` (outside StarSeries).

```lean
open StarSeries
variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
    {u : Signed (polar h)} {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular}
    (p : Path f χ (residual d s) K)

theorem n_reduced (hf : p.sectionInput.Flow) :
    ∃ c : K, c ≠ 0 ∧ p.nSeries = PowerSeries.C c * p.sectionInput.residual
```

Here `p.sectionInput` in AlgStarSection is the six map images, with
d,h the algebraMap images of `profileD (constants d s)` and
`profileH (constants d s)`. The profile agrees on all entries used.
`Path.n_normalization` gives the exact factor 3/4. The proof uses
`Path.section_flow` for hf.

For X272 use `StarSeries.pressure_identity` and
`StarSeries.transverse_identity` in QS.Proofs.AlgStarM. With
k = z.c.higher 2 2 the input uses 16h = 13d²-53d+58-48k.
The first identity compares 3R with 4mValue+x*y*correction, the
second compares x*correction with four times Signed.correction at
c=0. Both are over arbitrary commutative rings. The first takes
`Identities x t a b s y d a' a'' s' 0` from AlgFastBranchMSpecial.

For orchestrator handoffs carry [AGENTS.md](../../AGENTS.md) forward.
At start and after compaction follow the restart instructions in
[working memory](../ORCH/WORKING_MEM.md), the repository rules,
full [Lean guide](../../lean/README.md), current pressure guide
via `git show swarm:lean-pressure/README.md` and current user decisions.
The user accepts the 364 GB shared coefficient check. The separate
split measurement is independent of this handoff.
