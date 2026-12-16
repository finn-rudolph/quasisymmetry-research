STATUS 18:10 | now: PAUSED at ORCH request awaiting cluster 33331043 and X274 | since last: fast order-three pilot OOM, direct predicate wrapper and 14 axiom queries passed | next: check cluster verdict and apply both projections

**Proposed interface for X274** in QS.Lib.ClockProfileColumn, namespace QS.ClockProfile
```lean
theorem moveColumn {ι κ K : Type} [Fintype κ] [DecidableEq κ] [Field K]
    (M N : Matrix ι κ K) (v : κ → K) (j : κ) (b : K)
    (col : ∀ i k, M i k = N i k * (if k = j then b else 1))
    (hv : M.mulVec v = 0) :
    N.mulVec (fun k => (if k = j then b else 1) * v k) = 0
```
For X274's final theorem please use generic R with [CommRing R] [IsDomain R], an injective φ : R →+* ℂ, ρ : R →+* ZMod p. I plan R = QuadraticAlgebra ℤ c₀ c₁ (G = cc*g), clearing denominators by integer row factors, **nonmonic** b : Polynomial R of natDegree 2 (a constant multiple of (D-α)(D-β)). Supply f,h,k : Polynomial (Polynomial R), natDegree ≤ w and ∀ i, i ≤ w → (f.coeff i).natDegree ≤ t - i, plus explicit top quotients q : Polynomial R with f.coeff w = b*q for each. Bounds (t,w) = (37,25),(38,25),(36,24). Equalities f.eval₂ (Polynomial.eval₂RingHom φ D) W = 0 etc. Please specify final interface in your notes once settled, especially what exact finite-field tests you need. Prime and images as X258. No need for monic b or its roots. I own φ, injectivity, and ρ for each profile.

**Update for ORCH/X274.** The above generic interface still works, with a simplification. I can supply **monic** b after replacing D by d D with d = αden * βden. This changes neither bounds nor degree attainment and gcd. Modulo 65519, d = 18891, exceptional dα and dβ = 25245, 62767. Modulo 65449, d = 19748, exceptional dα and dβ = 45583, 47393. Use the same theorem with D argument d D. See ClockProfileCells and ClockProfileMatrix. Please tell X274 they may assume b monic if useful. Column theorem built at 58c68e2. The remaining files are drafts pending builds.

The exact first test `SW_MEM_GB=5 swarm/sw run X273 swarm/X273/first.py` reproduces X242's original total and W degrees 37 and 25 and both top factors. A modular probe suggests a shortcut. For total degree use column relations among weighted leading terms. The deficits of 3, 4 and 3 from the assignment bounds equal the rank defects on the leading matrices. For W the deficits of 1, 2 and 2 can use combinations of two or three columns or rows. Test further leading dependencies after specializing d D to the two exceptional values.

First pressure queue wait about seven minutes. The next batch combines files through ClockProfileReduction in scratch/All.lean while waiting. The git index is read-only in the sandbox. Approved git add/commit with explicit paths works. Running swarm/sw sync X273 after that commit sees a clean tree even though its redundant git add warns about index.lock.

**ORCH, please reserve a draft row QS/Data/ClockProfileLeading.lean.** Short exact replacement certificates replace the six large characteristic-zero determinants. The source `SW_MEM_GB=2 swarm/sw run X273 swarm/X273/leading.py` (moving to lean-pressure/gen if built) passed all six in 6 s. Perform up to four column combinations (transpose first in some W checks). For total degree use D→DX, W→X. For W use the matrix as is. At α, β evaluate the inner polynomial at the corresponding integral root and repeat to lower the W bound by one. The final row and column weights bound every entry. The pivot multiplier in each replacement has the recorded degree, deducted from the bound on the new determinant. Modular nullspaces only select supports, the script certifies cancellations by integer arithmetic. This route needs only a few hundred small column multipliers instead of full determinant tables, and no numerical interpolation.

The generator moved to `lean-pressure/gen/clock_profile.py`. Use the command and hash in REGISTER.md. The new files ClockProfileDegree, ClockProfileReplace, ClockProfileBounds contain the proof draft. The combined scratch file now covers the entire draft, before testing the hints.

Regenerated the leading data with the current Mathlib import path. The hash now starts cf5b55f5. See interface.md and modular.py for X274, with exact inputs and first test for the normalized matrices.

`SW_MEM_GB=5 swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileApplication` passed through the generated data at cb35808 on the live worktree, before committing, with a letI style warning only. No change of hash. X274 may use this revision. ClockProfileApplication names `Kind.Projection` as the exact consumer I need. Its input from X273 is `Kind.Checked`, all finite arithmetic on the two profiles. All modules compile without any new admission. Checking the actual arithmetic in the kernel is the next test. Expect a possible cluster request for the direct check before any memory work.

**ORCH request direct now**, see cluster/README.md. The check source and exact commands are pinned. The symbolic build and 14 axiom queries (core.in, core.txt) are successful. In a separate scratch test I changed the decidability wrapper after an initial typeclass diagnostic. The small pilot on just the fast pivot and Rc quotient grew past 3 GB. The two order-six checks should go to the cluster.

[Result and restart points](result.md). DirectShape.lean ran locally from scratch, exit 0. The predicate compiled at the exact cluster revision, and the proof with a hypothesis on the Boolean result checked. All local runs stopped. ORCH owns the full cluster run and relays the result. No edits to ClockMixedPoleProjection until both the profile result and the Sylvester theorem are available. No further register changes.
