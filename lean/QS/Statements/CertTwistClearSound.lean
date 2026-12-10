module

public import QS.Defs.CertTwisted
public import QS.Defs.CertChart
public import QS.Defs.Places

@[expose] public section

namespace QS

open Cert.Place TStar

/-- M155, clause T(ii,iii). After multiplying by the indicated powers of c,d,t, a
residual in the true jets is the stored division-free polynomial in the twisted jets.
This is an identity of the frozen chart ring at every specialization of the constants. -/
def CertTwistClearSound : Prop :=
  ∀ c : Clearing, checkClearing c = true → ∀ k : Constants ℂ,
    let letters := fun (twisted : Bool) (j : ℕ) =>
      if h : j < 24 then Cert.chartSymbols k ⟨j,h⟩
      else if j = 24 then D k (coord .t)
      else if j = 25 then D k (coord .a)
      else
        let i := j - 26
        let n := i / 2 + 1
        if twisted then (if i % 2 = 0 then twistC k n else twistD k n)
        else (if i % 2 = 0 then jetR k n else jetS k n)
    let value := fun (x : ℕ → ChartRing) (p : Cert.Place.Poly) =>
      algebraMap ℚ ChartRing (1 / (p.den : ℚ)) * Cert.eval x p.num
    value (letters true) c.result =
      algebraMap ℚ ChartRing ((c.scaleNum : ℚ) / (c.scaleDen : ℚ)) *
        coord .c ^ c.cPower * coord .d ^ c.dPower * coord .t ^ c.tPower *
        value (letters false) c.source

end QS
