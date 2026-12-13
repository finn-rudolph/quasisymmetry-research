# Fast pole: chart, precision, first variations and the arclength lemma (M179)

Setting: X28's Theorem B with pressure and current, $\phi$-independent particular $\beta$ branch, $I_0=0$,
$B_0=\eta=1$, $\nu\ne0$. At a place of the compact normalization of the algebraic lower orbit where $\kappa$ has a pole,

$$t=1/\kappa,\quad x=-\sigma,\quad L=t\,\kappa'/(\nu\kappa),\quad z=(\tau-I_2)/\nu,\qquad x,z\ \text{bounded},\quad L(0)=J/(2\nu),\ J^2=-1 .$$

## 1. Weights and precision (exact; used by every computation here)

$D_s t=-\nu L$, so $D_s f(t)=\nu L\,\kappa\,Ef$ with $E=-t\,d/dt$. Give $\kappa$ weight 1 and $x,L,z$ weight 0. A function
$f=\kappa^w N(f)$ with $N(f)$ a power series has
$$N(D_sf)=\nu L\,(w\,N(f)+E\,N(f)) ,$$
and $E$ maps $t^m$ to $-m\,t^m$. In M23's jet coordinates the weights are $k_0=\kappa:1$, $k_1=\kappa':2$, $1/\kappa:-1$,
$P_j:j+1$, $T_j:j$, with $N(P_0)=\nu(L+tx)$ and $N(T_0)=\nu(z+t^2)$ ($P=\kappa'/\kappa-\nu\sigma$, $T=\tau-I_2+\nu/\kappa^2$).
Every row is a polynomial in these coordinates. If $W$ bounds the weight of its monomials, then
$t^WR=\sum t^{W-w(m)}c_m\prod N(\cdot)$ with $W-w(m)\ge0$. So $[t^j](t^WR)$ depends only on $X_i,L_i,Z_i$ with $i\le j$.
**Truncating all series at degree $D$ is exact through degree $D$. No order is lost under differentiation**, because
$E$ preserves degree and each derivative brings its own factor $\kappa$. The same holds in the signed coordinates
($R_j:j+1$, $F_j:j+2$, $s:0$).

The formal weights in M23 jets are Q2 4, C32 8, Q3 10, C43 13, C42 14 and Q4 16, and 8 for $R^3C_{32}^{\rm red}$ (signed jets).
X87's weights (Euler jets) are 4, 8, 9, 12, 13, 14, and 7 for $C_r$, 8 for $C_i$. On integer series with all jets symbolic, the extra leading
coefficients vanish identically (`build.py`, "low nonzero []"). For $C_r$ the weight-8 component vanishes as a polynomial in
*independent* Euler symbols $E^iL$, $x$ (`topweight.py`, `topweight.txt`). So the Euler weight of $C_r$ is at most 7 and $t^7C_r$ is
regular for arbitrary Puiseux data. $C_i$ has Euler weight exactly 8.

## 2. First variations, resonances, denominators (exact)

`variation.py` reads the coefficient of $X_d,L_d,Z_d$ in $[t^d](t^wR)$ off the exact series with all jets symbolic,
for $d=1,\dots,8$. The script asserts that the coefficient involves only $X_0,Z_0,J,\nu$. Each entry is a polynomial in $d$ of degree at most
the largest number of $E$'s on one factor: 2 for Q2 ($P_2,T_2$) and 3 for the signed rows ($R_3$; $F$ enters only as $F_0,F_1$).
`jetorders.py` checks these highest jet orders directly. Eight, or seven, values
therefore determine it. Results (`variation.txt`), all in agreement with X87:

| row | $X_d$ | $L_d$ | $Z_d$ |
|---|---|---|---|
| Ric | $-dJ/(2\nu)$ | 0 | 0 |
| $Q_2$ (weight 4) | 0 | $-J\nu(d-2)(d-1)/3$ | 0 |
| $C_r$ (weight 7) | 0 | $-Z_0(d-2)(d^2-8d+4)/(32\nu)$ | $-Jd(d-3)(d-2)/(128\nu^2)$ |
| $C_i$ (weight 8, new) | 0 | $J(d-1)(d-2)(d-6)/(128\nu^2)$ | 0 |

The speed resonances are $d=1,2$ (L free). The spin resonances are $d=2,3$ (Z free), together with $d=0$ ($Z_0$ free). At $d=2$ the linear part of $C_r$ vanishes entirely.
$Q_2$ at $t^0,t^1$ vanishes identically after Ric1. The two signed denominators $R=l+x\pm J(z+h)$ (equivalently $R$
and $q=F/R$) have $N(R)[t^0]=N(q)[t^0]=L_0=J/(2\nu)\ne0$. So both are units after multiplying by $t$, for both signs.

## 3. Integer series and the arclength formula

On the normalization, $t$ is a power of a uniformizer times a unit. $x,L,z$ are bounded, so they are Puiseux series in $t$.
Suppose some exponent is not an integer, and let $d>0$ be the smallest such exponent among $x,L,z$. In the regular
rows $t^0\,\mathrm{Ric}$, $t^4Q_2$, $t^7C_r$ (§1), a term at exponent $d$ is linear in the exponent-$d$ coefficients, with all other factors at
exponent 0. A product of two non-integer exponents is at least $2d>d$, and integer exponents only produce integers.
So the coefficient at $t^d$ is the first variation of §2. The matrix is triangular, with diagonal
$-dJ/(2\nu)$, $-J\nu(d-2)(d-1)/3$, $-Jd(d-3)(d-2)/(128\nu^2)$, all nonzero for nonintegral $d$. Hence
$X_d=L_d=Z_d=0$, a contradiction. The three functions are therefore Laurent (indeed power) series in integer powers of $t$, convergent by
algebraicity. All coordinates of the orbit ($\kappa$, $\sigma$, $\tau$ and their $D_s$-derivatives) lie in $\mathbb C((t))$,
because $D_s=\nu L\kappa E$ preserves integer series. So $t$ has valuation 1 at the place, which is unramified. Finally
$D_st=-\nu L$ is a unit, and $s-s_0=-\int dt/(\nu L)=2Jt+O(t^2)$, $\kappa=2J/(s-s_0)+O(1)$.

$C_r$ and $C_i$ are necessary because both signs $J_s=\pm i$ of the signed chart give identities. They arise from $C_{32}$ and $Q_2$ by
algebra over $\mathbb Q(J_s)$, multiplication by the unit $R^3$ and splitting by $J_s$. This is M179's reconstruction, `signed.py`, which
agrees with X87's exactly.

Status: complete argument; every computational input is exact and internally checked (M179). The only external input
is the setting itself (rows from M23's engine; X28's Theorem B).

## 4. The $t^2$ relation (exact)

After Ric1 and Ric2 only (no $Z_1$ is needed),
$$-\tfrac{6}{\nu^2}[t^2](t^4Q_2)=(8-4X^2)K-12b_{11}X+12b_{20}-4L_1^2-18L_1X+6\,\mathrm{pp}-12X^2-1,\qquad K=b_{02}-2b_{20}-\mathrm{pp}/2 .$$
