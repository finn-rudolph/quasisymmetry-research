# A nonzero simultaneous kernel for two nested analytic curves

**Result (CLAIM, written proof, internally checked).** For every integer $n\ge 10^{250}$ there are two strictly nested analytic Jordan curves in $R>0$ and a real solution $h$, analytic on a neighborhood of the closed outer disk, with $h(1,0)=1$ and
\[
 \mathcal L_n h=h_{RR}+R^{-1}h_R+h_{zz}-n^2R^{-2}h=0,\qquad
 W=Rh_R+n^2h=0\quad\text{on both curves}.
\]
Both curves and the defining solution are specified below by rational constants, convergent series and a unique scalar root on each ray. The large frequency makes the error estimates elementary. It is only a sufficient bound. In particular the proposed exclusion for **general** nested pairs is false. The outer boundary here is noncircular. This is a first-order result only.

## Mechanism

Write $p=n^2$, $\delta=1/p$, $x=p(1-R)$, $y=pz$, $Z=x+iy$, so $R=1-\delta x$. Use $h$ also for the scaled function. The equations become
\[
 \Delta h=\delta(h_x/R+h/R^2),\qquad
 W=(h-Rh_x)/\delta .
\]
Here and below $\Delta=\partial_x^2+\partial_y^2$. Differentiating gives
\[
 \Delta W=2(1-\delta)h/R^2-\delta(W_x/R+W/R^2).                 \tag{1}
\]
In particular, as $\delta\to0$ on a fixed scaled domain, the limiting equations are harmonicity of $h_0$, $h_0-h_{0,x}=0$ at the boundary, and a Dirichlet problem $\Delta W_0=2h_0$, $W_0=0$ at the boundary. In the even-in-$y$ class with $h_0(0)=1$, the maximum principle applied to $h_0-h_{0,x}$ gives $h_0=\Re e^Z$. The limit and the solvability for small positive $\delta$ are justified quantitatively below.

The recent construction of nested loops for biharmonic polynomials by [Gómez-Serrano, Koirala and Logunov](https://arxiv.org/abs/2605.18699) suggested looking for loops in this limit. Here the Laplacian of $W_0$ is already prescribed. The freedom we use is in the shape of the **outer** domain. We tune it to give $W_0$ a tiny negative minimum with a positive definite Hessian.

## Exact outer domain and the limiting inner oval

Let $F(t)=\sum_{j=1}^4 f_j t^j$, with $f_1=100$ and
~~~
f_2 = -12.0526531804871430377736356084749629017857059808226337549
f_3 =   0.606511224362343059703598634465709900032201054123633230569
f_4 =  -0.0122333171527661614776024329259991642416198582957982798107
~~~
These are terminating decimals. Set $Z=F(t)$ and take $|t|=1$ for the outer curve, mapped back by $(R,z)=(1-\delta x,\delta y)$. With $N(r)=\sum |f_j|r^j$, the following small rational checks are reproduced by [certify.py](certify.py), [output](certify.txt), **exact**.
\[
 N'(2)<160,\qquad N(2)<260,\qquad N(1/100)<2,\qquad N(100)<10^7 .
\]
Thus $\Re F'(t)>40$ on $|t|\le2$ and integration on straight segments gives univalence there. The image lies in $R>0$. A circle as outer image would make $F$ a Möbius map by the disk automorphism theorem. The polynomial is nonlinear, so this cannot occur.

Write $b_j=[t^j]e^{F(t)}$ and extend $f_j$ by zero outside $1,\ldots,4$. Define
\[
 S_0=\sum_{j=1}^4 f_j b_j,\qquad
 S_k=\sum_{j=1}^4(f_j b_{j+k}+b_j f_{j+k})\quad (k=1,2).
\]
By the same exact checks, using $j b_j=\sum_{\ell=1}^j\ell f_\ell b_{j-\ell}$, $b_0=1$,
\[
 0.99\cdot10^{-36}< S_0<1.01\cdot10^{-36},\qquad |S_1|, |S_2|<10^{-45}.       \tag{2}
\]
For a series in $t,s$ with $s=\bar t$, write $P$ for harmonic extension of its unit-circle trace. It sends $t^i s^j$ to $t^{i-j}$ if $i\ge j$ and $s^{j-i}$ otherwise. Since $\Delta\Re(\bar Z e^Z)=4\Re e^Z$ and conformal changes preserve harmonic functions,
\[
 2W_0\circ F=(I-P)\Re(F(s)e^{F(t)})
 =-S_0-S_1\Re t-S_2\Re t^2+10^4|t|^2+T(t,\bar t).             \tag{3}
\]
Terms of degree zero in $t$ or $s$ alone cancel in $I-P$ when applied to a pure monomial. In (3) the pure low powers displayed with negative signs are the projections of mixed terms. $T$ has total degree at least three.

For a series $u=\sum u_{ij}t^is^j$ set $\|u\|_r=\sum |u_{ij}|r^{i+j}$. At $r_0=1/100$ the norm of (3) is bounded by
$(N(r_0)+N(1/r_0))e^{N(r_0)}<10^8$, since $r_0^{|i-j|}\le r_0^{i-j}$ for $i$ from the exponential. Thus for $0<r=|t|\le2\cdot10^{-20}$,
\[
 |T|\le10^8(r/r_0)^3,\qquad |\partial_r T|\le 3\cdot10^8 r^2/r_0^3
\]
by $m(r/r_0)^{m-3}\le3$ for $m\ge3$. Consequently $2W_0\circ F$ is below $-6\cdot10^{-37}$ at $r=5\cdot10^{-21}$ and above $2\cdot10^{-36}$ at $r=2\cdot10^{-20}$. Its derivative in $r$ exceeds $9\cdot10^{-17}$ throughout that annulus.

**How to find such coefficients.** This paragraph is optional. Take $f_j=j!\alpha_j a^{2-j}$, $\alpha_1=1$, and let $a$ grow. For fixed $j$, $b_j/a^j\to1/j!$ by the recurrence. Hence $S_k/a^{2+k}\to\sum_{j=1}^4 \alpha_j j!/(j+k)!$, for $k=0,1,2$. These are polynomials in $1/a$ with polynomial dependence on the $\alpha$'s before taking the limit. At the limit, setting the three expressions to zero gives $(\alpha_2,\alpha_3,\alpha_4)=(-6,10,-5)$ with nonsingular coefficient matrix. The implicit function theorem permits tuning the three jets near zero for large $a$. Solving for $S_0/a^2=10^{-40}$, $S_1=S_2=0$ numerically gave the decimals used above for $a=100$. Only (2) and the norm bounds are used.

## Convergence with an explicit finite frequency

All norms without a subscript now use radius 2. Work in the Banach algebra of absolutely summable series with that norm, real coefficients and symmetry in $t,s$ when the function is real and even in $y$. Put
\[
 \|u\|_*=\|u\|+\|u_t\|+\|u_s\|,\quad
 X u=u_t/F'(t)+u_s/F'(s),\quad A=F'(t)F'(s),\quad x=(F(t)+F(s))/2.
\]
In these variables $X$ represents $\partial_x$, and $4\partial_t\partial_s$ represents $A\Delta$. We have $\|A\|<160^2$, $\|x\|<260$, $\|1/F'\|\le1/40$ by geometric series, $\|Xu\|\le\|u\|_*/40$, and $\|1/R\|<2$. The operator
\[
 B u=A(Xu/R+u/R^2)
\]
satisfies $\|Bu\|\le 2\cdot10^5\|u\|_*$. Write $D=4\partial_t\partial_s$. The Dirichlet inverse $E$ of $D$ with zero boundary data sends $t^is^j$ to
\[
 \frac{(I-P)t^{i+1}s^{j+1}}{4(i+1)(j+1)} .
\]
Thus $\|P\|\le1$ and $\|Eg\|_*\le 4\|g\|$. For the latter, before projection the ratio of the star norm to the input norm is $(1+(i+j+2)/2)/((i+1)(j+1))\le2$ and projection can at most double this estimate including the subtraction.

The reference map
\[
 u\longmapsto (Du,\ P(u-Xu),\ u(0))                             \tag{4}
\]
has an inverse $J$ with star norm bounded by $10^{240}$ times the sum norm of the three inputs $g,b,c$, with $b$ harmonic. Indeed let $v=Eg$ and write $u=v+q(t)+q(s)$. Split $b-P(v-Xv)=d(t)+d(s)$ with half the constant in each. Then
\[
 q(t)=e^{F(t)}\left(\frac{c-v(0)}2-\int_0^t F'(\tau)d(\tau)e^{-F(\tau)}\,d\tau\right).
\]
This is the unique solution since $q'=F'(q-d)$. The split is valid by symmetry and the harmonicity of the data. For unit sum norm, $\|v\|_*\le4$, $\|d\|\le6$, integration costs at most 2 and $\|e^{\pm F}\|\le e^{260}$. Therefore $\|q\|\le 3e^{260}+1920e^{520}$, $\|q'\|\le160(\|q\|+6)$, which give the stated bound. The formula constructs the inverse directly on these data, with all differentiations valid on $|t|<2$.

For $H=h\circ F$ solve the fixed point equation
\[
 H=H_0+\delta J(BH,-P(x XH),0),\qquad H_0=\Re e^{F(t)} .
\]
The linear correction has norm at most $10^{246}\delta$ on the star space. The geometric series therefore defines an analytic solution with $H(0)=1$, $D H=\delta BH$, $P(H-RXH)=0$. This is precisely the desired interior equation with zero outer trace of $W$. We have
\[
 \|H_0\|_*<10^{116},\quad \|H\|_*<2\cdot10^{116},\quad
 \|H-H_0\|_*<10^{363}\delta .
\]
Let $V=W\circ F$, $V_0=W_0\circ F$. Equation (1) gives
\[
 V=E(2(1-\delta)A H/R^2-\delta BV),\qquad V_0=E(2A H_0).
\]
The first equation defines a unique solution in the star space by contraction since $\delta\|EB\|\le 8\cdot10^5\delta$. It agrees with $(H-RXH)/\delta$ even if the latter is initially only known to have finite unstarred norm. Indeed the difference is analytic on the open radius-2 disk, hence has finite star norm at radius $3/2$. There $P,E$ and all the operator estimates above for $EB$ still hold by the same monomial bounds, and the difference has zero boundary values and solves the homogeneous fixed point equation. Equivalently, $u=EDu$ for any such zero-boundary series by monomial integration and projection.

In particular $\|V\|_*<10^{123}$, and $\|(1-\delta)/R^2-1\|<3000\delta$ by geometric series. Subtracting the two formulas yields
\[
 \|V-V_0\|_*<10^{371}\delta<10^{-100}
\]
for $n\ge10^{250}$. These bounds use $4\cdot 2\cdot160^2\cdot4\cdot 2\cdot10^{116}/(1-8\cdot10^5\delta)<10^{123}$ for the first estimate, and $4(2\cdot160^2(4\cdot10^{363}+3000\cdot10^{116})+2\cdot10^5\cdot10^{123})<10^{371}$ for the second.

The star norm controls values and radial derivatives at $|t|\le1$. Thus the strict signs and monotonicity from (3) persist. **Define the inner curve** by $t=r(\theta)e^{i\theta}$ with $r(\theta)$ the unique zero of $V$ in $[5\cdot10^{-21},2\cdot10^{-20}]$, followed by the same map to $(R,z)$ as for the outer circle in $t$. The analytic implicit function theorem makes this a regular, simple analytic oval strictly inside the outer domain. This completes the construction.

The two zero traces work for one real toroidal mode, e.g. the potential $h(R,z)\sin(n\phi)$. They give the first-order condition for both tori with their first-order displacements fixed by tangency. No conclusion about continuation to an exact branch follows from this construction.
