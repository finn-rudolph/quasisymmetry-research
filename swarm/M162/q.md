# Why q sees only (g, k): what was found (M162, item 2)

Setting: X89 §4-5. Chart $a=1$ at $q$, radial line $(t,c,d)=(1,C_0,D_0)/z$, rows 0, 3, 6 define the quadratic
algebra $x^2=s_0+s_1x$ over $\mathbb Q[\text{profiles}][[z,h]]$, every other row is $h(A_i+B_ix)$ on it, and
$F=N_1$, $N_i=\mathrm{Norm}(A_i+B_ix)=A_i^2+s_1A_iB_i-s_0B_i^2$, $D_{1j}=A_1B_j-A_jB_1$. All computations use the
X89 referee's own implementation (`swarm/X89/review/indep_face.py`, rows from X88's `raw.py`), on $(C_0,D_0)=(3,5)$,
with all profile constants symbolic unless stated. Everything below is **exact, internally checked** (CLAIM), and
says nothing about other lines.

Intrinsic and non-intrinsic quantities. A change $x\mapsto x+\epsilon$ of the algebra generator changes
$v_0,e_0,s_0,s_1,A_i$ but not $B_i,v_1,e_1$, the discriminant $s_1^2+4s_0$, $N_i$, $D_{1j}$. $N_i$ and $D_{1j}$
depend only on the residual ideal and the rows (up to a unit for $D$). The profile is read in its Taylor coefficients
$h_{ab}$ and $\hat w_{ab}$ ($\hat w=w/w_0$) at $(1,0)$; $g=h_{GG}-4$, $k=h_{GGG}$.

## 1. Answer to the brief's first question: not a coordinate change to a (g,k)-model (negative, exact)

Model profile: every constant zero except $\omega_F=4+g$, $\ell_{FG}=k/2$. Full profile: the referee's `rand`
($g=-5/3$, $k=-38/297$), same $g,k$. At the $k$-face (weights 4, 5):
- $N_{\rm full}=N_{\rm model}$ through weight 44 (both see only $g,k$ there).
- $D_{12,\rm full}-D_{12,\rm model}$ vanishes through weight 38 and at weight 39 equals
  $\frac{144\cdot21392100}{175}\,h_{FGG}\,h^3z^6$ (symbolic: `q/faces_k.txt`, weight 39).
- No coordinate change $z\mapsto z+\delta z$, $h\mapsto h+\delta h$ with units on $N$ and $D$ maps the model pair to
  the full pair through these weights. By hand: preserving $N$ through 44 forces $\delta z,\delta h$ at relative
  weights 1-3 to vanish and leaves at relative weight 4 only $z\cdot$(weighted Euler field), which changes $D$ at
  weight 39 by a multiple of $zD_{35}=c\,z h^3(q_1h^4+q_0kz^5)$. That has a $zh^7$ term; the difference has none.
  `q/model.py` (`q/model.txt`) confirms: $N_{\rm full}-N_{\rm model}=0$ at weights 40-44, $D_{12}$ differs first at 39 by
  $\frac{42213744}{49}h^3z^6$, and the first-order equivalence problem (6 unknowns: $\delta z\ni h,z^2$; $\delta h\ni z^2,zh$;
  units $1+\mu z$, $1+\nu z$) has no solution; the positive control ($D_{\rm model}(1+z)$) is solved.

So $h_{FGG}$ is a genuine modulus of the pair $(F,D_{12})$, four weights above $D_{12}$'s face. The faces are
profile-free beyond $(g,k)$ because the other coefficients enter **above** them, not because they act by a
coordinate change. At $k=0$ the situation is sharper (§3): other coefficients enter the minors **at** the face.

## 2. Where each coefficient enters (exact data)

**Norms.** $N_1,N_2,N_4,N_7$: at the $k$-face lowest weight 40, only $k$; through weight 44 only $g,k$
(weights 41, 43 vanish). At the $k=0$ face (2, 3): lowest weight 24, only $g$. (`q/enter.txt`,
`q/enter_kzero.txt`, `q/faces_k.txt`.)

**Minors at the $k$-face** (`q/linear_k1.txt`, `q/linear_k2.txt`, two $(g,k)$ points): first weight at which each
Taylor coefficient occurs.

| coefficient | order $n$ | radial depth $d$ | $D_{12}$ | $D_{14}$, $D_{17}$ | monomial |
|---|---|---|---|---|---|
| $h_{GGG}=k$ | 3 | 5 | 35 (face) | 35 | $z^5h^3$ |
| $h_{GG}=4+g$ | 2 | 3 | 37 | 37 | $z^3h^5$ |
| $h_{FGG}$ | 3 | 6 | 39 | 39 | $z^6h^3$ |
| $\hat w_{GGG}$ | 3 | 6 | 44 | 39 | $z^6h^3$ |
| $h_{FG}=h_F\omega_G$, $\hat w_{GG}$ | 2 | 4 | 41 | 41 | $z^4h^5$ |
| $h_F$, $\hat w_G=\omega_G$ | 1 | 2 | 43 | 43 | $z^2h^7$ |
| order 4 ($h_{GGGG}$, ...) | 4 | 7-9 | > 44 | > 44 | |

Empirical rule for $n\le3$: a coefficient $T$ of order $n$ and radial depth $d(T)$ ($3a+2b-1$ for $h_{ab}$, $3a+2b$ for
$\hat w_{ab}$) first enters the minors as $z^{d(T)}h^{9-2n}$. At weights $(w_z,w_h)$ this is weight
$w_zd(T)+w_h(9-2n)$: at (4, 5) only $h_{GGG}$ reaches 35; at (2, 3) exactly $h_{GG}$, $h_{FGG}$, $\hat w_{GGG}$ reach
21 ($h_{GGG}$ would be at 19 but $k=0$ there). The rule fails for order 4: $h_{GGGG}$ would sit at 33 at (4, 5), below
the face, but does not occur through 44. (Reading; the rule is not derived.)

**Affine response near the faces** (`q/linear.py`, control $h_F^2$ rejected): with $g,k$ fixed rational, every
coefficient of $N_1,D_{12},D_{14},D_{17}$ lies in the $\mathbb Q$-span of $1$ and the Taylor coefficients $h_{ab}$
($a+b\le4$), $\hat w_{ab}$ ($a+b\le3$): at the $k$-face through weight 44 (two points); at $k=0$ for $N_1$ through
27 and the minors through 22, not beyond (first nonlinear terms at weights 28 and 23, `q/linear_k0a.txt`). The pivot
algebra itself (discriminant, $B_1$) is nonlinear already near its own leading weights (e.g. $\omega_G^2$ alone at
$z^4h^4$). Reading: near the faces the residual quantities respond to the profile as first-order perturbation
theory in the functions $h$ and $w$, the constraint (D) between them playing no role; the nonlinear profile
dependence of the pivot algebra cancels in $N$ and $D$.

## 3. The k = 0 face: a two-dimensional nuisance, and why D_* needs three minors (exact)

At weights (2, 3), $k=0$, every minor's face (weight 21) is (`q/faces_kzero.txt`)
$$D_{1j}\big|_{21}=Q_j(z,h;g)+h\,z^6\,\varphi\,\big(\alpha_j\,h_{FGG}+\beta_j\,\hat w_{GGG}\big),\qquad
\varphi=343\,g\,z^3-210\,z^3-15212160\,h^2,$$
with $h_{FGG}=\ell_{FF}+h_F(\ell_{GG}+\omega_G^2)$, $\hat w_{GGG}=m_{GGG}+3\omega_G\ell_{GG}+\omega_G^3$, rational
$(\alpha_j,\beta_j)$ (e.g. $D_{12}$: $(-81/70,0)$; $D_{14}$: $(-9/7,-3/14)$; $D_{17}$: $(9/7,-3/14)$), and the
nuisance vectors span a plane (rank 2 over $\mathbb Q(g)$). So a $g$-only combination needs three minors, and
$D_*=20D_{12}-9D_{14}+9D_{17}$ is one: $20(-\tfrac{81}{70})-9(-\tfrac97)+9\cdot\tfrac97=0$ and
$-9(-\tfrac3{14})+9(-\tfrac3{14})=0$. The norms' faces see only $g$. Hence at $k=0$ "only $g$" holds for the norms
by computation and for $D_*$ by construction (projection off the plane spanned by $h_{FGG},\hat w_{GGG}$).

## 4. A symmetry that explains part of it: Z/3 on the radial line (proved; checked)

Every raw row is homogeneous for the dilation ($t:-2$; $c,d,a,u,v:1$; $\eta:2$; $\delta:3$; a constant: its
dilation weight, $h_{ab}:2-b$, $\hat w_{ab}:-b$). With X89's radial exponents $m$ (of $z$) and $n$ (of $h$) this gives,
on each row, $2m-3n+3(\deg_C+\deg_D+\deg_\delta)+\mathrm{dil}=\text{const}$. Hence $m+2\,\mathrm{dil}$ is constant
mod 3 on each row, and $z\mapsto\zeta z$, $c\mapsto\zeta^{2\,\mathrm{dil}(c)}c$ ($\zeta^3=1$) multiplies each of the
24 rows by a constant: an exact symmetry of X89's radial family on every line (`q/z3.py`, `q/z3.txt`: one class per
row). On a face of weight divisible by 3 at weights (2, 3), every $z$-power is divisible by 3, so a profile monomial
can occur only if its dilation weight is $\equiv0\pmod3$: $g$, $h_{FGG}$, $\hat w_{GGG}$, $h_{FFGG}$, $\hat w_{FF}$, ...
but not $h_F$, $\omega_G$, $\hat w_{GG}$, $h_{FG}$, $k$, $h_{GGGG}$. This removes all depth-2, -4, -5 coefficients from the
$k=0$ face at once; the depth bound removes the rest except those listed in §3.

## 5. The leading residual is rank one; where the factor phi comes from (exact)

On the two branches $x_\pm$ of the pivot algebra (they separate at weight 10 resp. 6: the discriminant has lowest
weight 20 resp. 12), $N_i=r_i^+r_i^-$ with $r_i^\pm=A_i+B_ix_\pm$, and
$D_{1j}=(r_1^+r_j^--r_1^-r_j^+)/(x_--x_+)$. The naive weight of $D_{1j}$ is $40-10=30$ resp. $24-6=18$; the actual
lowest weights are 35 resp. 21. So at leading order all residual rows are proportional on both branches.

At $k=0$ this is explicit (`q/branch.py`, `q/branch.txt`). Centre the algebra: $\tilde x=x-s_1/2$,
$\tilde x^2=\mathrm{disc}/4$, $A_i+B_ix=\tilde A_i+B_i\tilde x$ with $\tilde A_i=A_i+B_is_1/2$. Then for
$j=1,2,4,7$:
- $B_j|_6=\lambda_j\cdot\varphi$ (up to a fixed constant), with the same $\varphi=343gz^3-210z^3-15212160h^2$ as in §3;
- $\tilde A_j|_{12}=\lambda_j\cdot(\text{one quadratic form in }gz^3,z^3,h^2)$, $g$ only;
- $\tilde A_j|_{14}=\lambda_j\cdot z^4(\dots h_{FG}\dots\hat w_{GG}\dots)$, again proportional to $\lambda_j$ (ratio $-63/4$
  to the face in each row), so it cancels in every minor;
- $\tilde A_j|_{15}$ is row-dependent and carries $h_{FGG}z^6$ and $\hat w_{GGG}z^6$.
Since $D_{1j}=\tilde A_1B_j-\tilde A_jB_1$, its face is
$\tilde A_{\rm lead}(\lambda_1\delta B_j-\lambda_j\delta B_1)-B_{\rm lead}(\lambda_1\delta\tilde A_j-\lambda_j\delta\tilde A_1)$,
and the nuisance comes only through the second term: hence the common factor $\varphi\propto B_{\rm lead}$ in §3.
Summary: one leading residual element $\tilde A_{\rm lead}+B_{\rm lead}\tilde x$ (only $g$, resp. $k$), a
common correction two weights up (carrying $h_{FG},\hat w_{GG}$, invisible to the minors), and a row-dependent
correction three weights up (carrying $h_{FGG},\hat w_{GGG}$), which is what the minors see.

**Norms beyond the face** (`q/linear_k1_48.txt`, $k$-face through weight 48): $N_1$ first sees $h_{FG},\hat w_{GG}$
at 46 ($z^4h^6$) and $h_F,\hat w_G$ at 48 ($z^2h^8$), i.e. one power of $h$ after the minors; $h_{FGG},\hat w_{GGG}$
not through 48. $N_1$ stays affine in the Taylor coefficients through 48; the minors become nonlinear at 45.

## 6. What is still open

- A derivation of the entry rule $z^{d(T)}h^{9-2n(T)}$ (and of its failure at order 4) from the hierarchy. With it,
  "q sees only $(g,k)$" would become a weight count.
- Why the leading residual element depends only on $g$ (resp. $k$): its branch values are leading-order objects of
  the whole system, not of the first velocity layers alone, so (V) does not explain it directly.
- Nothing was tested at $p_u,p_v$ (item 3): item 2 produced no natural field.
