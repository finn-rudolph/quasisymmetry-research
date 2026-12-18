# X300 proof review

**ACCEPTED** at `eba69563f9f972eacb4ba0e701515d4de356e48d` for
`QS.HalfSpeedExample.places` (21a) and `QS.ParticularConics_witness.proof`
(22a and 22b). Both frozen witness hashes match the register. I found no
new or inherited holes in these results, mathematical gaps or statement changes.

## Checks

- **Contraction.** I independently expanded the translated tests
  $P=(Q_3,Q_4,C_{42})$ by the binomial theorem. Their linear part $M$
  has $D=\det M>0$. By Cramer's rule, for each component of
  $Du-\operatorname{adj}(M)P(u)$ I get $\lfloor D/\mathrm{mass}\rfloor$
  of 57,335,413, 20,862,877 and 23,187,222 respectively. All exceed 1536.
  Three exponent bytes bound each monomial by 1 with Lipschitz constant
  at most 768 on the closed unit cube. Division by $D$ gives a
  $1/2$-Lipschitz self-map. Invertibility gives a common zero and the
  box ensures $A>1$, $\omega>0$. For reuse, `Newton.entry` takes the
  first matching term. Collect like terms to recover the Jacobian.
  Soundness only requires the checked determinant and bounds.
- **Substitution.** I solved the chosen pivots over the rationals and
  independently expanded the original numerators with $K,\eta$ free.
  Q2, C32 and C43 vanish. Q3, Q4 and C42 give their respective tests
  times $2160\omega K^{10}$, $864\omega^2K^9$ and $72K^{10}$. I verified
  the slots, carry guards, $\omega\omega^{-1}=1$ and denominators.
  A failed expansion has scale zero, which cannot divide the positive
  common scale. `Lower.half` assumes no row vanishing. Cancelling
  $2160K^{10}$ with $K>0$ and adding Riccati gives P5 through the turns.
- **Witnesses.** 22a uses `QuarticExample.fullSpeed`, restricting degree
  four to three and using `n < 0`, `pp = 0`, `pp2 < 0`. 22b and 21a share
  the analytic example with $n=2\omega>0$ and $G_c>0$. The Taylor conic equation
  and `lower_of_three` give lower algebraicity at zero. In that same field,
  $k$ has a pole and takes 1. For $b=\pm i n$, $T=Kx+bK$ satisfies
  $T^2-b^2=2b(T-bA)K$. Since $A^2\ne1$ and $K=k^2$ moves, $T$ is nonconstant.
  At a place over $T=b$ the denominator tends to $2b^2(1-A)\ne0$, forcing
  $k\to0$ and $Kx\to b$. The two residues differ since $n\ne0$.

## Evidence and remaining work

I checked [the writer's build and axiom results](checked.txt) against
[the eight queries, four rejection controls and conjunction test](audit.lean).
The Lean sources match `eaa9f75` and the checks at `dc9c7cb`. Cluster log
`fac9899:rounds/R24/cluster_out/X300_rows/rows_33409601.txt` confirms
the unchanged row check at `58c7a77`. Only `propext` occurs for `rows`,
with only `Classical.choice` and `Quot.sound` additionally reported elsewhere.
No Lean rerun was needed.

The existing `QS.ParticularPlaces_witness.proof` stub awaits 21b and
assembly by X301. Import `QS.Proofs.HalfSpeedExampleWitness` for 21a.
ORCH runs the combined check before merge. On restart or compaction,
ORCH follows [AGENTS.md](../../AGENTS.md) and
[WORKING_MEM.md](../ORCH/WORKING_MEM.md), rereading the rules, both
full Lean guides and current user decisions. Carry this into every handoff.
