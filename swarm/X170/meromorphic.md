# Rigidity of rational circular isometries

**CLAIM, internal proof.** This strengthens the extrinsic part of [orbits.md](orbits.md). It concerns the geometry of a single torus. The first result does **not** require a field.

**Theorem 1.** Let an analytic immersed torus in Euclidean three-space have an isometric free circle action on its induced metric. Suppose every orbit is rational in $\zeta=e^{iu}$ in physical coordinates, with $u$ action time. Then the action is induced by an ambient rotation. No common degree bound, fixed poles, simple-pole or arithmetic assumptions are needed.

**Corollary 2.** In the irrational case of [orbits.md](orbits.md), one may replace finite generator spectrum by rational generator orbits with the following qualification. At every generic moving pole of $X(t,\cdot)$ in $\mathbb C^*$, its leading coefficient has fixed projective direction along the branch. Alternatively it suffices for the pole order of $|K|^2=X_u\cdot X_u$ there to be strictly smaller than twice the pole order of $X$. Either condition precludes the brief's nonrotational example. Section 5 explains the remaining obstruction to treating arbitrary rational orbits.

## 1. The rational family

Work in the action coordinate $u$ and a transverse parameter $t$ on a cover, with a skew period as in (1) of [orbits.md](orbits.md). For Theorem 1 use a unit-speed geodesic normal to the orbits as transverse curve. Its translates give coordinates everywhere with
$$
                   g=dt^2+f(t)^2du^2,\qquad f>0,\qquad
                   X(t+L,u)=X(t,u+\eta).
$$
Indeed the projected geodesic traverses the quotient circle in its arclength, stays orthogonal by the Killing integral and returns up to a constant group element. Equivalently one can remove a mixed term by translating $u$ by a function of $t$ and then rescale $t$. The action is analytic in these coordinates, as can also be seen from the geodesic equation and the Jacobi equation for a Killing field. For the corollary use magnetic time first. The embedding there is jointly analytic because one rational initial orbit is analytic on the unit circle and the magnetic flow is analytic.

Here are details justifying the use of generic poles. For each component, rational degree at most $D$ means there are polynomials $P,Q$ of degree at most $D$, not both zero, with $Q X_j=P$ on the unit circle. Test linear dependence of the $2D+2$ columns at all finite sets of points there. All maximal minors are analytic in $t$. For each $D$ either all minors vanish identically or the exceptional set is discrete. Thus rationality for every $t$ supplies a uniform $D$. A nonzero minor of maximal generic rank gives a kernel over the meromorphic functions in $t$, hence a rational representation over that field. Use lowest terms there. Except at isolated $t$, each distinct pole is analytic and has fixed integer order, by taking square-free parts first. Near a singular parameter the branches are meromorphic in a finite root of the local parameter. Indeed away from the center their continuation around a small punctured disk permutes finitely many roots. A finite cover removes this permutation, and polynomial root bounds give at most power growth there. Leading coefficients are meromorphic on the same covers. The period law repeats all these data up to rotation of the spectral circle. Joint analyticity on the real torus gives a **uniform open annulus** about that circle free of actual poles for real $t$, also at limits of generic parameters. All complex squares below are bilinear.

## 2. What a pole would have to do

Suppose a generic pole in $\mathbb C^*$ has local lift $u=r(t)$ and order $d\ge1$. It cannot be identically characteristic. In that case $r'=\pm i/f$ on an interval, and the equation continues the pole along the real axis, multiplying its modulus by a fixed nonunit factor on each turn. This contradicts the finite pole set modulo the period law. Here and below an expression continuing a pole branch stays a root of the reduced denominator by analytic continuation, hence is an actual pole at generic real parameters.

On an open noncharacteristic arc take complex analytic Fermi coordinates $x,y$ with $x$ signed normal distance and $y$ arclength along the pole curve. These are obtained locally by analytic geodesic flow and a choice of square root. The metric is $dx^2+j(x,y)^2dy^2$ with $j(0,y)=1$ by the Gauss lemma. Write
$$
                 X=U(y)x^{-d}+O(x^{1-d}).
$$
For the analytic continuation of a unit normal $N$, the identity
$$
                    N N^{\mathsf T}=I-X_x X_x^{\mathsf T}
                                      -j^{-2}X_y X_y^{\mathsf T}
$$
gives $N\sim\epsilon i(-d U)x^{-d-1}$ for $\epsilon=\pm1$. Write $a,b,c$ for the **coordinate** second form entries $h_{xx},h_{xy},h_{yy}$. From the $xx,xy$ Gauss formulas and $ac-b^2=j^2\mathcal K$, where $\mathcal K$ is Gauss curvature, we get
$$
 a=\epsilon i(d+1)x^{-1}+O(1),\qquad b=b_0+O(x),\qquad
 c=c_1 x+O(x^2).
$$
Boundedness of $b$ follows since $X_{xy}$ has pole order at most $d+1$. Now $X_{yy}$ has order at most $d$, so the coefficient of $x^{-d-1}$ in its Gauss formula forces $j_x(0,y)=0$. **The pole curve is a geodesic.** In particular the Killing integral $C=f^2 du/dy$ is constant and on the arc
$$
             r'=\frac{C}{f\sqrt{f^2-C^2}},\qquad
             \frac{dy}{dt}=\frac{f}{\sqrt{f^2-C^2}}.                 \tag{1}
$$
Signs depend on the arclength branch. Equivalently these equations follow by solving the two relations for unit speed and the Killing integral.

## 3. A geodesic carrying a recurrent pole

The only possible case of (1) is real $C$ with $C^2<\min f^2$. Here are the details, including potential escapes to the two ends of $\mathbb C^*$.

* For nonreal $C$, the right side for $r'$ is regular on the real axis and has imaginary part of fixed strict sign. In fact its square is $C^2/(f^2(f^2-C^2))$, nonreal if $C^2$ is nonreal and negative if $C$ is purely imaginary. The smooth choice of sign returns after each period since $f$ is positive real. As in the characteristic case the finite pole set rules this out.
* The metric cannot be flat everywhere. At a maximum of $|X|^2$ on the torus, the Hessian inequality makes the second form definite. Thus $f$ is nonconstant since $\mathcal K=-f''/f$. For real nonzero $C$, a zero of $f^2-C^2$ of order greater than two is impossible since $i r'$ is the logarithmic derivative of the meromorphic branch $e^{ir}$ on a finite cover. A double zero with $f^2>C^2$ on either side gives a nonzero purely imaginary logarithmic residue, equally impossible. A double zero with $f^2<C^2$ on either side would give $\operatorname{Im} r\to\pm\infty$. A simple zero allows a finite limit of $r$ and continuation with **either** sign of the square root on the next interval, by taking the two possible detours around it.
* If $f^2<C^2$ everywhere, the strict monotone drift contradiction applies. On a finite interval with $f^2<C^2$ between two double zeros, the imaginary part is strictly monotone with infinite endpoints, so the pole must cross the forbidden annulus. Between a double and a simple zero the two branches interchanged at the simple zero have the same finite limiting imaginary part there, separated from zero by the annulus. They tend to opposite infinities at the double zero, again impossible. This excludes all double zeros. If there are only simple zeros and some forbidden intervals $f^2<C^2$, continue over a full period repeatedly, choosing positive imaginary drift on each such interval and zero drift on the others. At simple endpoints the limiting value is the same for the two continuations. At a fixed generic base point the resulting moduli would give infinitely many values, a contradiction.

Crossings with other pole branches at regular points of (1) cause no difficulty. The solution of (1) continues analytically with its chosen sign, and still solves the denominator equation. These arguments leave only the real strictly subcritical case, including $C=0$. Then $r'$ is real periodic, the imaginary part of $r$ is constant, and after finitely many periods the path returns modulo the torus lattice. Indeed the translated pole positions recur in a finite set and the displacement per period is fixed.

## 4. The leading coefficient cannot return

On this path $y$ is real up to an additive constant, with sign fixed in (1). We may take real normal and tangent coefficients in $(t,u)$, since the path is a real geodesic translated by a constant imaginary displacement in the cyclic coordinate. The Fermi frames repeat after a multiple of the period. With $\mathcal K$ now evaluated along the path, $j=1-\mathcal K x^2/2+O(x^3)$. Comparing the next coefficients of the Gauss equations in §2 gives
$$
 U'=\epsilon i b_0 U,\qquad
 U''=-d(\mathcal K+\epsilon i c_1)U,\qquad
 \epsilon i(d+1)c_1-b_0^2=\mathcal K .                         \tag{2}
$$
Primes in (2) are $y$ derivatives. For instance $\Gamma^x_{yy}=-j j_x=\mathcal K x+O(x^2)$ accounts for the first term in $U''$. Choose a nontrivial scalar component $v$ of $U$. On an ordinary interval a root $w=v^{1/(d+1)}$ satisfies
$$
                   w''+\lambda\mathcal K w=0,\qquad
                   \lambda=1-\frac{1}{(d+1)^2}\in(0,1).         \tag{3}
$$
This follows by eliminating $b_0,c_1$ in (2). Along this regular analytic geodesic $v$ extends meromorphically through collisions, by taking the coefficient at the specified pole with the other parameters meromorphic. The linear equation (3) continues $w$ analytically, so $w^{d+1}=v$ continues too and there can be no actual blowup. Since $v$ returns, $w$ returns up to a constant root of unity, and so does $w'$.

The positive periodic function $h=\sqrt{f^2-C^2}$ satisfies $h''+\mathcal K h=0$ in arclength. In fact $dh/dy=f_t$ with the positive orientation in (1). Integrate over the return period. Boundary terms vanish and (3) gives
$$
       0=\int (|w'|^2-\lambda\mathcal K|w|^2)\,dy
        =(1-\lambda)\int |w'|^2\,dy
              +\lambda\int h^2 |(w/h)'|^2\,dy .
$$
Both terms would have to vanish, impossible for nonzero $w$ and nonconstant $f$. Thus there are **no** generic poles away from $0,\infty$. We have a finite Laurent family, so [orbits.md, §3](orbits.md) proves Theorem 1. The geometric argument is independent of any classification of isometric immersions.

## 5. When is the last metric coefficient invariant?

For Corollary 2 use (1), (2) and the notation of [orbits.md](orbits.md) in magnetic time. A generic pole $u=r_0(t)$ of $X$ in $\mathbb C^*$ cannot be static, since by the irrational twist a fixed pole would generate infinitely many. Generically $r_0'\ne0$. At order $d$ in $X$ it gives a pole of order $m=d+1$ in $T=X_t/b$, with null leading direction, and the same order in $W=X_u$. Choose horizontal axes so $p$ has order $m$. Thus $r=W^+/p$ and $\sigma=T_{\rm vert}/p$ are regular. Here $+$ denotes the horizontal component $x+i y$. Use $h=u-r_0(t)$ as local complex variable.

If $W^2$ has a pole, the first identity (2) there forces $\Delta$ to have a pole of order $k\ge1$. The second identity gives $\sigma_t=O(h^{m+k-1})$ since $p_t/p$ has only a simple pole. An additional exact identity is
$$
                        \Delta_t=b p\,\sigma_u-r p\,\sigma_t ,
$$
by $W_t=b T_u$. If the leading projective direction is fixed, $\sigma(0,t)$ in the local variable $h$ is constant. The estimate on $\sigma_t$ at fixed $u$ and $r_0'\ne0$ then give $\sigma-\sigma(0,t)=O(h^{m+k})$ by looking at the first nonconstant coefficient. The displayed identity is impossible since the left side has pole order $k+1$ and the right side is bounded. If the direction varies, $\sigma(0,t)$ varies because this ratio parametrizes the complex projective null conic in the chosen chart. Hence $\sigma_u$ at the pole is generically nonzero by differentiating along the branch. The displayed identity now requires $k+1=m$, so $W^2$ has order exactly $2d$. This proves the alternative in the statement.

At infinity, if $X$ is regular so is $W$. Otherwise the leading Laurent argument of [orbits.md, §2](orbits.md) applies, with one minor change. In the adapted axes the vertical component $z$ of $T$ may have negative degree at infinity or vanish. If $\deg z\le0$, then $W_{\rm vert}$ is bounded at infinity too, since any positive Laurent coefficient of the height independent of magnetic time is forbidden by irrational twist. This already bounds $\Delta$. If $\deg z>0$ the previous argument applies unchanged. Reality treats zero. Thus under either stated hypothesis the rational function $W^2$ is constant in $u$. Theorem 1 and the continuation step of [orbits.md, §4](orbits.md) finish the proof.

I do not know whether a moving pole with varying null direction and the full $2d$ pole in $W^2$ is possible on a QS torus. Intrinsic invariance is proved here only under the specified hypotheses.
