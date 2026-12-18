# X299 · Witnesses for 20 and 26

**Both witnesses proved at `b59fccc`.** Job 33527830 completed with exit
code 0. Both proof roots depend only on `propext`, `Classical.choice` and
`Quot.sound`. All 18 axiom queries, eight test modules and five arithmetic
controls passed.

- [20, ParticularAlgebraicity_witness](../../lean-pressure/QS/Proofs/ParticularAlgebraicity_witness.lean) **proved**.
  The full-speed clause reuses the example of 23. The half-speed clause
  gives a nonconstant trigonometric residual of the required sign.
- [26, CubicFirstExclusion_witness](../../lean-pressure/QS/Proofs/CubicFirstExclusion_witness.lean) **proved**.
  The helix reaches P6. The same half-speed example has an everywhere
  active cubic at P5. Replacing all four later pairs preserves P4.

There are no mathematical gaps, new or inherited open obligations, or
proposed statement changes. The two frozen witness hashes match the register.
The integration fix changes two handwritten application files and the lane
audit. It leaves all frozen files, imported calculations and the entire
dependency tree of `CubicExampleRows` unchanged.

## Regrouped application

At `a5e4a00` the X254 grouping replaced separate shape and column checks.
The arithmetic built, but the old half-speed application referred to
`x2`, `Three`, `Ready` and other removed names. Using the rigidity
theorem directly would require P5 at the point where both examples
still need to prove it.

At `b59fccc`, [`QuarticExample.Lower.terminals`](../../lean-pressure/QS/Proofs/QuarticExampleLower.lean)
represents degrees two through four for either speed using only regularity,
particularity through degree three and the conic. Both applications read the
same recurrence using their respective grouped checks. Degree four uses
scale five in both the jet and transfer. The two smaller degrees use one.
[`Lower.half`](../../lean-pressure/QS/Proofs/CubicExampleLower.lean) keeps
the exact type `Given d J 2 A w l₀ → RawHalf.Lower d J A w`.
Both [`CubicExample.target`](../../lean-pressure/QS/Proofs/CubicExampleMoving.lean)
and [X300’s P5 proof](../../lean-pressure/QS/Proofs/HalfSpeedExample.lean)
apply it unchanged. No other callers of `Lower.half` were found.

## Argument and reuse

20(a) uses X264’s full-speed conic with all pairs through four absent.
[Analyticity and zero Gc](../../lean-pressure/QS/Proofs/CubicExampleGeometry.lean)
follow from the conic form. The particular residual vanishes by the cubic
increment identity. 26(a) uses X264’s helix.

For 20(b) and 26(b), [`CubicExample.halfSpeed`](../../lean-pressure/QS/Proofs/CubicExample.lean)
realizes [X158 S](../X158/sharpness.md) with $c_{03}=0$. The profile
representation $t^r f(t^4)/d$ uses $t=n=2w$. The intermediate value theorem
and monomial bounds on $[4462,4463]/10000$ give a root with $A>1$,
$\mathrm{pp}>0$ and $b_C>0$. Root uniqueness and the derivation of the
eliminant are unnecessary. The only generated file for this lane is the
[84,940-byte input](../../lean-pressure/QS/Data/CubicExample.lean). The
root proof uses the defining polynomial and the guard profiles. The
substitution and realized field need the other profile coefficients.
No intermediate coefficient tables are retained.

The [substitution](../../lean-pressure/QS/Proofs/CubicExampleSubstitution.lean)
leaves $K=k^2$ and $\eta=-kDk/w$ free. Since intermediate powers of $t$
exceed the byte range of one CPoly slot, the
[arithmetic](../../lean-pressure/QS/Lib/CubicExampleArithmetic.lean)
groups by $K,\eta$ and the exponent of $t$ modulo four. It uses dense
integer polynomials in $t^4$, checks denominators and verifies divisibility.
For a fresh review the key links are `subst_ok`, `check_ok` and `target`.
The last cancels $2160K^{10}$ for five rows and $2160K^9$ for the last.

[`force_P5`](../../lean-pressure/QS/Proofs/CubicExampleTransport.lean)
uses 19’s increments for $(a_{31},b_{31})=b_C(-\eta,K-A)$. The changes
to $C_{42}$ and $C_{43}$ are $b_C(K-A)/5$ and $b_C\eta/5$.
The relations $Kp_D=w\eta$ and $\eta^2=2AK-K^2-1$ yield
$K\Delta Q_4=b_Cw(10K^2-12AK+2)/5$. Thus the particular residual equals
$a_{31}/5$. Its derivative is nonzero at the initial turn, and the circle
identity gives activity at every point.

[26(c)](../../lean-pressure/QS/Proofs/CubicExampleModes.lean) replaces all
four later pairs by unit oscillators. `column_eq` proves that removing a
degree $1\le j\le4$ leaves each column of degree $1\le m\le j$ unchanged,
using the shape and curl order estimates of 19. Neither that lemma nor
`lower_P4` needs regularity or vanishing of previous pairs.

## Targeted verification

The [application log](../../rounds/R24/cluster_out/X299_application/application_33527830.txt)
on `swarm` matches the copy relayed by ORCH. Job 33527830 attempt 0 ran
Lean 4.36.0 on `b59fccc3b2d17a37c44df6f8af1105ca8cc0877f` with two threads.
On the X254 cache from job 33459110, Lake confirmed the four transferred
modules were current with `lake build --no-build QS.Proofs.CubicExampleRows`.
The [build commands](NOTES.md#targeted-checks-on-the-cluster) and
[audit](audit.lean) cover the updated application and its consumers.

- `QS.ParticularAlgebraicity_witness.proof` and
  `QS.CubicFirstExclusion_witness.proof` passed unconditionally. The
  shared recurrence, both speed specializations and all eleven queried
  cubic lemmas passed. `CubicExample.inverse` and `CubicExample.rows` use
  only `propext`. The other queries use exactly the three permitted axioms.
- All eight interface and control modules built. The five kernel controls
  rejected a changed inverse equation, an unsupported variable, a zero
  denominator and incomplete division, and accepted exact division.
- The downstream builds of `QS.Proofs.ParticularPlaces_witness` (21)
  and `QS.Proofs.ParticularConics_witness` (22) passed with their two
  axiom checks. This covers the other use of `Lower.half` in X300.

The whole application job took 43 min 32 s on two cores. The batch peak
was 30,049,116 KiB against a reservation of 224 GiB. Each row below gives
the largest single process in that build, separate from the batch peak.

| Cached build | Wall s | User s | System s | Largest RSS KiB |
|---|---:|---:|---:|---:|
| `CubicExampleLower` | 72.88 | 4.97 | 4.00 | 1,356,052 |
| Cubic example, root and witnesses 20 and 26 | 2,086.54 | 2,034.49 | 15.13 | 15,259,748 |
| Eight test modules | 21.27 | 1.57 | 2.90 | 888,064 |
| Witnesses 21 and 22 | 174.63 | 166.60 | 13.95 | 7,105,688 |

ORCH should preserve attempt 0 for final verification and keep the main
JOBS register at integration. The pressure package and audit are unchanged
since the tested revision.

### Direct calculation and replay

The [earlier check](pending.txt) at `14c193a` used the six-row equality
as an explicit hypothesis. Job 33409625 reached its four-hour limit.
[Job 33436240](../../rounds/R24/cluster_out/X299_witnesses/witnesses_33436240.txt)
attempt 1 ran `lake build QS.Proofs.CubicExampleRows` at `a5e4a00`.
It passed in 29,084.59 s before the stale application failed in the
following build. The direct calculation used 28,858.18 s user and
85.25 s system CPU with a largest process RSS of 49,516,860 KiB
(47.2 GiB). The full batch including the subsequent builds peaked at
110 GB against a 160 GiB reservation according to the main JOBS log.
ORCH stopped the superseded job and retained the successful cache.

At `b59fccc` these commands passed. The first reproduced the [registered
digest](REGISTER.md). The second matched [the internal replay](replay.txt)
byte for byte, using ordinary division in $\mathbb Q[n]$ for all 70
corrected coefficients of 2,268 terms and rejecting the opposite sign
in $C_{43}$.

```sh
swarm/sw run X299 lean-pressure/gen/cubic_example.py
swarm/sw run X299 swarm/X299/replay.py
```

## Calculation index text for ORCH

The following Markdown uses paths relative to `lean-pressure/CALCULATIONS.md`.

```md
## 20 and 26. Witnesses with an active cubic

The [generator](gen/cubic_example.py) supplies only [profiles and a
polynomial](QS/Data/CubicExample.lean) in $n^4$ for the half-speed conic
with $n=2w$. To compare these inputs byte for byte run
`swarm/sw run X299 lean-pressure/gen/cubic_example.py`.
[The root bounds](QS/Proofs/CubicExampleRoot.lean) give positive frequency,
pressure slope and cubic amplitude, with $A>1$.
[The grouped recurrence](QS/Proofs/QuarticExampleLower.lean) gives the
[six formulas](QS/Proofs/CubicExampleLower.lean) before P5 is imposed.
[Direct substitution](QS/Proofs/CubicExampleRows.lean) leaves $K,\eta$
free and includes [19’s cubic increments](QS/Proofs/CubicExampleTransport.lean).
[The moving example](QS/Proofs/CubicExample.lean) has nonconstant
particular residual $a_{31}/5$. [Changing the four late pairs](QS/Proofs/CubicExampleModes.lean)
preserves P4. The other witnesses reuse the full-speed conic and helix of 23.
```
