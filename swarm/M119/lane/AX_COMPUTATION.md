# The first possible obstruction and an exact example

For every real triple with $g_0s_0\ne0$, $J_8(h_0,g_0,s_0)$ is nonempty. At $(h_0,g_0,s_0)=(1,1,1)$ the first obstruction occurs at stage 10. More precisely,
$$
J_9(1,1,1)\ne\varnothing,\qquad J_{10}(1,1,1)=\varnothing.
$$
The stage-10 calculation excludes complex solutions as well. The parameter-uniform assertion in [STATEMENT.md](STATEMENT.md) remains open in this calculation.

## Reducing two determinant equations to Cauchy data

Write $h=h_0, g=g_0, s=s_0$, $c=[u,B]_z$, and $v=\operatorname{div}u$. From $u\chi=1$, $uF=uG=0$ one obtains
$$
[u,B]\chi=[u,B]F=0,\qquad [u,B]G=uH=T/W.
$$
Thus $[u,B]=cZ$, where $Z=(\nabla\chi\times\nabla F)/(\nabla\chi\times\nabla F)_z$. The denominator is $-2$ at the origin, and $Z\cdot\nabla G=-g$ there. Vanishing of $c$ through any degree is equivalent to vanishing of $T$ through that degree. Since $N$ is divergence-free, $v=-D/W^2$. Divergence of the bracket gives
$$
B\cdot\nabla v=-\operatorname{div}(cZ).
$$
If $c=O(|p|^{d+1})$, this equality determines all Taylor coefficients of $v$ through degree $d$ from those on $y=0$. Indeed $B_y(0)=1$, so in each successive homogeneous degree the equation determines the $y$-derivative. Consequently the two lists of conditions needed at each stage are the coefficients of $c$ and of $v|_{y=0}$. Both scalar functions are odd under $(y,z)\mapsto(-y,-z)$.

Let $q_k$ be the homogeneous degree-$k$ part of $\chi$, set $p=0$ for odd $k$ and $p=1$ for even $k$, and put $n=k-p$. Its harmonic Cauchy data are the coefficients $a_{kj}$ of $x^p y^jz^{n-j}$, $0\le j\le n$. All higher powers of $x$ follow recursively from $\partial_x^2 q_k=-\Delta_{yz}q_k$. The linear and quadratic terms are $y$ and $xy-hxz$. At degree 3 the axis conditions give $a_{33}=-1/3$ and $a_{32}=h-g/4$. In fact $G_y(0)=4+2\chi_{yyy}(0)$ and $G_z(0)=-4h+2\chi_{yyz}(0)$, and the prescribed values are $0,-g$.

For $k\ge4$, variation in $q_k$ first enters $u$ at degree $k-3$, where its contribution is
$$
\delta u=(0,0,2\partial_y^3q_k/g).
$$
This follows by solving $u\cdot(B,\nabla F,\nabla G)=(1,0,0)$ row by row. The three constant rows are $e_y^\mathsf{T}$, $2e_x^\mathsf{T}$, and $-g e_z^\mathsf{T}$. In degree $k-2$, $\delta G=2\partial_y^2 q_k$. At $k=4$, the coefficient $a_{43}$ changes $s(0)$ by $-6a_{43}/g$, so the prescribed strain fixes it. For $k\ge5$ the new terms in $c,v$ at degree $k-4$ are
$$
\delta c=-\frac2g\partial_y^4 q_k,\qquad
\delta v=\frac2g\partial_y^3\partial_z q_k.
$$
The $x^p$-rows of $c$ fix every $a_{kj}$ with $j\ge4$. The $x^pz^{n-4}$-row of $v|_{y=0}$ fixes $a_{k3}$. This leaves $a_{k0},a_{k1},a_{k2}$ free at each stage and gives an explicit recurrence for every remaining equation. At stages 5 and 6 these selected rows exhaust all the conditions.

## Nonemptiness through stage 8

There are three further equations at each of stages 7 and 8. The table gives the coordinates eliminated by those equations, in order, and their pivot coefficients multiplied by $g$. Set all other free Cauchy coordinates to zero, except for the indicated choice of $a_{31}$. At a stage a pivot equation is reduced by all earlier ones before extracting its leading term. In the lexicographic order of the code each listed leading monomial is the single coordinate displayed, so its coefficient suffices to solve that equation.

| Parameters | Stage 7 coordinates | Stage 7 scaled pivots | Stage 8 coordinates | Stage 8 scaled pivots |
|---|---|---|---|---|
| $h(2h+s)\ne0$ | $a_{51},a_{52},a_{62}$ | $192h,96h,-48(2h+s)$ | $a_{61},a_{50},a_{72}$ | $64h,320hs/(2h+s),320(2h+s)$ |
| $h=0, a_{31}=\tau$ | $a_{52},a_{41},a_{62}$ | $48gs+96s^2-672\tau-24,128\tau+4,-48s$ | $a_{50},a_{51},a_{72}$ | $-1920\tau-80,-512\tau-16,320s$ |
| $s=-2h, h\ne0$ | $a_{51},a_{52},a_{50}$ | $192h,96h,-960h$ | $a_{61},a_{62},a_{60}$ | $64h,32h,-320h$ |

In the middle row choose a real $\tau$ outside the finite set of roots of the displayed factors. This solves every equation through stage 8 in all three cases. Regenerate the table in exact rational-function arithmetic with Python 3 and Singular.

```bash
for family in regular zero-h resonant; do
  python3 alg_jets.py 8 --stage-eight "$family" | Singular -q
done
```

## The sharp stage at the sample triple

The calculation at $h=g=s=1$ retains all free Cauchy coordinates. The three pivot equations at stages 7 and 8 still have the leading monomials in the first row of the table. At each of stages 9 and 10 the recurrence produces eight equations. Three of them have new single-coordinate pivots. Reduction leaves five polynomial residuals in
$$
w=(a_{40},a_{41},a_{42},a_{30},a_{31}).
$$
All the eliminated equations have constant nonzero pivot coefficients at this triple. The implementation retains each pivot equation and uses polynomial division by it. The pivot leading monomials are distinct variables throughout, hence pairwise coprime and already a Gröbner basis for the pivot ideal. Additional nonlinear residuals are collected separately. Higher free coefficients absent from these equations can take arbitrary real values.

At stage 9 the five residuals have a common simple real zero near
$$
(-108.4240270101665,\ 53.2220184699672,\ 11.03198287829699,\ 3.355987594619102,\ -1.615667612534587).
$$
For verification [alg_real.py](alg_real.py) uses these decimals as rational starting data. It takes one exact Newton step and rounds to 25 decimal places to obtain a center $b$. For the residual map $P$ put $A=DP(b)^{-1}$, and let $r=10^{-12}$. Exact rational inequalities give $\|AP(b)\|_\infty<10^{-18}$ and a Lipschitz constant below $1/100$ for $w\mapsto w-AP(w)$ on $\|w-b\|_\infty\le r$. The latter bound uses
$$
r\max_i\sum_j |A_{ij}|\sum_{k,l}
 \sup_{\|w-b\|_\infty\le r}|\partial_k\partial_l P_j(w)|.
$$
The absolute value of each derivative monomial is bounded by substitution of $|b_i|+r$. The contraction theorem gives a real zero, and the nonzero pivots lift it to a stage-9 jet.

At stage 10 combine the five stage-9 residuals with the five new ones. In the weights $(4,3,2,2,1)$ on $w$, their degrees are $7,6,9,8,10,9,8,11,10,12$. Multiply each polynomial by every monomial that keeps the weighted degree at most 18. The resulting coefficient matrix has 1560 rows and 1461 columns, starting with the constant monomial. After clearing row denominators, [alg_linear.c](alg_linear.c) uses reduction modulo 32003 to select 1402 rows and columns. It solves the resulting square system over the rationals, then checks the linear combination against **all 1461 columns using integer arithmetic**. The resulting row is $(d,0,\ldots,0)$ for a nonzero 11433-bit integer $d$. This is a polynomial identity representing a nonzero constant in the residual ideal. Thus the ten equations have no common zero.

Stage 10 is also the first empty stage throughout some Euclidean neighborhood of $(1,1,1)$. At the certified stage-9 root, the contraction bound gives $\|I-A\,DP\|_\infty<1/100$, so $DP$ is invertible. The real implicit function theorem continues that root in all three parameters, and all the triangular pivots remain nonzero nearby. The stage-10 minor used in the [generic proof](AX_GENERIC_DUALS.md) is nonzero throughout a possibly smaller neighborhood.

To run both certificates, use Python 3, Singular, a C compiler and the FLINT development headers and library.

```bash
python3 alg_verify.py
```

The runner regenerates every equation from the Cauchy recurrence. As an independent check on a stage-8 polynomial, it reconstitutes $\chi$ in three spatial variables, verifies harmonicity, the normal form and parameters, and computes $T,D$ directly from the determinants in the statement. Both vanish through total degree 4. Temporary calculation files are created in the current directory and removed on exit.
