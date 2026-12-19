# A periodic obstruction with only three transverse equations

**X312 • CLAIM, internally checked.** A smaller test of [13](../../lean-pressure/statements/TransverseKernelRigidity.md) on the real axis. The result is local **in the space of periodic data**. This differs from a theorem on a short arclength interval. The test exhibits a reason to look for nonlinear period arguments in place of algebraicity. It also exposes a genuine degeneracy of first variation, even around actual equilibria.

1. For every integer $n\ge2$ an analytic rotational filling with a strictly nested transverse rank-one primitive admits a nonconstant $n$th harmonic solving the **linearization of all six** required disk equations. Its position and frame return to first order. The constants of the filling can depend on $n$. The examples have nonzero pressure slope.
2. The second harmonic fails for each such variation. More generally, near **every** even circle datum of (1) below, **three** disk equations suffice for rigidity of periodic data. No spatial closure, extremum inequality, arclength analyticity or evenness of nearby data is needed. There is no assumption of a differentiable family of solutions. The proof uses a cubic obstruction for the three equations.
3. The same Cauchy construction realizes all the strict base jets used in the [mixed binormal test](mixedcircle.md) as analytic rotational fillings.

The large algebraicity proof still covers arbitrary amplitudes and the other base parameters. The exact checks here cost two eliminations of sizes 12 and 24 at the last step. The first-variation examples and their quadratic obstruction use much less.

## 1. Circle and signs

Use the disk conventions of [X157](../X157/disk.md), $K=k^2$, $X=-s$, $p=D\log k+X$, $Y=\tau-I+1/K$, $D=d/dl$ and $H_2=y^2/2$. Tilt gives
$$
      Y=\tfrac12\left(K(DX-X^2)+1/K\right).
$$
Capital $P,P_1$ denote pressure derivatives, and $a_H(0)=-2I-P$, $a_{HH}(0)=A_1$ for the pairing profile. Use the reference data
$$
 K=2,\qquad X=\tau=0,\qquad I=Y=1/4,\qquad
 L=2\pi/\sqrt 2 .                                             \tag{1}
$$
Here $L$ is the period. The limiting primitive is even in $y$, through the degrees used. It has cubic $exy^2/2$. The quartic and quintic coefficients $H_{ij}$ are ordinary coefficients of $x^iy^j$. At (1) the rows in order $20,30,32,40,42$ solve for $P,H_{22},A_1,H_{50},H_{14}$ with pivots $-2,1,1/2,40,6$ and $P=(e-2)/4$. Row 43 is zero. In the three-row assertion only the first three constant equations and the jets they use are required.

For a positive integer $n$, put $N=n^2$, $\lambda=i n\sqrt 2$. With $t$ a formal positive Fourier monomial, use
$$
       K=2(1+Bt+Ut^2+Wt^3),\qquad X=\lambda(Ct+St^2+Dt^3),
       \qquad t'=\lambda t .                                   \tag{2}
$$
Here the coefficient named $D$ in (2) is a scalar. Take conjugates for the corresponding negative coefficients. When testing the highest harmonics at a given order, the indices involved in (2) add without including a conjugate. Section 4 justifies the use of this calculation for arbitrary nearby periodic data.

Use the representative $Q,M,C_*$ of the three rows from [the metric recurrence](metric.md), in the normalization of the script, before division by constant factors. On arbitrary V jets, $Q=R_{20}$. The differences $R_{30}-M,R_{32}-C_*$ are explicit linear combinations of $D^2Q,DQ,Q$, listed and checked by multiplication in [the output](vperiod.txt). In particular no condition on $G=p^2+Y^2$ is needed for this change.

## 2. First harmonic and the six-row examples

The first coefficient of $Q$ is $cB-bC$ with
$$
         b=8N(e-N-2),\qquad c=-(7N+e-4)/2 .
$$
They never vanish simultaneously for $N\ge1$. Use $B=b,C=c$. Take rows $30,32,40,42,43$ at frequency $\lambda$, dividing the last by $\lambda$. With the base pivots of §1 these are five real linear equations in $H_{40},H_{04},H_{32},P_1$. Put $d=e-9N$, $f=e-N-2$. In the metric calculation the leading two minors of sizes two and four and the augmented determinant are
$$
       -9216N^2df,\qquad -589824N^4d^2f^2,\qquad
       -98304N^4 f Z(e,N).
$$
$Z$ is the degree-seven polynomial displayed in [the output](vcircle.txt). The embedded disk gives the same compatibility and solutions of the first two equations. At $d=0$ the first of those two equations has value $-4N(4N-1)(257N^2-146N+24)$. At $f=0$ the second gives $3N(N+2)(4N-1)$. Both are impossible for $N\ge1$.

For $N\ge4$, $-Z(-2N,N)$ and $Z(4-N,N)$ have only positive coefficients in $N-4$. Choose a real root in $(-2N,4-N)$. Thus $df\ne0$, $b\ne0$ and $P<0$. The solution gives
$$
 H_{40}=\frac{4N^3+3N^2 e-26N^2-2Ne^2+50Ne-92N+3e^3-26e^2+64e-48}
                   {96(e-9N)} .                              \tag{3}
$$
The numerator has positive derivative in $e$ for $e\le0$. Its value at $4-N$ is negative, as seen by writing the negative in powers of $N-4$. Hence $H_{40}>0$. Section 5 realizes these jets exactly.

Frame and position closure hold to first order. For example, in the unperturbed spatial coordinates the infinitesimal rotation of the Frenet frame has derivative $\delta\tau\,\mathbf T+\delta k\,\mathbf L$ with constant binormal $\mathbf L$ and first harmonic tangent $\mathbf T$. Its integral over a period is zero. The position variation is the integral of the cross product of this rotation with $\mathbf T$. Integrate by parts against a zero-mean primitive of $\mathbf T$, a radius vector. Its cross product with $\mathbf T$ is constant, and with $\mathbf L$ is a first harmonic. All the displacement solves for the transverse kernel are algebraic or differential at each $l$. A periodic harmonic therefore gives periodic coefficients.

## 3. Second and third harmonics

Use the first three rows only, solving the two first-harmonic equations after $Q$ for
$$
                H_{40}=u(N,e),\qquad H_{04}=v(N,e) .
$$
These are (3) and [the formula for $H_{04}$](vperiod.txt). At frequency $2\lambda$ the three equations are linear in $U,S$, with right side quadratic in $b,c$. The determinant of the two columns with the right side appended is
$$
           -\frac{3N^3}{4d^2 f}\,Y_*(e,N).
$$
$Y_*$ has degree nine in $e$ and total degree eleven. On the interval used for the six-row examples, write $e=(4-N-2Nt)/(1+t)$ with $t>0$. All 120 coefficients of $(1+t)^9Y_*$ in $t,N-4$ are strictly positive. This alone proves failure at order two for those examples. Even outside that interval $\operatorname{Res}_e(Z,Y_*)$ is nonzero at $N=1$ and has strictly negative coefficients in $N-2$. This gives the quadratic obstruction at any integral frequency when using the six rows. The order-two test agrees in the two row constructions.

For three rows alone one cannot use $Z$. Here are the exact additional checks of [vperiod.py](vperiod.py).

* **Separation.** The same pair $u,v$ cannot occur at two distinct positive square arguments $N,M$ with the same $e$. Clear the two divided differences $(u(N,e)-u(M,e))/(N-M)$ and similarly for $v$. The resultant in $e$ factors as
$$
 1296\prod_{j=N,M}(4j-1)^2(257j^2-146j+24)\ \cdot W_7(N,M)
$$
where $W_7$ is integral of total degree seven. Its possible residues on squares modulo 32 are $12,16,24,28$. All other factors are positive on the range in question. Reducing the **whole** resultant modulo 32 would lose this argument.
* **Second harmonic.** Denote the two by two minor on rows $20,30$ by $\Delta$. The resultant of $Y_*$ and the numerator of $\Delta$ has degree 51 in $N$. It is nonzero at 1 and 4 and its coefficients at $N=5+h$ have strict common sign. Thus on $Y_*=0$ solve for $U,S$ by these two rows. Write $U=u_2/\Delta,S=s_2/\Delta$.
* **Third harmonic.** The determinant of the two columns on $W,D$ with the right side appended has the form $a+b_1 U+c_1 S$, since $U,S$ enter at order two. After clearing $a\Delta+b_1u_2+c_1s_2$, with denominator $d^3f^2$, the numerator has degree 15 in $e$. Its resultant with $Y_*$ has degree 220 in $N$. Again use the two evaluations at 1 and 4 and the strict common sign in $N-5$. There is no compatible positive integer frequency.

These are certificates of nonvanishing. Their sizes count against this proposal as a uniform proof strategy. The advantage here is the low **disk** order.

## 4. Why the test gives local rigidity

Consider periodic solutions of just the first three equations whose constants, period and state
$$
      z=(K,X,p,Y,p',Y',p'')
$$
converge to a datum of §1, uniformly for the state after rescaling the period to $2\pi$. One can equivalently require convergence at the initial point by continuous dependence. Smooth coefficients suffice. In a neighborhood of the limit these states satisfy an autonomous first-order system. Indeed $Q$ solves for $Y''$ at pivot 2. Its derivative and $C_*$ solve for $Y''',p'''$ with the same first pivot and second pivot 1 at the limit. The leading parts are $8(pp''+YY'')$ and $4(Yp'''-pY''')$. The remaining derivatives follow by definition and tilt. This argument uses smooth ordinary differential equations only.

Suppose the states are nonconstant, and let $\epsilon$ be the uniform norm of $z-\bar z$, the deviation from the mean. Then every fixed positive-order derivative is $O(\epsilon)$. For the first derivative, the right side has zero mean along the solution, and differs from its value at $\bar z$ by $O(\epsilon)$. Iterate by differentiation. Passing to a subsequence, $(z-\bar z)/\epsilon$ converges in every fixed smooth norm to a nonzero, mean-zero periodic solution of the linearization at the circle. Equations for a nonzero Fourier index follow by Taylor expansion at the **current** mean and constants. Consequently even an arbitrarily slow drift in constants, period or mean contributes no first-order forcing at that index. The displayed equations for $p,Y$ recover every component from $K,X$.

By §3 there is a unique possible positive frequency $n$ for this limit. Its coefficients in $K/2,X/\lambda$ are a complex nonzero multiple of $(b,c)$. All other nonzero frequencies are in fact $O(\epsilon^2)$ jointly in every fixed smooth norm. To see the high-frequency estimate, write the rescaled state equation at the current mean, with constant Jacobian $J$ and a remainder $O(\epsilon^2)$ in every fixed smooth norm. For $|j|>2\|J\|$ invert $ij-J$ at cost at most $2/|j|$ and sum using two extra derivatives of the remainder. For each of the finitely many remaining indices different from $0,\pm n$, the first three equations have injective linearization in the two variables $K,X$ by separation. Take a nonzero minor. It stays nonzero at the current mean and constants, so Taylor expansion gives the same estimate, then use the state definitions.

At order two divide each fixed coefficient outside $0,\pm n$ by $\epsilon^2$. The forcing tends to zero except at $\pm 2n$, since it comes from products of the first harmonic and its conjugate. Injectivity gives convergence to zero at all the other indices. At $2n$ it gives exactly the second-order system in §3, up to the square of the nonzero complex factor. At $3n$ the quadratic terms now have size $O(\epsilon^3)$, and the same minor argument gives this bound for the unknown coefficient there. After division by $\epsilon^3$, the only possible products are $n+2n$ and $n+n+n$. Indeed $-n+4n$ has zero limit, and the product of two remainders outside $0,\pm n$ is $O(\epsilon^4)$ by the joint estimate. Dividing by the cube of the first amplitude gives precisely the inconsistent third-order system. Thus there are no such nonconstant solutions.

This proves isolation in the space of periodic data, allowing **all** nearby values of the constants in the three equations. In particular it works for nearby asymmetric data. It does not assert a global bound on a solution far from the reference circle.

## 5. Realizing the constant backgrounds

In cylindrical coordinates $\rho,\phi,z$ let $R=1/\sqrt w$ be the radius of a circle of squared curvature $w$. Set $Z=(\rho/R)e_\phi$ and prescribe
$$
 \begin{split}
 p_H&=P+P_1H,\qquad a=1+(-2I-P)H+A_1H^2/2,\\
 H_{\rho\rho}-H_\rho/\rho+H_{zz}
       &=-(\rho/R)^2p_H-a a_H,\\
 B&=(R/\rho)(H_z e_\rho+a e_\phi-H_\rho e_z).
 \end{split}                                                   \tag{4}
$$
This gives $\operatorname{div} B=0$, $B\times Z=\nabla H$ and $\operatorname{curl}B=-a_H B-p_H Z$, hence the required force. All data below are analytic. Either $z=0$ or $\rho=R$ is noncharacteristic, so analytic Cauchy existence applies. Reflection and uniqueness give evenness in $z$.

In each case the field at the critical point is $e_\phi$. Put $x=|B|-1$. At the point $x_\rho=-1/R$, $x_z=0$. Locally invert to $\rho(x,z)$ and put
$$
 y=-\int_0^z \frac{\rho(x,\zeta)}{R}(1+x)^2\rho_x(x,\zeta)\,d\zeta .
$$
Thus $y_z=R$ at the point, $y$ is odd, and the volume density in $(l,x,y)$ is $(1+x)^{-2}$ with $l=R\phi$. To fix the radial gauge add a function of $x,y$ to $l$. Its Euler derivative is the contraction of the disk covector with the Euler vector divided by $a$. The right side vanishes to order two and is odd in $y$, so the function obtained by radial integration has the same properties. The first columns are $-R e_\rho$ and $e_z/R$, with zero tilt. The gauge change vanishes on $y=0$. In particular the free binormal displacement coefficients there in case L all vanish. These are precisely the centered gauges of [12](../../lean-pressure/statements/RankOneDisk.md).

**Transverse V, $w=2$, $I=1/4$.** Take
$$
 H(\rho,0)=H_{40}(R/\rho-1)^4+H_{50}(R/\rho-1)^5,\qquad
 H_z(\rho,0)=0 .
$$
Use the solved profiles of §2. Equation (4) gives $H_{zz}(R,0)=1/2=R^2$, hence $H_{yy}=1$ in the disk. Along $z=0$ one has $x=R/\rho-1+O((\rho-R)^4)$, so the two prescribed pure coefficients are unchanged. The five nontrivial constant equations listed in §1 solve uniquely for $e,H_{22},H_{04},H_{32},H_{14}$ with pivots $1/2,1,6,1,6$ when $P,A_1,P_1,H_{40},H_{50}$ are fixed. Thus the actual jet is the one used in the test. Evenness and $H_{40}>0$ give a strict minimum. Completing the square in the nondegenerate variable and changing a single coordinate gives the local form $\tilde y^2+\tilde x^4$.

**Binormal L, $I=w/2$.** For the data of [the mixed test](mixedcircle.md), take $v=H_{04}>e^2/8$ and
$$
       H(R,z)=vR^4 z^4,\qquad
       H_\rho(R,z)=-eR z^2/2+\eta z^4 .
$$
Equation (4) gives $H_{\rho\rho}(R,0)=w$, hence $H_{xx}=1$. As $x(R,z)=O(z^4)$ and $y(R,z)=Rz+O(z^3)$, these data give the stated $v$ and cubic $exy^2/2$ in disk coordinates. Varying $\eta$ adds to the first changed jet of $H$ a homogeneous harmonic quintic, with coefficient $\delta\eta$ at $(\rho-R)z^4$. This follows by subtraction in (4), or successively solving for the normal derivatives. It changes $x$ only from degree five, since the gradient of $H$ vanishes at the point. Inversion and the area integral therefore change the coordinates only from degree five. Composition with a function of order two leaves the quintic difference equal to its transform under the linear map $(\rho-R,z)=(-Rx,y/R)$. In particular $H_{14}$ has pivot $-1/R^3$ on $\eta$. Choose it to give the prescribed $H_{14}$. The previous pivots of [mixedcircle.py](mixedcircle.py) identify $a_3,H_{40},H_{22}$, the $R_{42}$ pivot on $H_{32}$ is $6w$ and the remaining $Df_4$ pivot on $H_{50}$ is $-5$. Thus the entire required jet is realized. Completing the square in $x$ leaves a minimum with leading term $(v-e^2/8)y^4$, again strict.

In either case take the revolution of a sufficiently small open sublevel disk. The field stays nonvanishing. The local forms above give exactly the required compact nested regular levels shrinking to the core. Strength cannot be constant on any of their meridian circles since $x$ is a coordinate. Take $s=H$ and apply the two-angle construction in [the poloidal examples](poloidal.md#3-angles-and-zero-sets), with azimuthal generator $R Z$ and the corresponding constant change of normalization. This gives genuine angular fillings. The realization is of the **backgrounds**. It does not extend the harmonic perturbations to equilibria.

## Reproduction

Run from the root, separately.

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/vcircle.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/vperiod.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedcircle.py
~~~

[Six-row calculations](vcircle.py) and [output](vcircle.txt). [Three-row checks](vperiod.py) and [output](vperiod.txt). [Mixed output](mixedcircle.txt). Both transverse calculations share the earlier source ring and constants. All evidence is internal.
