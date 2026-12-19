# Embedded axes arbitrarily close to all six P5 equations

**X312 • CLAIM, internally checked.** A quantitative test of [using closure in 30](math_cost_map.md#an-even-smaller-physical-test-using-spatial-closure). The [fixed-projection examples](shortrows.md) use positive pressure slope. Here the slope tends to **$-3$**, the quadratic wave amplitude tends to **$1/2$**, the axis is embedded, and one can prescribe **any one** of $Q_4,C_{42},C_{43}$ as the only failed row. The failure is smaller than every inverse power of the frequency ratio. The construction also gives smooth controls with pointwise force through degree three and exact force after averaging over each magnetic orbit.

This does not settle [b99627ae](../../knowledge/graph/b99627ae.md). The last nonzero row is essential to these examples. I use the correction of a meeting angle to a nearby rational angle, allowing a small change of the conic parameters. There is no estimate on the radius of the actual tube, which may shrink rapidly. The torsion grows in this sequence.

## 1. Angle and meeting derivatives

Use [the position formula](orbit.md#1-position-by-one-integration-of-the-positive-modes) at any meeting. In the $\theta$ variable write $X=\omega^2>0$, $A=\cosh(2\gamma)>1$, $\Delta=\sinh(2\gamma)>0$, $a=e^\gamma$, $b=e^{-\gamma}$. The one-harmonic frame $B$ has generator
$$
             c=(b\sin\theta/\omega,\ a\cos\theta/\omega,\ r).
$$
Here $r=\alpha/\omega$ is the constant torsion parameter, $B(0)=1$. On a neighborhood of the data choose a smooth unit fixed vector $e$ of the cell rotation $Q$, a smooth oriented angle $\Phi$ about it, and $z_0$ the mean of $e\cdot T$ on one cell. This is possible since [the one-cell test](jacobi.md#no-one-cell-frame-return-including-exceptional-ratios) gives $Q\ne1$, even at a half turn. The two extremal normals are always perpendicular to $e$. Thus the meeting equation is precisely $z_0=0$ by the two half-turns. In detail the half-cell displacement along $e$ equals the second half's, and the normal cross product is a nonzero multiple of $e$.

For a variation of the parameters the derivative of the angle is
$$
                    d\Phi=\int_0^\pi (B^\top e)\cdot dc\,d\theta.
$$
Indeed $Q$ is $B(\pi)$ times a fixed rotation and the $\theta$ derivative of $(dB)B^\top$ is the cross-product matrix of $B\,dc$. The component along $e$ of $(dQ)Q^\top$, identified with its rotation vector, is $d\Phi$ by differentiating the angle-axis expression. In particular $\Phi_r=\pi z_0$. At a meeting there is a further identity,
$$
 \boxed{\displaystyle
                  d\Phi=-\pi\eta\left(r\,d\log X+
                                \frac{1-r A}{A^2-1}\,dA\right).}     \tag{1}
$$
This is the differential in the ambient parameters at such a point. It also applies on any curve of meetings.

To verify it set $p=(a+b)/2,\ q=(a-b)/2$ in this note, so $p^2-q^2=1$. Put $U_l=\omega P_l/i$, $W_l^*=\omega W_l/i$ in terms of [the Fourier test](jacobi.md#1-the-geometric-test). The star here labels a rescaled component. These coefficients are real, by reflection about zero. Abbreviate $U_1=U,\ W_1^*=W$. The sine coefficient of $x$ and cosine coefficient of $y$ at index one, times $\omega$, are $-U-W,U-W$. At the meeting,
$$
 \begin{aligned}
 &(1+r)U=p z_2,\qquad(1-r)W=q z_2,\qquad L=q U+p W=-2X\eta,\\
 &q U-p W=-r L,\qquad
 \Delta(p U-q W)=(1-r A)L .
 \end{aligned}
$$
These equalities use no division by $1\pm r$. Thus the coefficients of $d\log X,d\gamma$ in $d\Phi$ are $-\pi(q U-p W)/(2X),\ \pi(p U-q W)/X$, proving (1) since $dA=2\Delta\,d\gamma$.

### A consequence for counting meetings

At fixed $A,r$, every zero of $z_0$ is simple in $X$, even if $r$ is an odd integer. In fact the positive-frequency system for nearby data, with $l$ odd positive and $m$ even positive, is
$$
 \begin{aligned}
 (l+r)U_l&=qz_{l-1}+pz_{l+1},\qquad (l-r)W_l^*=p z_{l-1}+q z_{l+1},\\
 2mX z_m&=p U_{m-1}+q U_{m+1}+q W^*_{m-1}+p W^*_{m+1}.
 \end{aligned}
$$
After moving the positive modes to the left the matrix is symmetric, with right side $qz_0,pz_0$ only in the first two equations at $l=1$. Differentiate in $X$ and pair with the original vector at the zero. Smooth parameter dependence and the smooth periodic extensions allow arbitrary summation by parts. The terms in the derivative of the vector cancel, leaving
$$
          L\,\partial_X z_0=\sum_{m>0}2m z_m^2>0.
$$
If every $z_m$ were zero, the normal equations would leave at most one resonant normal coefficient and the adjacent higher tangent equation would kill it. Thus the strict inequality holds. This statement concerns motion in $X$ with the other two parameters fixed. It does not assert transversality on the P5 loci.

One gets strict monotonicity on the meeting surface for $r\le0$. Differentiation in $r$ and the same pairing show
$$
            \left.\frac{\partial X}{\partial r}\right|_{A,\,z_0=0}
             =-\frac{\sum_{l>0}(U_l^2-(W_l^*)^2)}{\sum_{m>0}2m z_m^2}<0 .
$$
For $r\le0$ use $(l-r)^2\ge(l+r)^2$. The numerator is at least
$$
      \sum_{l>0}\frac{z_{l+1}^2-z_{l-1}^2}{(l-r)^2}
       =\sum_{m>0}z_m^2\left((m-1-r)^{-2}-(m+1-r)^{-2}\right)>0 ,
$$
since $z_0=0$. This proof includes resonances. Together with (1) and $\eta\ne0$, for $r<0$ it also gives a varying angle on each such fixed-$A$ arc. We will need arcs preserving one more disk test.

## 2. Two curves of meetings through each late P5 point

Specialize to $\omega=n>0$, $h=-r$, and use
$$
              d=h(A-1),\qquad t=hX,\qquad
              d_*=\tfrac4{27},\qquad t_*=\tfrac32 .
$$
Let $j$ be sufficiently large. At the singular P5 meeting of [the asymptotic calculation](meeting.md#3-the-singular-helix-end), write $h_j,d_j,t_j$ for the parameters and $\delta_j$ for the acute angle between the two normal lines. Thus $h_j=2j-4/3+O(j^{-1/2})$, $(d_j,t_j)\to(d_*,t_*)$ and
$$
        \log\delta_j=-\tfrac34 h_j \log h_j+O(h_j).
$$
See also [the leading constant](orbit.md#3-the-near-parallel-angle-including-its-constant). The following estimates are uniform near $d_*,t_*$.

First keep $d,t$ independent. With $A=1+d/h,\ X=t/h$ the very same Frenet rotation in [§3](meeting.md#3-the-singular-helix-end) gives
$$
 Z=-\frac{\pi}{2}\sin\left(\frac{\pi}{2}(h+1+1/(2t))\right)+O(h^{-1/2}),
 \qquad T(\theta)=e_3+O(h^{-1/2}).
$$
In fact the rate there is now $h+1+1/(2t)+O(h^{-1/2})$, and the small tilt and its derivative have the same bounds since $d,t$ range in compact positive intervals. The estimates hold in fixed small complex neighborhoods of $d,t$ and $|\Im h|\le1$ with $h$ large in real part. Use analytic roots and bilinear products. Thus the errors have these bounds also after one parameter derivative on slightly smaller sets. As before $Z$ is the half-cell displacement dotted with the cross product of its two extremal normals. Consequently the meeting condition is a smooth graph
$$
               h=2j-1-\frac1{2t}+O(j^{-1/2})
$$
with the same error in first derivatives with respect to $d,t$. This follows by the nonzero derivative in $h$ at the approximate roots, or by the implicit function theorem and the derivative bound on the error. The graph contains the specified P5 point.

On this graph put $f=F/h$, $g=D_1/h^2$. The [two P5 polynomials](../M185/brief/branches.py#L32) give
$$
          f=24dt^2-8+O(1/h),\qquad
          g=24t(2t-3)+O(1/h)
$$
in $C^1$ on this chart. The limiting Jacobian at the point has rows $(54,32/3),(0,72)$. Thus there are two arcs on the graph through the P5 point, each on a fixed small parameter interval for all sufficiently large $j$.

* On $f=0$ use $t$ as parameter. Then $d=1/(3t^2)+O(1/h)$ also in first derivative, and $g$ has derivative bounded away from zero.
* On $g=0$ use $d$ as parameter. Then $t=3/2+O(1/h)$ also in first derivative, and $f$ has derivative bounded away from zero.

In particular the unretained obstruction vanishes only at the P5 point in these small intervals.

## 3. Correction to an even repeat count

Write $\delta$ for the acute line angle along either arc. It is positive by the Fourier test. It tends uniformly to zero by the frame approximation, since the total half-cell phase tends to $\pi j$ modulo $2\pi$. From (1) and (2) of [the reconstruction note](orbit.md#1-position-by-one-integration-of-the-positive-modes),
$$
              |\eta|/\delta=(1+o(1))/\pi .
$$
Indeed the cell displacement magnitude tends to $\pi$, and the root mean square distance $R_*$ differs from $|\Gamma(0)|$ by at most $\pi$ by unit speed. As $|d\Phi|=2|d\delta|$ locally, apply (1). For a derivative indicated by a dot along either arc,
$$
 \frac1h\left(r\frac{\dot X}{X}+\frac{1-rA}{A^2-1}\dot A\right)
   =-\frac{\dot t}{t}+\frac{\dot d}{2d}+O(1/h).
$$
The limit expression on $f=0$ is $-2/t$ and on $g=0$ is $1/(2d)$. It follows that $|\partial\log\delta|$ in the respective parameter is bounded above and below by positive constants times $h_j$, with fixed sign on the interval.

Choose
$$
            m_j=2\left(\left\lfloor\frac{\pi}{2\delta_j}\right\rfloor+2\right).
$$
Then $2<m_j-\pi/\delta_j\le4$. The logarithmic change to $\pi/m_j$ has magnitude comparable to $\delta_j$. By continuity and the derivative bounds each arc therefore has a point with $\delta=\pi/m_j$ at a parameter distance comparable to $\delta_j/h_j$ from the P5 point. This last assertion needs no uniform bound on higher derivatives of the angle. At the new points,
$$
 \begin{array}{c|cc}
     &F&D_1\\ \hline
   f=0&0& |D_1|\asymp h_j\delta_j\\
   g=0& |F|\asymp\delta_j&0
 \end{array}
$$
where comparisons in the nonzero entries are in magnitude. The even choice of $m_j$ makes $ng_{\rm ax}=m_j/2$ an integer, $g_{\rm ax}$ the arclength period divided by $2\pi$. Frame and position return follow from the half-turn construction.

**Embeddedness.** Use the axis of the cell rotation through the meeting point. In the $\theta$ scale the initial radius $|\Gamma(0)|$ tends to infinity. The radial vector has initial direction parallel to the first normal, and changes by at most $\pi$ in norm of the difference over one cell. The displacement, divided by its length, tends to $e_3$ and is perpendicular to the rotation axis. Since also $T=e_3+o(1)$ uniformly, the velocity around that axis has constant sign and magnitude $1+o(1)$ in the azimuthal unit direction. Thus the azimuth is strictly monotone and changes by $2\pi/m_j$ in absolute value per cell. It makes just one turn on the closing period. This proves embeddedness directly for these perturbed parameters.


## 4. Which equation fails and by how much?

Use [the matched lower data](shortrows.md#1-six-adjustable-constants), family 1, on each closed curve. In particular $j_2=0$ and $V_*=n(1-2Ar^2 X)/4$. The formulas there give
$$
     \mathrm{pp}\to-2t_*=-3,\qquad
     \Delta^2 V_*^2\to d_*t_*^3/2=1/4 .
$$
All P4 equations and the transport conditions hold. There is no cubic transport. The following three choices keep two more P5 equations exactly. The norms are suprema over a period in the normalization of 19. In these formulas $b=K\sigma=-\Delta\sin(2\theta)$, distinct from the semiaxis of §1.

| Retained obstruction | Quartic choice | Only nonzero last row | Norm comparable to |
|---|---|---|---|
| $F=0$ | [(1) of the row calculation](shortrows.md#1-six-adjustable-constants) | $C_{42}=nD_1/(15A)$ | $\sqrt{h_j}\,\delta_j$ |
| $F=0$ | [X164's six solves](../X164/controls.md#the-two-tests-on-one-conic) | $C_{43}=nbD_1/(60A^2)$ | $\delta_j$ |
| $D_1=0$ | Same as first line | $Q_4=n^2(2AKXr^2-5K+4Xr^2)F/(10AK^2)$ | $\delta_j$ |

The second choice follows also by adjusting the even block in [the response matrix](shortrows.md#1-six-adjustable-constants) to move the compatibility from $c_0$ to $d_b$. The coefficient of $F$ in the last line tends uniformly to $3t_*^2/5>0$. For any fixed derivative order in arclength the rows still go to zero faster than any power of $1/h_j$, since $D=n\,d/d\theta$ and $K$ stays uniformly positive. The estimates are in terms of **$h_j$**. In the actual number of cells these scales are comparable to $1/m_j$ up to the displayed power of $h_j$.

## 5. Smooth controls

[The construction with averaged force](returnexample.md#5-stronger-controls-starting-from-either-embedded-p4-family) applies to each of the three choices. Here are details about the first error and the one extra flatness condition needed there.

Keep the prescribed strength and pressure coefficients, **including** the quartic strength and $\mathrm{pp2}$. The profile $\mathcal P T_*=\mathcal P^2\langle b_*^{-2}\rangle$ in that construction can be made nonflat through order three in $\psi$. If both the first and second coefficients vanish, vary the strength term $u^6$. This changes the coefficient of $\psi^3$ of the mean by $-2\cdot 2^3\langle\cos^6\rangle=-5$ per unit coefficient, leaving $\mathcal P$ fixed through that order by its differential equation. The same proof of smooth radial straightening works with a third root, since the nonzero derivative is needed only after factoring off the finite power of $\psi$.

At the fourth displacement first take the pivot of [19](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations) with the genuine mean profile and zero cubic transport. The only remaining curl before division by five is
$$
             5\{Q_4 u^3/(3n)+C_{42}uv^2+C_{43}v^3\}.
$$
With $R=u\partial_v-v\partial_u$ put $\Delta\beta_3$ equal to **minus** $R^{-1}$ applied to this expression. The angular derivative is invertible on real homogeneous cubics. This choice fixes the curl and leaves all previous coefficients unchanged. In particular the uncorrected column at $u^2v$ was zero and its correction is also zero. After this, continue [the construction](returnexample.md#3-all-angular-jets-and-exact-volume) with higher angular terms. The tilt has zero mean since $\sigma=D\log k/n$. Even repeat counts give global magnetic labels. The resulting smooth divergence-free fields on embedded solids have exact common return for the normalized magnetic flow, exact orbit-averaged force balance and the prescribed angular Taylor data for strength and pairing to all orders.

The pointwise force covector error now begins with
$$
            [(\partial_l+nR)\Delta\beta_3]\,d\psi
$$
in degree four. Division by $S_*$ in the physical covector does not change this first term since $S_*(0)=1$. The coefficients of $\Delta\beta_3$ have period $\pi$ in $\theta=nl$. If the displayed term vanished, transport through a half turn would negate a homogeneous cubic, forcing $\Delta\beta_3=0$. Quantitatively, integrating along the transport for $\pi$ in the $\theta$ variable bounds the supremum of any such cubic by $\pi/2$ times that of its derivative under $\partial_\theta+R$. Thus in the respective lines of the table the first force error has coefficient norm comparable to $\delta_j,\ \delta_j/\sqrt{h_j},\ \delta_j$. For the upper bounds just differentiate the displayed rows, using fixed-dimensional norm equivalence for homogeneous polynomials and the bounded inverse of $R$. These are **jet estimates** in the stated disk coordinates. They give no error guarantee at a fixed positive radius as $j$ increases.

[angles.py](angles.py) checks the first-mode algebra in (1), the limiting sensitivities, slope, amplitude and cubic angular determinant. [Output](angles.txt). Reproduce with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/angles.py`. The geometry and estimates are written arguments pending review.

