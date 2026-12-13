# Obtaining a nonzero harmonic at a critical circle

**CLAIM, internally checked.** The notation is that of
[flat_frame.md](flat_frame.md) and [flat_dispersion.md](flat_dispersion.md).
In this file a harmonic with a sign $+$ or $-$ refers to a transverse
polynomial. The integer $n$ is instead a Fourier frequency of the
$K$ circle. The two distinctions matter.

Consider a sequence with $s\downarrow0$, $d=o(s)$. Assume either

* **I.** $g=0$ and $|\lambda|\ge c_*s$,
* **II.** $|k|\ge c_*s$, $|g|\le s^8$ and $|\lambda|\ge s^{12}$,

where $c_*>0$ is fixed. These conditions hold around the whole circle
up to fixed factors by (39), except that $g=0$ in I is exact around
the circle by $K(DH)=0$. Always work at the fitted $R_*$, frozen in
space. Take $l=500$ in (60), $m$ sufficiently large as there and
$m-l\ge 10$, and $p=m+3$. Suppose $\mathcal Y_p$ is not identically
zero on any of the selected circles. We prove that on each small
circle, at its initial point, there is a sign and a nonzero integer
$|n|\le s^{-30}$ such that
$$
    \left|j^2\big(i n\lambda_\pm^2-A_\pm\lambda_\pm
                              -B_\pm P_\pm\big)\right|
                                  \le C s^{100}.              \tag{64}
$$
Here $j^2$ controls **all** ambient derivatives through order two,
with the same integer held fixed. Constants may depend on all the
fixed orders. The large numerical exponents just allow comfortable
margins in differentiating the lower remainder.

## 1. Periods, means and the first harmonics

Norms in this file without a subscript are $L^2$ around the normalized
period. Normalize the unknown by $\|\mathcal Y_p\|$, keeping all
coefficients unchanged. Thus below $\|\mathcal Y_p\|=1$. Write
$O(s^\infty)$ for a bound by every fixed power. For any fixed order
$j$, **including orders above $p$ when needed**, the means of
$\mathcal Y_j$ are $O(s^\infty)\|\mathcal Y_j\|$.

Here is a proof taking care with the derivative count. Put
$W_*=K-R_*$, and $W_*=U+fK$ before normalization.
Then $K f=-\operatorname{div}U$ and, with $\phi$ longitude of $R_*$,
$\langle U\phi+f K\phi\rangle=0$ from winding once. As in
[rank_one.md (17)](rank_one.md), periodic integration and (2)
bound $\|j^j W_*\|$ by $C\|\mathcal Y_j\|$ under common normalization.
Here $j^j$ denotes the full ambient jet of order $j$.
The exact period identity from cylindrical.md is
$$
        \int_0^{2\pi} dP_{-t}\,W_*(\Phi_t Q)\,dt=0,
$$
with $P_t$ the fitted rigid rotation and $\Phi_t$ the $K$ flow.
Take also the derivative in the initial $B$ direction. Because
$d\Phi_t B=B\circ\Phi_t$ and $[B,W_*]=V$, this gives the same
integral with $V+M W_*$ in place of $W_*$. Now differentiate both
identities in the initial point through order $j$. The flow derivatives
and the coefficients in rotating slots differ by $O(s^\infty)$ from
the rigid ones and the respective initial coefficients, by (39).
Hence the rotated means of the jets of $W_*$ and then $V$ have
the claimed bounds. No uncontrolled extra derivative of $W_*$ occurs
in the second identity. Projecting $W_*$ to $U$ along $K$ and changing
to the frame derivatives gives the assertion about $\mathcal Y_j$.
The same reasoning for order zero gives $O(s^\infty)$ for the two
first Fourier modes of $u,z$ after normalization. Indeed the radial
and axial first modes of $W_*$ vanish by the fit. At the initial point
the projection to $U$ kills the azimuthal vector modulo $O(s^\infty)$,
since it kills $K$. The initial linear projection and the frame
conversion can be held constant in rotating slots to the same accuracy.

## 2. The real streams and a polynomial frequency bound

Here are consequences of (49)–(59) for the trace representatives
$E_j,W_j$ of (56). The bounds are pointwise before Fourier projection,
for $j\ge 7$. In expressions below all source terms are smooth linear
rows on the indicated jets. With a bounded constant depending on $j$,
$$
\begin{split}
 D E_j &= W_j+O(s)|\mathcal Y_j|+O(|\mathcal Y_{j-1}|),\\
 D W_j &= o(1)|\mathcal Y_j|+O(|\mathcal Y_{j-1}|),\\
 Y E_j &= O(|\mathcal Y_j|),\qquad
 Y W_j=(j+1)a E_{j+1}+O(|\mathcal Y_j|),\\
 X E_j &=(j+1)E_{j+1}+O(|\mathcal Y_j|),\qquad
 X W_j=(j+1)W_{j+1}+O(|\mathcal Y_j|).                     \tag{65}
\end{split}
$$
For the last two lines extend (56) by one derivative using (55);
the particular solution contributes bounded lower terms by (57).
For the first line move $D$ through the slots of $z$. The transverse
parts of $[D,X]$, $[D,Y]$ are $O(s)$ by the frame bounds, and their
longitudinal parts lose one order since $Dz$ has order zero.
Use (49), (50). For the second line the apparent extra derivative
of $u$ is traced, hence reduces to order $j$ by (4). At the limiting
circular field its order-$j$ contribution is only in $u_j$ by the
first scalar equation after (54). In the commutators the longitudinal
parts on $w$ contribute at that order only derivatives of $u$.
Also $C_2$ of (49) vanishes at the limit. Thus (59)'s bound on $u_j$
gives the second line. This argument gives smooth rows with top
coefficients tending to zero, by substitution of the harmonic solve
for $u_j$ in (59), not by differentiating any asymptotic estimate.

In II, (50), (59) at $j+1$ give
$$
       |E_{j+1}|\le C s^{-2}|\mathcal Y_j|,\qquad
       |W_{j+1}|\le C s^{-3}|\mathcal Y_j|.                  \tag{66}
$$
Thus $g X$ on either trace costs $o(1)|\mathcal Y_j|$ and
$h a E_{j+1}$ does also by $d=o(s)$. Moreover
$|\mathcal Y_{j+1}|\le C s^{-24}|\mathcal Y_j|$ by (55), (57),
(59). This bounds $\|K\mathcal Y_p\|$ by $C s^{-24}$.

In I $a=k$ may be arbitrarily small or zero. We need just
$$
                    \|k E_{j+1}\|\le C\|\mathcal Y_j\| .      \tag{67}
$$
The zero case is automatic. Otherwise $k$ is comparable in absolute
value to its initial value $k_0$ on the circle. Indeed
$ck=Y(DH)$, and $DH$ is invariant, while $Y$ projects to a nonzero
vector tangent to the disk line $H=\mathrm{const}$, with height
component bounded above and below. Also
$$
       b_* =Y(D^2H)/(2Y(DH))
$$
is a real **constant** on the whole circle, possibly large, since
$D^2 H$ too is invariant. From (58)–(59) and (65) at order $j+1$,
writing $E=E_{j+1}$, $W=W_{j+1}$, we get
$$
\begin{split}
 |k_0(W+b_* E)| &\le C |\mathcal Y_j|+C s |k_0 E|,\\
 |k_0(K E-q W)| &\le C |\mathcal Y_j|
                                  +C s |k_0|(|E|+|W|).
\end{split}
$$
For the latter use $g=0$, $|h|\le C d$ and
$|\mathcal Y_{j+1}|\le C(s^{-2}|\mathcal Y_j|+|E|+|W|)$
by $|\lambda|\gtrsim s$ and (55), (57), (59).
The mean of $k_0 E$ costs $O(s^\infty)|k_0|\|\mathcal Y_{j+1}\|$
by §1. On a circle $K=\partial_t$ and $q=A/F$ is a positive
constant. The norm of $(K+q b_*)f$ controls both $\|Kf\|$ and
$|b_*|\|f\|$ by skewness, and hence also $\|f\|$ up to the mean.
Apply this to $k_0 E$ and use the first bound to control $k_0 W$.
Absorption proves (67) as well as the same bound on $k W_{j+1}$.
Finally $K$ on $\mathcal Y_p$ costs at most $C s^{-2}$ in norm.
Indeed $D$ needs only $u_{p+1}$, and $h Y$ kills the pure $\xi^{p+1}$
terms in (55). Its remaining real contribution uses $a E_{p+1}$,
controlled by (67).

It follows in both cases that
$$
 \begin{split}
 \|K E_p-q W_p\|+\|K W_p\|&\le o(1)+C\|\mathcal Y_{p-1}\|,\\
                   \|K\mathcal Y_p\|&\le C s^{-24}.          \tag{68}
 \end{split}
$$
In particular the norm on frequencies $|n|>s^{-30}$ is $O(s^6)$.

## 3. Descending by a derivative for a fixed Fourier frequency

Use $y_j(n)$ for the norm of the transverse array of the Fourier
coefficient $Z_n$ at the initial point, through order $j$.
Through $j=p$ it equals the norm of the ordinary Fourier coefficient
of the array on the orbit up to $O(s^\infty)$, by the last section
of flat_dispersion.md. All homogeneous differential identities
through that order apply to these jets with those errors, uniformly
in $n$. For $7\le j\le p$, $n\ne0$, we have
$$
       y_{j-1}(n)\le C s\, y_j(n)+O(s^\infty).              \tag{69}
$$
Indeed apply $K=qD+g X+h Y$ to the scalar unknowns and their
equations, using (49) and $K Z_n=i n Z_n$, through order $j-1$.
The contributions from order $j$ have size $O(s)y_j$ except for
the order $j$ derivatives of $u$ in $Dv,Dw$. Those obey
$|u_j|\le C s\, y_j+C y_{j-1}+O(s^\infty)$ by (59).
Consequently $|n|y_{j-1}\le C y_{j-1}+C s y_j+O(s^\infty)$.
This proves (69) for all sufficiently large $|n|$.

For bounded $n\ne0$ the limiting system on
$(\mathcal Y_{j-1},u_j)$ has zero kernel. Here the terms involving
other order $j$ slots in the angular equations cost $O(s)y_j$.
For clarity keep those angular equations, and the two divergence
equations through order $j-2$. In the circular model (54) put
$U_r=-u/c$, $l_*=i n$. Elimination gives
$$
 (U_r)_\rho=(1+l_*^2)U_r/\rho,\quad
 (U_r)_y=l_*^2 z/\rho,\qquad z_y=-(U_r)_\rho .
$$
The first two hold through $j-1$ slots, the last through $j-2$.
The crossed derivatives of $U_r$ give $z_\rho=(2+l_*^2)z/\rho$
through $j-2$. The crossed derivatives of $z$ now give
$(1+l_*^2)U_r=0$ through $j-3$. Thus both values vanish if $|n|>1$,
and the first harmonics vanish by §1 when $|n|=1$. The equations
then kill all the indicated slots successively and recover $v,w$.
This calculation can use ordinary meridian slots since the limiting
$X,Y$ there are $-\partial_\rho,\partial_y$. Bounded left inverses
persist for the finite list of $n$, proving (69).

By Parseval, (68)–(69), and the means in §1, we have
$\|\mathcal Y_{p-1}\|=o(1)$ (sum the errors only through
$s^{-30}$ and use the tail estimate). Then (68) and periodic
integration give $\|E_p\|+\|W_p\|=o(1)$. Also $\|u_p\|=o(1)$ by
(59). Normalization and (55) force a fixed positive amount of
$L^2$ mass on the two harmonic components $v_p^\pm$. Choose
a nonzero frequency $|n|\le s^{-30}$ for which at least one has
magnitude $\gtrsim s^{15}$, using the fixed bounded projections on
the top jet and (68). One may take the projections in (55) depending
smoothly on the frozen coefficients, whose variation around the
circle is $O(s^\infty)$ by (39). The last row of (59) then gives
$$
                          y_{p-1}(n)\gtrsim s^{39}.           \tag{70}
$$

## 4. Keeping the harmonic component after three drops

For $7\le j<p$ and this frequency, we have
$$
    y_j(n)\le C(|v_j^+(n)|+|v_j^-(n)|)+O(s^\infty).          \tag{71}
$$
Here we use the actual Fourier jets at the chosen point.
To check the real columns apply (65) to the $K$ equations for
$E_j,W_j$. Through these orders the angular derivatives multiply
the projected coefficients by $i n$, up to $O(s^\infty)$, since
$|n|\le s^{-30}$. In II use (66) on the Fourier jets (all polynomial
losses preserve those errors). In I the version of (67) needed
at a single frequency follows from exactly the two inequalities
preceding (68), with $K$ replaced by $i n$, $k_0$ by the value of
$k$ and additive errors $O(s^\infty)$. In obtaining them, use (65)
**on the orbit before taking the Fourier coefficient**. In particular
the identity for $K E_{j+1}$ there has a smooth right side of order
at most $j+1$ after substituting $Y E_{j+1}$ and $g=0$. For the first
inequality use the original pair of coefficients $k,Y(D^2H)/(2c)$
at the initial point, combining them into $k(1,b_*)$ only after
the Fourier projection. Thus no error is ever multiplied by an
uncontrolled $b_*$. The multiplier $|i n+q b_*|$ bounds both $1$
and a fixed positive multiple of $|b_*|$. This proves the required
estimate if $k\ne0$, and the product is zero otherwise.
It follows that
$$
    |E_j(n)|+|W_j(n)|\le o(1)y_j(n)+C y_{j-1}(n)+O(s^\infty)
$$
by first using the $W_j$ equation and then the $E_j$ equation.
Equations (55), (59) and (69) give (71) by absorption.
All projections here can differ by bounded lower terms as specified
in (55), since these are absorbed by (69).

By (59) and (71) each further drop costs at worst a factor $s^{24}$
in a lower bound. From (70), $m=p-3$, we obtain
$y_m(n)\gtrsim s^{87}$. By (71), at least one of the projections
$V_m^\pm$ of (60) on $Z_n$ has magnitude at least $s^{90}$ on
sufficiently small circles. Here (69) absorbs the change of projection.
This finite loss permits differentiation of the frequency equation
without needing *any* uniform bound on the norm of a jet above order $p$.

## 5. The scalar bound

Apply (60) to $Z_n$. Its right side and the first two derivatives
are $O(s^{l-2})$ by iterating (69) and using $y_m(n)=O(1)$, with
the $O(s^\infty)$ errors in that identity. The chosen $V_m^\pm$
and its first two derivatives are bounded. The reciprocal at the
point and its first two derivatives cost at most $C s^{-270}$.
This proves (64) since $l=500$. At no step are we differentiating
a frequency chosen as a function of position.
