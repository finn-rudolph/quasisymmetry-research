# Leading derivatives in every metric row

**X312 • CLAIM, internally checked.** These formulas concern [the metric recurrence](metric.md), including the choice to integrate $E_{11}$ first. They give a geometric explanation of the two leading polar combinations shared by 13, 20 and 27. They also show that those directions continue to alternate at the higher orders. They are formulas on free data for one representative of the equations. Adding multiples of differentiated lower rows can change them.

Use the sheared coordinates and notation of [the recurrence](metric.md#1-four-given-quantities). Write $Y=Y_0$ here, $p_j=D^jp,\ Y_j=D^jY$ and $Z_j=p_j-iY_j$. Differential order refers to the highest index $j$ of either of these jets. The source constants and transported pairs take no order. Derivatives of $K,\sigma$ use the first-order equations and the disk coefficients in §1 of the recurrence. The assertions use only the Taylor orders at which the indicated source data are supplied.

## Formula

Let $d\ge1,\ m=d+1$, and put $a_d=8(-1)^{d-1}/d!$. Write $\simeq_j$ for equality up to terms of order **strictly below** $j$. For $b\ne0$, the first coefficient after solving the second one is
$$
 c_0\simeq_{2d}
 \frac{a_d}{b}\left(\sum_{q=0}^{d-1}K^{-(d-1-q)}(2Y/b)^q\right)
                       (p p_{2d}+Y Y_{2d}).                  \tag{1}
$$
In **all** three cases, for $2\le j\le d$,
$$
 c_j\simeq_{2d-1}
 a_d {d\choose j} K^{j-d}
       \Re\!\left(i^{j-1}(p+iY)Z_{2d-1}\right).               \tag{2}
$$
In L ($b=0$) choose the constant of integration in $z$ as $K f_m u^d$, with $f_m$ the free variable of the metric calculation. Prescribe its derivative by $c_0=0$ and use this derivative at all later steps. Then (2) also holds for $j=1$, and
$$
 D f_m\simeq_{2d}\frac{2(-1)^{d-1}}{d!\,K^{d+1}}Y_{2d}.
                                                                  \tag{3}
$$
Here a free primitive value itself is treated as an extra coordinate of order zero. The first coefficient in (1) is in the sheared coordinates. For the definite case use (6) of [metric.md](metric.md#4-why-these-are-exactly-the-earlier-constraints) to change columns, including the normalization $1/(m+1)$.

For example, $b c_0/3$ at $d=1$ has top term $8(p p_2+Y Y_2)/3$. At $d=2$, $c_2/4$ has top term $Y p_3-pY_3$. In polar variables the pivots on $D\alpha,D^2\beta$ are therefore $8G/3,-G$, $G=p^2+Y^2$. No assumption about a pressure derivative or transported pair appears. At $d=3$ the next two columns already see **both** directions at index five. In general (1) can lose its leading term at $2KY/b=-1$ when $d$ is even. For all $d\ge3$ the last two columns still give a nonsingular pair at $G>0$. At degree five of the displacement the safe maximum index is eight in $p,Y$, hence nine derivatives of $k$ for this representative. This is a calculation of formal order, without a new claim about differentiability limits for the physical theorem.

## Derivation

Work at the axis in time-dependent orthonormal disk coordinates $(U,Z)=(u/k,kz)$, still of determinant one. The order-$d$ block is
$$
                    H_d=\begin{pmatrix}a&b_*\\ b_*&c\end{pmatrix}.
$$
The scalar $b_*$ here is an entry, and $b$ still denotes the transport coefficient. The velocity derivative $L$ in these coordinates has symmetric part $S$ and upper-right entry $L^1{}_2=-b/K$,
$$
 S=\begin{pmatrix}-p&-Y\\-Y&p\end{pmatrix},\quad
 \gamma_{[1]}=I_0(-Z,U),\quad B(0)=S-I_0J,\quad
 a_{\mathrm{acc}}(0)=(k,0,0).
$$
Here $a_{\mathrm{acc}}$ is the acceleration covector of [metric.md](metric.md#2-two-curvature-identities). The curvature equations are tensorial under this linear change. In particular $E_{11}=0$, $E_{12}|_{u=0}=0$, $E_{22}=0$ keep the same form with $k$ replacing the prefactor $K$ in (3) there. Write $D$ at fixed $U,Z$ on block coefficients.

### The traceless harmonic leading block

Inductively $H_d$ has order at most $2d-1$. In checking this temporarily leave the pure $U^d$ in $b_*$ free. The first three solves use at most two derivatives of the preceding block. All derivatives of the known sources here are bounded in order by one in $E$. Indeed $w$ involves at most $p,Y$, while $N,\gamma,V$ involve no positive-order jets and their derivatives first introduce $p,Y$. For L, after solving the free equation, the second derivative of an earlier free primitive of degree $d-1$ can contribute at most order $2d-1$ by (3).

At order $2d-1$ the determinant gives $c=-a$. For $d=1$, the first two equations use $-DS$ in $E^-$, so
$$
 a\simeq_1 2(p_1U+Y_1 Z)/k,\qquad
                   \partial_Z b_*\simeq_1-2p_1/k .
$$
For $d\ge2$ only $-D^2 H_{d-1}/2$ contributes at top order to $E^-$. Thus with a subscript $-$ for the preceding degree,
$$
 a_U\simeq_{2d-1}-D^2a_-/k,\qquad
 a_Z(0,Z)\simeq_{2d-1}-D^2 b_{*,-}(0,Z)/k,\qquad
 b_{*,Z}\simeq_{2d-1}-a_U .
$$
Integration immediately gives
$$
 \begin{aligned}
 P_d&=\frac{2(-1)^{d-1}}{d!\,k^d}Z_{2d-1}(U+iZ)^d,\\
 a&\simeq_{2d-1}\Re P_d,\qquad
 b_*\simeq_{2d-1}-\Im P_d+q_d U^d .                        \tag{4}
 \end{aligned}
$$
For L it is convenient to define $q_d$ **exactly** as the coefficient of $U^d$ in $b_*+\Im P_d$. For $b\ne0$ the same convention applies after the pivot. The next step bounds its order, closing the induction.

### The trace that saves one derivative

In $2F_2$ the high time derivative enters as $D A_d$ where $A_d=c_U-b_{*,Z}$. It vanishes at the very top index by (4). To compute the next term without another block expansion take the trace of the curvature equation, using
$$
 \mathrm{Ric}(W,W)
  =\operatorname{div}(\nabla_W W)-W(\operatorname{div} W)
                                      -\operatorname{tr}((\nabla W)^2).
                                                                  \tag{5}
$$
This follows by commuting the derivatives of $W$ and tracing. At degree $d-1$ the diagonal components of $E$ vanish by construction. Multiplying lower degrees by nonconstant inverse metric entries cannot reach index $2d-2$ for $d\ge2$. Indeed a lower $E$ has order at most $2d-3$ there. Thus the trace vanishes at the required index even though only one restriction of $E_{12}$ was used.

In the divergence terms the volume is known. In the first one the variation from $H_d$ is $-k(a_U+b_{*,Z})$, or $k A_d$ to the required order, since the non-leading trace $a+c$ in (1) of the recurrence depends on earlier blocks without derivatives. In the coefficient of $W$ in the raised acceleration the variation from $H_{d-1}$ has an extra disk factor $\gamma(0)=0$, so no $D H_{d-1}$ occurs in this divergence. The known part of the divergence has order at most one. The last term of (5) uses the leading change $D H_{d-1}/2$ in $B$ and pairs it twice with $S$. We obtain
$$
               k A_d\simeq_{2d-2} S:D H_{d-1},                 \tag{6}
$$
where the colon is the matrix inner product. At $d=1$ the same computation gives $k A_1=2G$ plus terms independent of $p,Y$. Indeed $\operatorname{div} W$ is zero on the axis, the linear part of $\mathcal L_W\gamma$ is skew, and $\operatorname{tr}((\nabla W)^2)=2G-2I_0^2-2k^2$ there. The determinant trace and the prescribed quadratic part of $N$ contribute only functions of $k,\sigma$ and the scalar sources.


### The final two components

Write $(r,s)=(\partial_U\Re P_d,\partial_Z\Re P_d)$. From (4) and (6),
$$
 D A_d\simeq_{2d-1}
       2(pr+Ys)-\frac{2Y}{k}D^2q_{d-1} U^{d-1},                \tag{7}
$$
where the last term is absent at $d=1$. At that first degree, differentiate the separate trace formula. At subsequent degrees use $D^2 P_{d-1}\simeq_{2d-1}-k\,\partial_U P_d$. In differentiating lower terms in (6), the only primitive requiring care is from degree $d-1$ in L. Its derivative has order $2d-2$ at most, below the desired $2d-1$. The possible pure term of degree $d$ does not enter $A_d$.

The derivatives of the harmonic part of the block have the following values in the order $a,b_*,c$,
$$
                     \partial_U=(r,s,-r),\qquad
                     \partial_Z=(s,-r,-s).
$$
They are completely symmetric as a three-index tensor. Substituting these into $2F_2$ in (2) of [metric.md](metric.md#2-two-curvature-identities) gives another $2(pr+Ys)$ from the two products with $C$. The terms from differentiating $w\cdot\partial$ are $2(pr+Ys)$, those from $L^\top H+HL$ are $-2(pr+Ys)$, and $w\cdot\partial A_d$ is lower. The result is independent of the skew part of $L$. The contribution from the pure term of (4) is $-dbq_d U^{d-1}/K$ by (5) there after rescaling. Hence
$$
 2F_2\simeq_{2d-1}4(pr+Ys)-
   \left(\frac{2Y}{k}D^2q_{d-1}+\frac{db}{K}q_d\right) U^{d-1}.
                                                               \tag{8}
$$
This first determines $q_d$ when $b\ne0$, without a higher derivative. In L the algebraic term in $q_d$ is absent.

For $2F_1$ at index $2d$ only $D(b_{*,U}-a_Z)$ contributes, giving $d Dq_d U^{d-1}$ by (4). In L this determines $Dq_d$ to have order **at most $2d-1$**. With $q_d=K k^d f_m+[U^d]\Im P_d$ this is (3). It also explains why $D^2q_{d-1}$ in (8) is lower in L. For $b\ne0$ take the $U^{d-1}$ coefficient in (8), using the pivot and $q_0=0$,
$$
 \frac{db}{K}q_d\simeq_{2d-1}
 \frac{8(-1)^{d-1}}{(d-1)!\, k^d}
                  (p p_{2d-1}+Y Y_{2d-1})-\frac{2Y}{k}D^2q_{d-1}.
$$
Solving by induction gives (1) on using $c_0\simeq_{2d} k^{-d}Dq_d$. Finally $\mathcal R_d(k U,Z/k)$ is the scalar in the rescaled coordinates. Integrate the displayed $2F_2$ in $Z$ as in (4) of the recurrence to get (2). The arguments use no division by $p,Y$ or $G$.

## Tests

[Code](symbol.py), [output](symbol.txt). Free rank-one data in both orientations pass all coefficients in (1)–(3) through $d=3$. At higher orders the test retains only first variations around stationary values of $p,Y,K,X$. All variations of the axial jets are independent, with $D$ also differentiating the perturbed $K,X$ by their two equations. The known sources are taken at their leading Taylor orders. Both signs of the definite rate and the transverse kernel pass through $d=7$, and L through $d=5$. These last checks concern the linearized coefficients at those choices only. The proof above is what supplies uniformity. [The direct definite test](metricd.txt) and [the one with waves](metricwave.txt) separately show the top terms of $C_{32},C_{43}$ on free data.

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/symbol.py
~~~
