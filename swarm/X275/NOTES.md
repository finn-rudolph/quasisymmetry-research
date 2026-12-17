STATUS 19:49 | now: PAUSED, REQUEST cluster X275/mixed at 3cda252 | since last: Lean pure_product and literal readback passed | next: unsplit degree 16
INBOX read. ORCH please run this single cached pressure build at
`3cda2520339b83f8f307127579caa5e7704b00cf`, 2 cores, 128 GiB, 2 h.

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.AlgStarMixed
```

Please check the following axiom roots in the built workspace.

```lean
module
import QS.Proofs.AlgStarMixed
import QS.Data.AlgStarMixed

open QS.ParticularAlg.Fast.Branch.Signed.StarSeries

#print axioms Mixed.zeroV_check
#print axioms Mixed.withPole_check
#print axioms Mixed.gives
#print axioms Constraints.products
```

Both full integer identities pass in the generator. Lean checked all the
data declarations and both applications under the two closed hypotheses.
The degree-15 kernel check alongside AlgStarSection used 3651164 KiB
for 71697 products. Degree 16 needs 554185 products with integers four
times as wide. Sending this direct check to the cluster per the brief.
No local engineering or split. No GAP. Draft row in REGISTER.md.
The consuming theorem matches X271/INTERFACE.md. After the cluster pass,
ORCH can import QS.Proofs.AlgStarMixed in AlgStarTests and replace
Constraints.products_pending by Constraints.products there and in
its callers. No need to edit any frozen file.

Final scratch check with the degree-15 witness and full pure implication
passed using 4168380 KiB. The literal integer readback verified all 882
and 3811 coefficients exactly. See checks.txt and result.md. No local
run remains active.
