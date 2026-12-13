# Fast-pole system through normalized order 7: for subsequent elimination (M179)

**Exact source table:** X87's `swarm/X87/scratch/fast_7_4.json` (sha256 `c9035484...a1f`, regenerate with
`swarm/sw run X87 swarm/X87/fast_pole.py 7 --order 4`). M179 reproduced it from the equations by a second route
(`build.py`, `exact_all.txt`). Every entry of all eight rows, all three residual constraints and all 17 solved jets agree exactly over
$\mathbb Q$, with all profile constants symbolic. M179's own table is in its scratch (`exact_all.json`, sha256 `36a09acd...`).

## Variables and normalization

- Free jets: $X_0=x(0)$, $L_1$, $L_2$, $Z_0=z(0)$, $Z_2$, $Z_3$. The sign $J$ with $J^2=-1$, $L_0=J/(2\nu)$, and $\nu$ with
  $\nu\,\nu^{-1}=1$.
- Profiles: $b_{20},b_{11},b_{02},c_{30},c_{21},c_{12},c_{03},j_2,I_2,\mathrm{pp}$. The level-4 constants $e_{ij},I_4,\mathrm{pp}_2,j_4$ do not appear
  in the table through order 7.
- Coordinates for elimination: $K=b_{02}-2b_{20}-\mathrm{pp}/2$ replaces $b_{02}$, and $w=c_{21}-c_{03}$ replaces $c_{21}$.
- Row normalization: the entries are $[t^j](t^{w_R}R)$, $0\le j\le7$, with $w_R$ = Q2 4, C32 8, Q3 9, C42 13, C43 12, Q4 14,
  C32r 7 and C32i 8. These are the true (Euler) weights; see `lemma.md` §1.
- Jet substitutions (pivots with unit-monomial coefficients, in X87's order): Ric$_j\to X_j$ ($j\ge1$),
  $Q_{2,j}\to L_j$ ($j\ge3$), $C_{r,j}\to Z_j$ ($j=1$ and $j\ge4$). Failed pivots leave the residual constraints Q2_2,
  realC_2 and realC_3. Q2_1 vanishes identically.

## Reductions, in order (exact; `reduce7.py`, `reduce7.txt`, `final_system.py`, `system.json`)

| step | equation | use | pivot / guard |
|---|---|---|---|
| E1 | Q2_2 | $b_{20}=\tfrac13KX_0^2-\tfrac23K+X_0^2+\tfrac32X_0L_1+X_0b_{11}+\tfrac13L_1^2-\tfrac12\mathrm{pp}+\tfrac1{12}$ | $-2\nu^2$ (constant) |
| E2 | realC_2 | $c_{30}=C_{30}(\dots)$ (57 terms) | $-3J/(16\nu^2)$ (constant) |
| E3 | C43[6] | $\equiv\frac{\nu}{2}L_1$ mod E1, E2, so $L_1=0$ | none |
| E4 | realC_3 | linear in $w$ with coefficient $\tfrac38\nu^{-1}(X_0^2+1)$, giving $w=W(\dots)$ | $X_0^2\ne-1$ |
| E5 | C42[7] | $\Omega_7=0$; Q3[7] $=-\tfrac{20}{3}\nu\,\Omega_7$ and Q4[7] $=-4JX_0\,\Omega_7$ give nothing new | after E1–E4 |
| E6 | C43[7] | $\equiv\tfrac89J\nu\,\Omega_7-\tfrac15J\nu^2(1+2X_0^2)\cdot a_w$, so $1+2X_0^2=0$ | $a_w=\tfrac38\nu^{-1}(X_0^2+1)$ |

The guard locus $X_0=\pm J$ ($X_0^2=-1$) is **excluded at order 7**. There $L_1=0$, and realC_3 is linear in $Z_0$ with pivot
$\pm J\nu/4$. Then $C_{43}[7]\pm\tfrac29\nu^2C_{42}[7]=\mp\nu^3/20\ne0$.

At $X_0^2=-1/2$: $a_w=\tfrac3{16}\nu^{-1}$, $b_{20}=-\tfrac56K+X_0b_{11}-\tfrac12\mathrm{pp}-\tfrac5{12}$, and $\Omega_7$ is linear in $Z_0$
with coefficient $\nu^2(-\tfrac9{320}K+\tfrac{27}{320}X_0b_{11}-\tfrac{45}{512})$. The explicit polynomials are in
`system.json` and `final_system.txt`.

## Information content after lower constraints

- Orders 0 and 1: all entries vanish (after Ric1). Order 2: Q2_2 and realC_2. Every other order-2 entry lies in their ideal.
- Order 3: realC_3. Every other order-3 entry lies in the ideal.
- Orders 4 and 5: nothing new. Order 6: only C43[6] adds information, namely $L_1=0$.
- Order 7: two new equations, $\Omega_7$ (from C42, Q3 and Q4, which are proportional) and $1+2X_0^2$ (from C43).
- C32, C32r and C32i add nothing through order 7 beyond E1, E2 and E4 (pseudo-division, guard $X_0^2\ne-1$).
- The resonant jets $L_2,Z_2,Z_3$ drop out of every reduced equation through order 7.

## Order 8 (CLAIM: mod $2^{31}-1$ and mod $10^9+7$, each at an independent random point of the other profile constants; `reduce8.py`, `reduce8.txt`/`reduce8b.txt`, `keep8.txt`/`keep8b.txt`)

M179's table to order 8 was computed with $b_{20},b_{02},c_{30},c_{21},c_{03}$ symbolic, with orders 0–7 again identical to X87's. After E1–E6
(and E5 by pseudo-division in $Z_0$), C32[8] and C32i[8] vanish. C42[8], C43[8], Q3[8] and Q4[8] are each linear in $L_2$ and pairwise
proportional, so they give one equation, which fixes $L_2$ (guard: its coefficient, quadratic in $K$, is nonzero). $Z_2$ and $Z_3$ are still absent.

## Exceptional residues

- $X_0=0$: E4's pivot is a unit there ($3/(8\nu)$). E6 gives $1\ne0$, so this case is excluded at order 7. It is S6's quartic control
  (pilot): $C_{43}[7]=-J\nu^2/5$ there when $\Omega_7=0$, which is $-J/5$ at $\nu=1$, as the pilot found.
- $X_0^2=2$: the $K$ coefficient $8-4X_0^2$ of the quadratic vanishes. This is irrelevant for the constant $b_{20}$ pivot, and the case is excluded by E6.
- $X_0^2=-1$: excluded at order 7, as above.
- Surviving: $X_0^2=-1/2$, $L_1=0$, with E1, E2, E4 and E5. The free parameters are the sign of $X_0$, $Z_0$ (fixed by E5 when the guard
  $-\tfrac9{320}K+\tfrac{27}{320}X_0b_{11}-\tfrac{45}{512}\ne0$ holds), $L_2,Z_2,Z_3$, and the profiles
  $K,b_{11},c_{12},c_{03},j_2,I_2,\mathrm{pp},\nu$ and the level-4 constants.

## Reliability

All equations above are necessary on any such pole. Agreement with X87 holds **as polynomials** in the free variables after the
common jet substitutions. No residual constraint was used in the comparisons. The reductions E1–E6 hold **modulo the earlier
equations**, as stated. They were derived exactly over $\mathbb Q$ on X87's table (`reduce7.txt`) and on M179's own exact
table (`reduce7_own_exact.txt`; the two transcripts are byte-identical). They were also derived mod $p$ on an own table with
$b_{20},b_{02},c_{30},c_{21},c_{03}$ symbolic (`reduce7_own_modp.txt`).
