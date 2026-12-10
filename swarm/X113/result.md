# X113 · Regular places, R20 K4b

All four frozen conclusions have Lean derivations conditional on the named lemmas below. There are 18 distinct local `sorry` lemmas. The subwall and moving-wall proofs also use the frozen `EightRowsAreFour.proof`, which still has a `sorry` in this checkout. I found no mathematical GAP in the source arguments and propose no change to a frozen statement.

The full `swarm/sw lean X113 lean/check.sh` passed on proof commit `659a446`, including the frozen hashes, project build, and axiom audit. Its four statement-status lines list the dependencies below.

## RegularSlope

**Two of the three conclusions are proved outright.** `RegularChartPoint.x_bounded` gives `0 ≤ ν x` directly from the frozen field. At a putative pole of $x$, scaling the two quadrupoles by $4\beta t/x^2$ gives residues $1,-1$. The cleared velocity identity would then have residue 4 and also vanish. The equation for $Dx$ gives `0 ≤ ν (t*z)` when `dl ≠ 0`. Neither bound uses residue independence or a level-five row. The third conclusion, `0 ≤ ν t + 2 • ν z` at a varying centre, has three outstanding inputs.

| Named lemma | Missing calculation |
| --- | --- |
| `interior_mixed_face` | Transfer X78's normalized mixed sum from the frozen rows, clearing the speed denominator. Its numerator is an octic in the centre with leading coefficient 13230. |
| `singular_pivot_face` | Transfer the endpoint C₃ and trace faces on the vanishing speed pivot. The resulting quartic has leading coefficient 6265. |
| `endpoint_mixed_resultants` | Verify both mixed resultants on the unit pivot, their guards, and the gcd after reducing to $h=0,1$. The resulting power of $X$ divides $X^{20}$. |

The split by amplitude and pivot valuation and the contradictions with transcendence are proved. The exact source outputs for all three inputs are in [X78's face calculation](../X78/logarithmic_faces.txt).

## RegularBoundedCentre

**Proved except for six named row calculations.** `RegularChartPoint.bounded_velocity` proves the first C₃ congruence modulo $t\mathcal O$ from the frozen $D_u,D_v$ tables at arbitrary ramification. On the leading profile, Lean proves the cofactor of $S=c+d$ is a unit, hence $S\in t\mathcal O$. Writing $Y=c-d$, the two first transverse coefficients then force positive valuation of $Y$ and $h_F=\omega_G=0$. The last two order estimates give $\nu (Y)\ge 2\nu (t)$ and the contradiction $4\nu (t)\le 3\nu (t)$.

| Named lemma | Missing calculation |
| --- | --- |
| `bounded_leading_profile` | Derive the positive order of $S$ and all profile coefficients from the mixed cubic and leading radial rows, including the $h_F=0$ family. See [X75's leading-position argument](../X75/regular_position_prime.md) and [X78's profile outputs](../X78/regular_check.txt). |
| `bounded_mixed_cubic` | Lift the mixed cubic identity to the quotient by $t\mathcal O$, including ramified places. See [X78's division by $t$](../X78/regular_center.md). |
| `bounded_trace` | Lift the trace relation for $P=DY$ to the same quotient on the determined profile. See [X78's bounded rows](../X78/regular_center.md). |
| `bounded_transverse` | Verify the first coefficients of the radial combination and the mixed combination, after dividing each by $t$. See [the coefficient output](../X78/regular_check.txt). |
| `flat_radial_order` | Check the three-order radial/trace substitution and the error ideal in C₃ divided by $t$. See [the series output](../X78/regular_series.txt). |
| `flat_mixed_order` | On $Y,DY\in t^2\mathcal O$, verify the surviving coefficient $-32\beta ^3t^3$ modulo $t^4$. See [the mixed-row output](../X78/regular_series.txt). |

The [M152 regular pilot](../M152/cert/dreg_a5f03b8f_first.json) covers the first step. X106 explicitly excludes kind 10 over a residue field of transcendence degree one. A merge of D1 alone therefore cannot close this list. [X106 brief](../X106/BRIEF.md)

## RegularSubwall

**Proved except for three named local lemmas and `EightRowsAreFour.proof`.** Put $B=tz^2$, $P=Dz/z$, and $X=\bar x$. The residue derivation gives $DX=h_F-X^2$. From the displayed polar faces, Lean derives $(L-2X)(3L-4X)=0$, eliminates the second root using differentiated identities and $W_{31}$, and gives $D\bar P=\bar P(X-\bar P)$. The three radial faces then give M154's complete subwall profile for every $h_F$. Transcendence first gives a polynomial identity, so the coefficient comparisons cover all centre values.

| Named lemma | Missing calculation |
| --- | --- |
| `even_polar_remainder` | Show that the frozen field and rows imply the four generated even face values belong to $B s\mathcal O$, with $s=1/z$. This needs the polarized row identities and the support of their higher layers. See [M154's symbolic faces](../M154/lane/faces_hsym.txt) and [layer audit](../M154/review/layers_h.txt). |
| `other_polar_remainder` | After removing the common spin factor in $W_{11},W_{30}$, show their errors belong to $s\mathcal O$. The same lemma states the estimate for the remaining faces at unit amplitude. See [M154's raw parity audit](../M154/lane/parity_raw.txt) and [precision lemma](../M154/subwall.md). |
| `subwall_linear_forms` | Evaluate the three even rows to first order in $n=\ell -2x,Dn,B$ and show that their errors have valuation strictly greater than $\mu =\min(\nu (n),\nu (B))$. See [M154's symbolic first-order reductions](../M154/lane/subwall_first_h.txt) and [referee calculations](../M154/review/subwall_own2.txt). |

The proof uses $s=1/z$ in the original field, so $t=Bs^2$. Logarithmic regularity gives $\nu (Dn)\ge \nu (n)$, which simplifies the minimum. The rescaled $3\times 3$ determinant is exactly $-128x^3$. Lean uses its unit valuation to contradict the minimum.

## RegularWallMoving

**Proved except for six named local lemmas and `EightRowsAreFour.proof`.** The proof separates varying and differentially constant amplitude on the open chart, allowing an enlarged field of differential constants. At $B=1$, an explicit Bézout identity in just $W_{30},W_{31}$ after the $W_{11}$ pivot gives $(X^2-h)(9X^4-33hX^2+32h^2)=0$. Its leading coefficient excludes a transcendental centre. At $B=4$, Lean proves the determinant is a unit at the scaled centre and closes the contradiction from the nine linear equations.

| Named lemma | Missing calculation |
| --- | --- |
| `moving_amplitude_eliminants` | Connect the residue faces to both open chart factors and export the two derivative-resultant eliminations over the rational function field in $B$, including cleared denominators. [F transcript](../X83/F_Q.txt), [G transcript](../X83/G_Q.txt) |
| `constant_amplitude_gcd` | Verify the coefficient gcd $32B^2(B-4)(B-1)^2$ over the differential constants on the open chart. [Constant-amplitude transcript](../X83/constant_Q.txt) |
| `unit_amplitude_faces` | Obtain the stated two equations at $B=1$ from the raw mixed rows and the $W_{11}$ pivot. The subsequent Bézout calculation is already proved. [Unit-amplitude calculation](../X83/B1_Q.txt) |
| `four_amplitude_slope` | Verify the stable divisor $3L-4X$ after imposing the face derivatives at $B=4$. [Exceptional-amplitude calculation](../X83/B4_Q.txt) |
| `four_amplitude_profile` | Transfer and compare the thirteen faces on $3L=4X$, with the scaling restored for arbitrary $h_F\ne 0$. [Profile basis](../X83/exceptional.txt) |
| `wall_normal_rows` | Identify the nine linearized rows with the generated matrix, including the $a^2h_F=1$ normalization and the forcing column. Prove the error exceeds the cutoff. [First-order computation](../X83/wall_normal.py), [minor output](../X83/normal.txt) |

The wall proof uses $v=(B-4)/4$ and $T=2/z$ as the first-order coordinates of the $+2$ branch. The generator checks the unscaled determinant at $x=2$ equals $-4940587520/9$. Lean verifies the integral left-inverse identity for the scaled matrix at that point, giving a nonzero determinant polynomial. Transcendence transfers this to every scaled varying centre. Identifying the raw rows with that matrix is the content of `wall_normal_rows`.

## Reuse and unpursued work

`valuation_mulVec_gt_iff` applies to any finite square matrix over the valuation ring with unit determinant and any finite strict cutoff. Both determinant arguments use it. `ResidueIndep.val_aeval` and `ResidueIndep.transcendental_residue` transfer the frozen singleton independence condition to ordinary polynomial calculations. The two generated tables have replay commands and SHA-256 hashes in [the Lean register](../../lean/STATEMENTS.md).

The next subwall step is to expand the three integral radial face polynomials modulo the strict valuation cutoff and apply the two polar remainder estimates. The same face table may also supply the two $B=1$ equations. These routes remain unpursued at the context stop.
