# The transverse equations and the two harmonic coefficients

**CLAIM, internally checked.** This is local algebra for the flat
primitive case, using [continuation.md](continuation.md) and
[flat_orbit.md](flat_orbit.md). In this file and the frequency
calculation use
$$
 d=|\nabla\Psi|,\quad s=d+|\nabla^2\Psi|
$$
at the point in question, not as regular leaf parameters. Put
$D=B\cdot\nabla$, $b=|B|$, $H=p+F/2$, and use the field Frenet frame
$$
 T=B/b,\qquad N=\frac{\nabla H-(TH)T}{c},\quad
 c=|\nabla H-(TH)T|,\qquad L=T\times N .
$$
The functions $b,c$ are bounded away from zero. Write $X=N$, $Y=L$
as scalar derivations. The two transverse components of $K$ and the
complex shear (using $B$ itself) are
$$
 g=K\cdot N,\quad h=K\cdot L,\quad q=A/F,\qquad K=qD+gX+hY,
 \quad P=g+i h,\qquad
 \lambda=(N+iL)\cdot\nabla_{N+iL}B.                           \tag{48}
$$
Thus $|P|=d/b$ and $cg=-q D H$. We use rectangular columns for vector
components. Set $M=\nabla B$, $k=M_{NL}+b\tau$, where
$\tau$ is the torsion and the subscripts mean output then input.
In particular $k$ includes a correction for frame rotation.

## Background estimates

All coefficients below and their fixed derivatives are smooth bounded
functions on a fixed tube. With $R_*$ the fitted rotation of (39),
jets of the coefficients are constant in rotating slots around the
chosen circle up to errors smaller than any power of $s$. This applies
also to frame components and to the structure coefficients of
commutators of $X,Y,D$. At the circle compare to the fitted toroidal
field $B_0=A(P_0)e_\phi/\rho$ at cylindrical radius $\rho$ in that
frame, freezing $A$ at the point $P_0$ of the evaluation. We have
$$
 B-B_0=O(d)+O(s^a),\quad \nabla B-\nabla B_0=O(s),\quad
 (N,L)=(-e_\rho,e_z)+O(d)+O(s^a)
$$
for every fixed $a$ in the first and last estimates. Also $\nabla T$,
$\nabla N$, $\nabla L$, $\nabla c$ differ from their toroidal values
by $O(s)$, in particular
$$
 |k|+|\lambda|+|M_{\perp\perp}|=O(s).
$$
To see these bounds use (39), $B=(AK+K\times\nabla\Psi)/|K|^2$,
$|\nabla A|\le C d$ and $D A=0$. In computing
$D B=\nabla H$ and one derivative thereof one need not differentiate
$A$ twice. Indeed $D(\nabla\Psi)=-M^\top\nabla\Psi$ and $DK$ is
the Cartesian derivative of the rotation along $B$ up to (39).
Thus all differences after one further derivative cost $O(s)$.
All higher derivatives of the differences tend to zero as the core
is approached, by formal rotation and flatness of the primitive.
For statements about derivatives the comparison $B_0$ is held fixed.

## The equations

Use (2)–(7) of continuation.md with $R_*$ in place of $R$ (these
identities work for any rotation). Retain the scalar variables
$$
 u=U H,\quad z=U\cdot L,\quad v=V\cdot N,\quad w=V\cdot L,
 \qquad Z=(u,z,v,w).
$$
Thus $U=(u/c)N+zL$, $V=vN+wL+(p_1 u+p_2 z)T$ with
$p_1=-XF/(2bc)$, $p_2=-YF/(2b)$. Use $Z$ only for this array in the
rest of the flat calculation. The exact first-order equations have
the form
$$
\begin{split}
 Du&=c v+A_1 u+c a z,  & Dz&=w+B_1 u+B_2 z,\\
 Dv&=-X u+C_1 Z,       & Dw&=-Y u+C_2 Z,\\
 Xu+cYz&=C_3 Z,        & Xv+Yw&=C_4 Z .                   \tag{49}
\end{split}
$$
Here $A_1=X(DH)/c+(TH)p_1$, $c a=Y(DH)+(TH)p_2$ and
$B_i,C_i$ are smooth coefficients or rows. For the last equation use
$T(p_1 u+p_2 z)$ and the first two equations. We have
$$
Y(DH)=c k+(TH)Yb,\qquad a=k,\quad
 |A_1|+|a|+|B_1|+|B_2|=O(s).                                \tag{50}
$$
Indeed $Y(DH)=[L,B]H$ and the $N,T$ components of $[L,B]$ are
$k,Yb$. Use $p_2=-Yb$ to get $a=k$ exactly. Also $TH=O(d)$,
$Yb=O(d)$ since $YH=0$ and $|dp|\le C d$.
If $DH=0$ then $g=0$, $a=k$, and $p_2=0$. For the last assertion
$d\Psi$ is then proportional to $dH$ when $d>0$, and for $d=0$
use $dp=0$.

Use ordered transverse derivatives $X^jY^l$ of these scalars,
$\mathcal Y_m$ the whole array through order $m$. One can reorder
at the cost of lower derivatives, and recover all ambient jets through
the same order boundedly. Indeed commuting a $D$ to the right uses
only first-order commutators and then (49). The extra derivative
from $Dv,Dw$ is on $u$ and does not increase the total order.
In reordering an $X,Y$ pair the $D$ from the bracket costs at most
one slot instead of two. Conversely transverse arrays are of course
bounded by the ambient jets.

## Principal polynomials

Use the transverse homogeneous polynomial of order $j$ with Taylor
factorials, in indeterminates $\xi,\eta$. Thus $X,Y$ in a principal
operator denote $\partial_\xi,\partial_\eta$. Use $\Delta=X^2+Y^2$,
$S=M_{\perp\perp}:\partial^2$ in these polynomials. Write $\equiv$
for equality modulo smooth linear combinations of $\mathcal Y_{j-1}$,
with all coefficient derivatives bounded. For $j\ge6$ the principal
equations for order $j$ are
$$
\begin{split}
 Xu_j+cYz_j=0,\quad Xv_j+Yw_j=0,\quad
 \Delta u_j=0,\qquad
 \Delta d_j=4 S u_j,\qquad d_j=c v_j+A_1 u_j+c a z_j .
                                                               \tag{51}
\end{split}
$$
All equations in (51) and (52) mean $\equiv$ at order $j$.
The last two come from (4)–(5) in continuation.md. The extra two
$T$ derivatives in an ambient Laplacian of $u$ or $Du$ cost at most
one transverse slot here, by (49). The second-order equation (6)
of that file becomes
$$
 G\cdot\Delta U_j+Q\cdot\Delta V_j+
     2c X\sum_{i=1,2}\sum_{l=1}^3 M_{il}\partial_i(V_j)_l
       -6 S d_j + C:\partial^2 u_j=0,                       \tag{52}
$$
where $G=\nabla(D^2 H)$, $Q=2D(\nabla H)$ in Cartesian derivatives,
and $C$ a smooth matrix. Here and below components at the point
are ordered $(N,L,T)$. In (52) $U_j,V_j$ have the algebraic
components just above (49), with frozen coefficients. To verify the
reduction, in a top derivative replace $D(u,z)$ by order zero and
$D(v,w)$ by $-(X,Y)u$ modulo order zero. Two $D$ derivatives reduce
the order on all four variables. In the displayed second-order
products every term with a longitudinal slot therefore vanishes or
only changes $C$.
Differentiating the exact transverse equation by $D$ as in (7) gives
$$
         4c X S u_{j+1}+\mathcal B_j(\mathcal Y_j)=0,         \tag{53}
$$
where the equation is taken in degree $j-2$ and the terms of order
at most $j$ are retained. In the $Q$ term use (4) to eliminate
a derivative of $\Delta u$. The $-2c X S u$ and $+6c X S u$
contributions are precisely those of (7). The coefficients in
$\mathcal B_j$ are smooth. It is permissible throughout to add
differential consequences of (49) or (51) with their lower terms
retained.

Here is a check of the two nonvanishing coefficients used below.
At the circular field $B_0$ the derivatives are $X=-\partial_\rho$,
$Y=\partial_y$, $D=(A/\rho^2)\partial_\phi$,
$c=A^2/\rho^3$. Equations (49) become
$$
 Du=c v,\qquad Dz=w,\qquad
 Dv=-Xu+2u/\rho,\qquad Dw=-Yu,\quad
 Xu+cYz=3u/\rho,\qquad Xv+Yw=2v/\rho.                       \tag{54}
$$
The $D$ derivative of the last equation, with the sign chosen as
in (4), gives $(X^2+Y^2-6X/\rho+6/\rho^2)u=0$.
Its $D$ derivative gives $c(X^2+Y^2-4X/\rho+2/\rho^2)v=0$.
Differentiate once more, using $[D,X]=-2D/\rho$, and remove
$X\Delta u$ by the first scalar equation. The second-order part on
harmonic $u$ is $2c X^2 u/\rho$. Thus $C:\partial^2 u$ in (52)
has that value on a harmonic polynomial in the circular model.
This calculation uses exactly the successive differentiated divergence
equations. Substitution of (49) before differentiation gives the same
equations modulo their already used differential consequences.
For (53) the top coefficient on a harmonic $(v,w)$, with other
components zero, is $2c^2 X^2 v/\rho$. Alternatively differentiate
(52) at that field. Its transverse coefficients have $D$ derivative
zero, the $D$ commutators on $u$ lose an order, and $Du=c v$.

## Decomposition of the top jet

Write $\zeta=\xi+i\eta$, $e=(1,i)$, and use $+$ for these choices,
$-$ for their conjugates. Signs are independent when the unknowns
are complexified. Equations (51) give
$$
\begin{split}
 u_j&\equiv\sum_\pm u_j^\pm\zeta_\pm^j,\\
 z_j&\equiv\sum_\pm (\pm i/c)u_j^\pm\zeta_\pm^j+E_j\xi^j,\\
 (v_j,w_j)&\equiv\sum_\pm v_j^\pm e_\pm\zeta_\pm^j
       +\sum_\pm \lambda_\pm u_j^\pm H_{j,\pm}
       +(-aE_j\xi^j,\ j aE_j\xi^{j-1}\eta+W_j\xi^j),        \tag{55}
\end{split}
$$
with $\lambda_+=\lambda$, $\lambda_-=\overline\lambda$.
Here $H_{j,+}$ is a smooth vector combination of
$\bar\zeta\zeta^{j-1},\zeta^j$, and similarly for $-$.
Explicitly one can use
$$
      H_{j,+}=\frac{j}{c}
      \left(\bar\zeta\zeta^{j-1},
             i\bar\zeta\zeta^{j-1}+\frac{2i}{j}\zeta^j\right).
$$
Indeed invert $\Delta$ on $\zeta^{j-2}$ by
$\bar\zeta\zeta^{j-1}/(4(j-1))$ and use the divergence equation
to supply the second component. Bounded fixed right inverses on
polynomials justify these assertions in the presence of lower terms.
We use the trace representatives
$$
 E_j=\frac{X^{j-2}\Delta z_j}{j!},\qquad
 W_j=\frac{X^{j-2}\Delta w_j}{j!}.                            \tag{56}
$$
For $W_j$ this may add a bounded multiple of $\lambda_\pm u_j^\pm$
to the coefficients of $\xi^j$ in (55). This is a lower-jet term
by (53) at index $j-1$, whose $\zeta_\pm^{j-3}$ coefficients give
$$
             |\lambda|\,|u_j^\pm|\le C |\mathcal Y_{j-1}|.    \tag{57}
$$
In choosing $u_j^\pm,v_j^\pm$ and their lower remainders one can
project by taking the two coefficients of $\zeta^j,\bar\zeta^j$
after subtracting the real streams and the particular solution.
When using (53) it is enough to split $u_j$ by the Laplacian using
a right inverse which sends a monomial
$\zeta^l\bar\zeta^m$ to
$\zeta^{l+1}\bar\zeta^{m+1}/(4(l+1)(m+1))$.

In (52) the coefficient on $v_j^+$ is
$-4c j(j-1)\lambda\zeta^{j-2}$. Indeed $2c X$ on the $M$ contraction
gives $+2c\lambda$ times the derivative factor, and $-6S d_j$
gives $-6c\lambda$. The coefficient on $u_j^+$ modulo (57) is
$j(j-1)C_+\zeta^{j-2}$ with $C_+\to2$ at the normalized core
(or $2c/\rho$ in the circular model). There is no conjugate column
in that monomial. The real-stream terms after division by $j(j-1)$
are exactly
$$
       (2c k W_j+R E_j)\xi^{j-2}
                + 2c k (j-2)a E_j\xi^{j-3}\eta,              \tag{58}
$$
where $R=Y(D^2 H)+O(|a|+|p_2|)$. In fact $Q_L=2c b\tau$,
the $M$ term on $w_j$ adds $2c M_{NL}$, and the component
$d_j$ from $E_j$ is zero. All the other $E_j$ terms contain
$a$ or $p_2$ besides $G_L$. When $DH=0$ the stronger expression is
$R=Y(D^2H)+O(s)|k|$ holds because the coefficients multiplying $a$ use
$Q_N$ or transverse entries of $M$, which are $O(s)$, and $p_2=0$.
For example $Q_N=2(Dc+(TH)b\kappa)=O(s)$ by the background estimates.
The four polynomials in (58) and the harmonic columns are independent
for $j\ge6$, as seen by applying $\Delta$ to remove the harmonic
columns. Thus
$$
 \begin{split}
 C_\pm u_j^\pm-4c\lambda_\pm v_j^\pm
       &=O(|\mathcal Y_{j-1}|),\\
 |ka E_j|+|2c k W_j+R E_j|&\le C |\mathcal Y_{j-1}|,\\
 |\lambda|^2 |v_j^\pm|&\le C |\mathcal Y_{j-1}| .             \tag{59}
 \end{split}
$$
In particular $|u_j|\le C(s|\mathcal Y_j|+|\mathcal Y_{j-1}|)$.
All unmultiplied lower errors in the first two rows are linear
expressions with smooth coefficients, with no division by a small
quantity. Equations (51)–(59) are identities and estimates before
any angular frequency selection.
