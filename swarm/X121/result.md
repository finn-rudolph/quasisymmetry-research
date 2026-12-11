# X121 proof lane

Two of the five assigned lemmas have kernel proofs. The stationary-slope argument completes `OneSlopeSurface`. The two W12 coefficient identities reduce `GermTypeIIFirst` to its canonical-change-of-parameter lemma. The other three assigned lemmas retain their original statements and admissions. I found no gap in the mathematical sources and propose no change to a frozen statement. This is an internal Lean check. Independent review is pending.

| Assigned lemma | Status and effect |
| --- | --- |
| `stationarySlope_chart_rows` | Proved for each stationary orientation. The specialization below supplies the coprime pair required by `OneSlopeSurface.proof`. |
| `typeII_canonical_row_coefficients` | Proved over every coefficient field in the original statement. The coefficients at −4 and −3 give exactly the speed and centre identities. |
| `scaledLogPole_rows` | Open. The existing reduction supplies a valuation-preserving scaled derivation. The proof still needs the weighted support and residue identities, the two trace-difference ranges, and the differentiated fourth-level row in the last range. This is the sole admission supporting `NoLogPoleTX.proof`. |
| `typeII_canonical_chart` | Open. Arclength and its leading balance are available. Constructing the new germ still requires excluding fractional exponents, transporting its derivation, and preserving the centre coefficient under reparametrization. This is the sole admission supporting `GermTypeIIFirst.proof`. |
| `algebraicCentre_positionPole` | Open. The stationary alternatives are now excluded by a proved theorem. The speed bound at the position pole, leading-row consequences for both residue-ratio cases, integration in the varying-ratio case, and transverse-layer exclusion still need proofs. This is the sole admission supporting `NoSurfaceAlgCentre.proof`. See X111's review §3.2 for the role of `EightRowsAreFour`. |

## Stationary specialization

Set $p=t/C$, with $C$ the nonzero stationary product, and let $r$ be $p$ times the other position. The positions are $1/p$ and $r/p$. The stationary velocity is $2A-4/p$. Write the free velocity as $Z/p$. Differentiate the stationary velocity relation in the original chart once to solve for η and twice to obtain the second-derivative constraint. Homogenize that constraint and the frozen R0 row in $p,r$ before specializing.

Both orientations give $2(Z-12)(Z-8)$ and $16C^2(Z-4)(Z^2+2Z-64)$ at $(t,Dt)=(0,4C)$. The universal quadratic degree bound and the common root in the function field are checked separately from this specialization. This computes directly from the frozen chart field, using the product rule on words, including inverse letters. It avoids importing a raw-row substitution certificate. The helper `StationaryRows.chart_rows` works once the stationary coordinates are supplied, without requiring a nonconstant $t$ or the hypothesis `k.dl ≠ 0`. See `lean/QS/Proofs/StationarySpecialization.lean` and commit `4b159e2`.

## Canonical W12 coefficients

Starting with $t=-p^2/4$, the $t,c,d$ field equations give constant terms $1/2,1/2,0,-1,-1$ for $pc,pd,pa,pu,pv$. The $u$ equation yields constant term zero for $p^2η$. The inverse-position letters follow by inversion of units. Each normalized letter therefore has a power series. Taking its first three coefficients suffices because the Euler derivative preserves degree.

With $W_1=[p]W$ and $x_0=[p^0]x$, the directly checked identities give $[p^{-4}]R1=-60W_1$ and, if $W_1=0$, $-[p^{-3}]R1/12=2x_0^2-h_F$. An affine combination of the six normalized field residuals replaces the source's explicit substitutions. The checker evaluates the actual frozen R1 word list in four consecutive pieces and verifies both the piece polynomials and the cofactor identity. Thus an incorrect generator output cannot certify a different row. Multiplication, power series inclusion, and coefficient extraction are proved in Lean. See `lean/QS/Proofs/TypeIICanonicalJets.lean` and commit `28a604e`.

The generator pins the SHA-256 of the frozen input. Its registration in `lean/STATEMENTS.md` gives the command and the reproduced output hash. To reproduce the literal lint, run the generator with `--lint-json lean/scratch/x121_type_ii_literals.json`, then run `SW_CORES=0-3 swarm/sw run X121 swarm/M173/review/lint64.py lean/scratch/x121_type_ii_literals.json`. The result is in `lint.txt`. All 99 distinct integer literals fit below $2^{64}$ in absolute value.

## Verification

`swarm/sw lean X121 lean/check.sh` passed on the proof commit. It checked 200 frozen hashes and audited 9,741 declarations. The axiom lists of both assigned lemmas contain only `propext`, `Classical.choice` and `Quot.sound`. The relevant audit lines and their exact remaining dependencies are in `check.txt`.

## Ideas left for the next lane

- For the scaled log pole, try clearing the rational weights in valuation comparisons before adjoining a ramified parameter. This still needs an exact argument for the residue identities.
- For the canonical chart, Mathlib's `PowerSeries.substInvOfIsUnit` and its two composition identities supply reversion for a series with zero constant and unit linear coefficient. The Laurent-field extension, derivation rule and integral-exponent argument remain open.
- For the algebraic centre, isolate the $Ds=O(s^2)$ estimate from C3 before connecting the existing conic certificates and transverse determinants.

I stopped at the context limit after the second proof. I did not begin formalizing these three routes.
