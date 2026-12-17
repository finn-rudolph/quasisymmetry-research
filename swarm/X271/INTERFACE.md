# The signed section at the star

Import `QS.Proofs.AlgStarSection`. All interfaces below are in
`QS.ParticularAlg.Fast.Branch.Signed.StarSeries`, over
`{K : Type} [Field K] [Algebra ℂ K]`. I own this module, the
[inputs](REGISTER.md), and the applications of both test families in
`QS.Proofs.AlgStarPath` and `QS.Proofs.AlgFastBranchStarTests`.

## X272 and secondary sites

Use `Input K` in the order x t a b s y d h. First six entries are
PowerSeries K, last two K. I will provide in `QS.Proofs.AlgStarTests`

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
For 13 take d=2-e, h=13d²/16-53d/16-9c30+29/8. I will provide
the R comparison for 13 and 20 in `QS.Proofs.AlgStarM`.

## X275

Please supply in `QS.Proofs.AlgStarMixed`, importing AlgStarSection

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
I will apply the lemma under that name as a separate named obligation
until we can merge. No need to edit any of my files.

## X276

Please supply in `QS.Proofs.AlgStarN`, importing AlgStarSection, in
namespace `QS.ParticularAlg.Fast.Branch.Signed.Path` (outside StarSeries)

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
`profileH (constants d s)`. Check NRow.profile agrees in slots ≤38.
I will prove hf in my own files and apply the result. If your proof
needs slightly different conventions send a note through ORCH.

For X272 use `StarSeries.pressure_identity` and
`StarSeries.transverse_identity` in QS.Proofs.AlgStarM. With
k = z.c.higher 2 2 the input uses 16h = 13d²-53d+58-48k.
The first identity compares 3R with 4mValue+x*y*correction, the
second compares x*correction with four times Signed.correction at
c=0. Both are over arbitrary commutative rings. The first takes
`Identities x t a b s y d a' a'' s' 0` from AlgFastBranchMSpecial.
