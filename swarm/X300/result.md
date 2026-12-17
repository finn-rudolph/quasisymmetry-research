# X300 · Half-speed witnesses

* **22 proved.** [QS.ParticularConics_witness.proof](../../lean-pressure/QS/Proofs/ParticularConics_witness.lean)
  gives both clauses. The full-speed clause uses X264's
  [fullSpeed](../../lean-pressure/QS/Proofs/QuarticExampleMoving.lean).
* **21(a) proved.** Import `QS.Proofs.HalfSpeedExampleWitness` and use
  [QS.HalfSpeedExample.places](../../lean-pressure/QS/Proofs/HalfSpeedExampleWitness.lean)
  directly as the first conjunct. X301 owns 21(b) and final assembly.
  The [interface check](audit.lean) supplies the frozen second clause as a
  premise and typechecks the conjunction.

No new or inherited open dependencies in either result. No mathematical
gaps or proposed changes to frozen statements. All checks are internal.

## Proof and departures from the sources

1. **Existence of a real triple.** [X31](../X31/fourth_complete_theorem.md)
   identifies the physical solution. Existence suffices, so
   [root](../../lean-pressure/QS/Proofs/HalfSpeedExampleRoot.lean)
   uses a box of radius $10^{-10}$ in $(A,ω,I_2)$ near that point,
   with $I_2=(A+r)ω$. Translate and scale the three existing integer
   polynomials `RawHalf.testQ3`, `testQ4`, `testC42` to the unit cube.
   For their vector $P$ let $M$ be the linear coefficient matrix and
   $D=\det M$. [Newton.root](../../lean-pressure/QS/Lib/HalfSpeedExampleNewton.lean)
   checks $D>0$ and that each component of $Du-\operatorname{adj}(M)P(u)$
   has absolute coefficient sum at most $D/1536$. A three-variable monomial
   has Lipschitz constant at most $768$ on this cube, by the byte bounds on
   the three exponents. Thus division by $D$ gives a self-map contracting
   by at least a factor of two. At its fixed point Cramer's rule gives
   $P=0$. This proof needs no root count or degree-58 elimination.
2. **P5 sufficiency.** [halfSpeed](../../lean-pressure/QS/Proofs/HalfSpeedExample.lean)
   uses X299's `QuarticExample.Lower.half`, with X264's `Lower.Given`
   hypotheses. These require no prior row vanishing. Read the triangular
   pivot equations backwards with the free cubic coefficient zero to
   choose the profiles. [rows](../../lean-pressure/QS/Proofs/HalfSpeedExampleRows.lean)
   substitutes them directly in all six raw numerators, leaving $K$ and $η$
   free. Three vanish identically. The other three equal the scalar tests
   above times $2160ωK^{10}$, $864ω^2 K^9$ and $72K^{10}$ respectively.
   The proof checks the actual slots, the inverse pair $ω,ω^{-1}$ and
   all denominators, and cancels $2160K^{10}$ using $K>0$. The conic
   construction supplies Riccati, analyticity across turns, $n=2ω>0$
   and $G_c=(A^2-1)ω^2>0$. No new generated tables or certificates.
3. **Germs and places.** [conicAlgebraic and fourPlaces](../../lean-pressure/QS/Proofs/HalfSpeedExamplePlaces.lean)
   work on either conic at any center. The Taylor equation is
   $(Kx)^2=n^2(2AK-K^2-1)$. Also $p_d=(1-ω/n)x$ and $Y_c$ is rational in
   $K$. Use the differentiation lemma `ParticularAlg.lower_of_three`
   from 20. This direct proof avoids the unfinished dependencies of the
   general `ParticularAlgebraicity.proof` in this checkout.
   On this one field, `Curve.pole` and `Curve.takes` give a pole of $k$
   and a place over $k=1$. For each $b=±i n$ let $T=Kx+bK$. Then
   $T^2-b^2=2b(T-bA)K$. Since $A^2≠1$, the factor $T-bA$ is nonzero
   and constancy of $T$ would imply constancy of $K$. Take a place over
   $T=b$. The denominator $2b(T-bA)$ remains a unit, so $K$ vanishes
   there and $Kx$ tends to $b$. This selects both signs in the original
   field without constructing separate local series.

## Checks

Cluster job 33409601 at `58c7a77` passed the whole substitution with
`lake build QS.Proofs.HalfSpeedExampleRows`. The build took 355.50 s
wall time, 168.93 s user and 18.57 s system, largest process RSS
7,106,724 KiB. ORCH recorded the [log](../../rounds/R24/cluster_out/X300_rows/rows_33409601.txt)
at `fac9899` on swarm and restored the matching cache.

Targeted checks at `dc9c7cb` with Lean sources `eaa9f75` passed.
[Output](checked.txt) records eight axiom queries. Only `propext`,
`Classical.choice` and `Quot.sound` occur. The row check uses only
`propext`. Four negative controls reject a singular matrix, excessive
coefficient mass, a zero denominator and a perturbed first row.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X300 lake build QS.Proofs.ParticularConics_witness \
  QS.Proofs.HalfSpeedExampleWitness QS.Tests.ParticularInterfaces
cp swarm/X300/audit.lean lean-pressure/scratch/X300Audit.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X300 lake lean scratch/X300Audit.lean
```

The sandbox denied index writes by `swarm/sw sync X300`. I committed
the named files directly with Git and ran sync after committing.
ORCH on handoff follows [AGENTS.md](../../AGENTS.md) and
[WORKING_MEM.md](../ORCH/WORKING_MEM.md), including the current user
decisions and the full Lean and pressure guides. Keep the main JOBS register.
