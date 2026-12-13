# A regular combination and four Euler equations at a pole of the tilt

**Pilot CLAIM, internally checked.** Write $x=-n\sigma$, $p=D\log k+x$,
$Y=\tau-I_2+n/k^2$, $G=p^2+Y^2$. Use the reduced $Q,C,M,N$ in
[X152's free component jets](../../X152/full.py). The corresponding
oscillators are $(a_1,b_1),(c_2,d_2),(a_3,b_3),(c_3,d_3)$.
Use both phases of every pair. In the germ $G\ne0$ since $G=0$
would imply $p=Y=0$ by reality, hence $D^2k=n^2(k^{-3}-k)$ and
$(Dk)^2+n^2(k^2+k^{-2})$ constant, contrary to [X152 R](../../X152/theorem.md).

## Regularity test

Use [X159's tilt chart](../../X159/horizon.md) with
$c=1/x,\ m=1/k^2,\ y=k^2/G,\ u=cp,\ v=cY,\ \delta=cD,\ \lambda=c^2 Dx$.
Write $\alpha=DG/(2G)$, $\beta=(pDY-YDp)/G$,
$a=c\alpha,\ b=c\beta,\ s=c^2D\beta$. Here $\beta$ is the angular
rate. Use the two normalized pairs
$$
 (A,B)=c(a_1,b_1)/G,\qquad (F,H)=c^3(c_2,d_2)/G .
$$
Their $\delta$ equations have scalar parts $-2a-\lambda$ and
$-2a-3\lambda$ plus rotation at $nc$ and $2nc$. Relative to
[X153](../../X153/horizon.md), the increments in the field are
$$
\begin{aligned}
 \Delta\delta a={}&-(Au+ncB)/4,\\
 \Delta\delta s={}& yv(Au+ncB)/16+v(-3aA+ncB)/4
       +b(-uA+2ncB)/4\\
 &-cmn(21uA+13ncB)/8
    + c^2[A b_{11}^{\rm prof}/4+B(nI_2/4-b_{02}/4-\mathrm{pp}/8)]-H/2 .
\end{aligned}
$$
Here $b_{11}^{\rm prof}$ is the strength coefficient. The calculation
in [check.py](check.py) regenerates both increments using
[X152 rates](../../X152/rates.py). For the direct cubic one may keep
each $c^5/G$ times its transported pair, or just the term
$c^5(3c_3-a_3)/(5G)$ with its Laurent logarithmic derivative as
in [X159 I](../../X159/inverse.md).

Put $R=k^2 c^4 M/G$, $\Lambda=4u-4-2a-\lambda$. On the polar
flow this $R$ equals X159's normalization of the forced $Q_3$,
since all row reductions on $M$ add lower equations or derivatives.
In the displayed chart **both** $mcR$ and
$$
 S=\frac{c^5 N}{G}-\frac{2}{15}(\delta-\Lambda)R
                    -\frac{2}{5}n^2c^2 R
$$
are regular. The last multiple is useful. The first two terms together
are $c^6 E/G$, where
$$
 E=xN-\frac{2k^2}{15}\{x DM-[2x(p-x)+3Dx]M\}.
$$
The uncancelled $c/m$ terms with the above normalizations are exactly
$c^6/G$ times
$$
 \frac{2nk^2}{5}
 \left[a_1(x^2pY+x^2DY/2+2xpDY-xD^2Y)+2d_2 xp\right].
$$
For $E_2=E-2n^2 k^2M/5$ no such terms remain.

Here is the check including induced jets. Write
$D^i(p\pm jY)=x^i(p\pm jY)h_i^\pm$, $j^2=-1$.
Then $h_0^\pm=1$ and
$h_{i+1}^\pm=(\delta+a\pm jb+i\lambda)h_i^\pm$ are regular by
the **changed** field. The script works before expanding these
multipliers. In a signed monomial give $x$ weight one and each
$i$-jet weight $i+1$. On including the normalized oscillators and
external division by $G$, each remaining positive $G$ uses
$c^{-2}(u^2+v^2)$. For $G^{-1}$ take out an opposite pair when
possible, gaining $c^2$, or use $my$. For every negative power of
$m$ use $c^2/m=y(u^2+v^2)$. This succeeds on all 1,300 terms
of $mcR$ and all 5,263 terms of $S$ in [the transcript](check.txt).
No boundedness of the normalized oscillators or $y$ follows from
this polynomial test. Multiplying $R$ by $mc$ can lose information
on a section.

## Euler equations

Suppose $p,Y=o(x)$ over generic $k$ at $\xi=\infty$ and
$x\sim \rho B_*/k$, $\rho=\xi^\nu$, $B_*\ne0$ as given by
Riccati. Let $L\ge l$ be the two growth exponents of $p\pm jY$
in $\rho$. Use these hypotheses for this part only:
$$
 \gamma=L+l\ge0,\qquad d=1/\nu\le 2+l.
$$
In particular $0\le L<1$. Let $V=-k\partial_k$ and use $g,W,J$
from [X159 M](../../X159/moments.md). Thus for the two leading
coefficients $r_\pm$ at their respective orders, put
$\mathbf r=((r_++r_-)/2,(r_+-r_-)/(2j))$,
$g=r_+r_-$, $W=\det(\mathbf r,V\mathbf r)$,
$J=(Vr_+)(Vr_-)$. Define
$$
 \begin{gathered}
 P=\lim p/\rho^L,\quad T=\lim Y/\rho^L,\qquad
 A_0 k^2=\lim a_1 \rho^L/(\rho^\gamma x^2),\\
 I=i\,\mathrm{sgn}(w),\qquad A_* = A_0 k^2(P-In\,\mathbf1_{L=0}),\\
 U=\lim d_2/(\rho^\gamma x^3),\qquad
 B_5=\lim (3c_3-a_3)/(5\rho^\gamma x^5).
 \end{gathered}
$$
The constant $A_0$ is nonzero exactly at $d=2+l$ since the first
pair is real and active. Here $b_1/a_1\to-I$. Take $D_0$ equal
to the profile $2-4b_{20}+2b_{02}-\mathrm{pp}$ for $\gamma=0$,
zero otherwise. Four necessary equations are
$$
\begin{aligned}
 0={}&2V(2V+1)g+D_0k^2+2A_*,\\
 0={}&(V+2)(V+7/2)W+U/2+3 A_0 k^2 VT/4,\\
 0={}& A_0 V(V+1/2)T,\\
 0={}&2(V+5)(2V+7)(2V+13)J\\
     &+ V(V+2)(8V^3+68V^2+120V-91)g+15 B_5 .
\end{aligned}
$$

To see this, divide $Q,C,k^2M,E_2$ by $\rho^\gamma$ times
$x^2,x^3,x^5,x^6$ respectively. The quartic uses one extra $x$.
For the particular parts use [M's bilinear symbols](../../X159/moments.md#extracting-the-bilinear-rows),
which require only the signed growth bounds here. In $E_2$ their
limit is the last row of M minus $2(V+5)/15$ times its third
row, both without transport. Indeed $\delta$ induces $V$ on
residues and the derivative of the scaling gives the indicated shift.
The first pair in $C$ adds $-3 A_0 k^2 VT/4$ in the original
sign. Thus $U$ is finite and a constant times $k^3$. The quartic
addition at its higher scale is $-k^4 A_0 V(V+1/2)T/n$.
In $E_2$ the direct second pair then drops out and the first adds
$$
 H(V+2)A_*,\quad
 H(v)=11/6+41v/60-7v(v+1)/20-61v(v+1)(v+2)/180 .
$$
This bounds $B_5$, a constant times $k^5$. Substitute $A_*$ from
the first row and multiply by 15 to get the fourth equation.
The script verifies the polynomial identity and all oscillator
remainders. For jets of order $i$ use weight $i+L$. For the two
early pairs use $2+l$ and, after bounding the second pair by $C$,
$\gamma+3$. The excess after subtracting the displayed terms
is affine on each monomial and negative at $(L,l)=(0,0)$,
nonpositive at $(1,\pm1)$. This proves strict decrease at $L<1$.
For $Q,C$ the only second-pair term is $-d_2/2$ in $C$.

## Consequences at these orders

* If $d<2+l$, the argument of [M](../../X159/moments.md#comparing-powers-on-the-coefficient-curve)
  through $J=0$ applies directly. In fact its $J$ equation after
  subtraction is exactly our last one on using the first.
  Hence $g=C_0-D_0k^2/12$, one signed coefficient is constant,
  $U=B_5=0$. M's additional result on $(p-In)d_2$ needs a finer
  comparison here.
* At $d=2+l$, $T=T_0+T_1 k^{1/2}$. In fact $T_1=0$.
  If $L>l$ then $P=\pm jT$, and $T_1\ne0$ would give
  $g\sim g_* k^{5/2}$ at infinity by the first equation with
  $g_*\ne0$. The two signed coefficients would have degrees
  $1/2,2$ there, giving $J/g\to1$. The last equation first forces
  $B_5=0$, then at $V=-5/2$ its summed multiplier is $-135/4$,
  impossible. If $L=l$, then $g=P^2+T^2$, $W=PVT-TVP$.
  The bound on $U$ forbids a second pair since $2d>\gamma+3$.
  With $T_1\ne0$, the second row forces growth of $P$ at infinity
  at least two. The first row then forces $P\sim P_2 k^2$,
  $P_2=-A_0/56$. But $W\sim3P_2T_1 k^{5/2}/2$ in the second row
  requires $P_2=-A_0/2$.
* For $L>l$ with $\gamma\ge0$, even without a prior bound on $d$,
  the first pair dominates $Q$ alone if $d>2+l$ since $L>0$
  and $P\ne0$. Thus in this unequal case $d\le2+l$ is necessary.

These restrictions leave genuine leading solutions. For example,
$L=l>0$ with two constant nonzero signed coefficients, $d<2+l$
and later pairs absent passes all four equations. No lift is asserted.

Reproduce from the root with

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X163 -u swarm/X163/brief/check.py
