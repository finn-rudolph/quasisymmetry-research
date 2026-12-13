# The angular polynomial

**CLAIM.** This proves the differential-algebra part of [continuation.md §4](continuation.md#4-high-modes-and-finite-order). The geometry of the two leading factors is in [geometry.md](geometry.md). [check_rows.py](check_rows.py) checks the coefficient calculations over a free differential algebra with the indicated product rules, with [output here](check_rows.txt). The argument below does not rely on sampling a surface or a frequency.

## 1. The closed system

Use the notation and equations (4)–(6) of [continuation.md](continuation.md#2-meridional-equations). In particular $P=T+\omega D$, and on coefficients it acts as $T$. Keep suppressing negligible errors throughout. All operations giving the angular polynomial have smooth coefficients, including at $A=0$.

Set
$$
 \begin{gathered}
 c=-\ell,\quad f=c(1+\eta),\quad \delta=c\rho,\quad B_0=-\rho^{-2},
 \quad I'=\delta B_0,\quad S=q-t,\\
 \alpha=-\eta t,\quad \beta=k-\eta z,\quad \chi=(\eta t-g)/b,\qquad
 J=\beta f/c,\quad H=\chi/c=\rho(g-\eta t),\quad p_u=2\eta t .
 \end{gathered}
$$
Here $B_0$ is a scalar row coefficient, and $p_u$ is unrelated to pressure. For the column $Y=(y,d,u)^\top$ define rows
$$
 \begin{aligned}
 p&=(-2\omega t,-2\omega z,p_u),\\
 j&=(-\ell k,\ell q,XL+\ell kL),\\
 j_*&=(-\ell(q+t+\eta t),-\ell(1+\eta)z,\ell(q+t+\eta t)L).
 \end{aligned}
$$
Equation (6) reads
$$
 \begin{aligned}
 Py&=\alpha y+\beta d+A\chi u,& Pu&=B_0 D y+pY,& Pd&=e,\\
 Xy&=c e+\delta h+jY,& Xd&=f D u+j_*Y,& Xu&=s_0,\qquad Ph=0 .
 \end{aligned}                                                     \tag{12}
$$

Commute $X,P$ on $y,d,u$. To display the needed orders, the symbol $[Y]$ below denotes any smooth coefficient row times $Y$, with no derivatives. Every such row is defined by expanding the stated commutator. This notation drops no terms from the definition of the polynomial.
$$
 \begin{aligned}
 Pe&=J D u+M D y+H(h+A s_0)+\alpha e+[Y],\\
 Xe&=f B_0 D^2 y+U_y D y+U_d D d+U_u D u+((j_*)_d+\ell k)e+[Y],\\
 P s_0&=c B_0 D e+I' D h+V_y D y+V_d D d+V_u D u
               +p_u s_0+p_y(c e+\delta h)+[Y],\\
 M&=(-m-j_u B_0)/c=-2(k+z)\omega,\\
 U_y&=f p_y+(j_*)_u B_0,\quad U_d=f p_d+m,\quad U_u=T f+f p_u,\\
 V_y&=X B_0+B_0 j_y-\ell k B_0,\quad V_d=B_0 j_d,\quad
 V_u=B_0 j_u+p_d f-m .
 \end{aligned}                                                      \tag{13}
$$
Subscripts on the rows $p,j,j_*$ mean entries. To reproduce the three rows use, in order,
$$
 \begin{aligned}
 cPe &= X(Py)-P(\delta h+jY)-(Tc)e-\ell k Py-mD y,\\
 Xe &=P(Xd)+\ell k e+mD d,\\
 P s_0&=X(Pu)-\ell k Pu-mD u .
 \end{aligned}
$$
For example the $h$ coefficient in $Pe$ is $(\alpha\delta-T\delta)/c=H$, the $A s_0$ coefficient is $\chi/c=H$, and the $e$ coefficient is $(\alpha c-Tc-j_d)/c=\alpha$. This exact equality of the two coefficients of $h$ and $A s_0$ will matter one derivative later.

**Low-mode specialization.** At $A=0$ one has $m=A'I'$, $V_u=-2A'I'$. In $Pe$ the coefficient of $u$ in $[Y]$ vanishes there. Indeed the possible undifferentiated terms from $X(Py)$ are $\alpha j_u+\beta(j_*)_u+X(A\chi)$, and those from $P(jY)$ are $T j_u+j_y A\chi+j_u p_u$. The remaining term is $\ell k A\chi$. At the join $X(A\chi)=-A'g/b=Tj_u$. In $Ps_0$ the coefficient of $u$ in $[Y]$ is $X p_u+p_y j_u+p_d(j_*)_u-\ell k p_u$, which also vanishes. Multiplying the $Ps_0$ equation by $A$, or integrating its original form as in the main proof, gives precisely (7)–(8).

**Remove a derivative coupling.** Define the new variables
$$
 s=s_0-c B_0 D d,\qquad w=Xh+A Xs,\qquad r=A Xh .
$$
The letters $s,w$ are local to this calculation, independent of the initial flux label and angular period. Then
$$
 \begin{aligned}
 P s&=I'Dh+V_y Dy+C_d Dd+V_u Du+p_u s+p_y(c e+\delta h)+[Y],\\
 C_d&=V_d-T(cB_0)+p_u cB_0=c B_0(p_u-2S),\\
 P w&=-m D h+A\{X(Ps)-\ell k Ps-mD s\},\qquad P r=-A m D h .
 \end{aligned}                                                       \tag{14}
$$
In $P w$ use (12)–(13) for $XY,Xe$ and use $A X h=r$, $A p_u Xs=p_u w-(2At/(b^2\rho^2))r$. Thus these are closed equations on
$$
 Z=(y,d,u,e,s,w,h,r)^\top,\qquad P Z=\mathsf M(D)Z .
$$
There was no division by $A$. In particular $w,r$ are just variables for derivatives of the given fields and need not be independent on a zero set.

There is a further row from commuting on $e$,
$$
 \mathsf C(D) Z=X(Pe)-P(Xe)-\ell k Pe-mD e=0.                       \tag{15}
$$
In expanding $X(Pe)$ take $X(h+A s_0)=w+(XA)s_0+A X(c B_0 D d)$. This completes the definition using closed rows. Since $D$ commutes with all coefficients and with $P$, put
$$
 \mathsf C_0=\mathsf C,\quad
 \mathsf C_{i+1}=T\mathsf C_i+\mathsf C_i\mathsf M,\qquad
 \mathcal D(D)=\det\begin{pmatrix}\mathsf C_0\\ \mathsf C_1\\ \vdots\\ \mathsf C_7\end{pmatrix}.       \tag{16}
$$
Restoring errors gives $\mathsf C_i Z=\mathcal E$. Multiplication by the adjugate in the commutative polynomial ring in $D$ proves $\mathcal D(D)Z=\mathcal E$. Only smooth coefficients and finitely many derivatives were used. In particular (10) will follow once the degree is bounded.

## 2. Leading terms in a formal parameter

Substitute $D=\lambda^2$ and scale the eight columns by $\lambda$ to the weights
$$
 (0,1,1,2,3,5,1,3).
$$
That is, if $W_\lambda$ is this diagonal matrix, use $W_\lambda^{-1}\mathsf M W_\lambda$ and $\lambda^{-5}\mathsf C W_\lambda$. Write $Y_1,d_1,u_1,e_1,s_1,w_1,h_1,r_1$ for the scaled variables. Below the same letters without subscript inside **matrix actions on scaled columns** are used for brevity. The highest parts of the matrix and row are
$$
 \lambda M_1+M_0+O(\lambda^{-1}),\qquad
 C_5+\lambda^{-1}C_4+O(\lambda^{-2}).
$$
These are algebraic orders of Laurent polynomials. We only need
$$
 \begin{aligned}
 M_1 Z &= (\beta d+A\chi u,\ e,\ B_0 y,\ J u+A\chi B_0 d+A H s,\ 0,0,0,0)^\top,\\
 (M_0 Z)_{s,w,h,r}&=
 \begin{pmatrix}
 C_d d+V_u u+p_u s+I'h\\
 A V_u c B_0 d+A C_d f u+A(V_u-m)s+p_u w+I' r\\
 0\\ -A m h
 \end{pmatrix},\\
 C_5 Z&=J s+H w,\qquad C_4 Z=C_Y y+C_E e,\\
 C_Y&=-T(f B_0)-(Tf+f p_u)B_0,\qquad C_E=-4m-V_u .
 \end{aligned}                                                       \tag{17}
$$
For the $w$ row in (14) the weight-five terms are from differentiating $I'Dh,C_d Dd,V_u Du,p_u s$ by $X$ and the explicit $-A mD s$. In (15) the weight-five terms in $D^2 d,D^2 u$ cancel since $J c=f\beta$, $H c=\chi$. The surviving weight-five terms before scaling are $J D s+H w$. At weight four the $D^2 y$ coefficient is $\alpha f B_0-T(f B_0)-f B_0\alpha-U_u B_0=C_Y$, and the $D e$ coefficient is $M c-U_d-m=C_E$. This also explains the choice of $s$ above.

Work first where $\beta\ne0$. In particular this holds on a neighborhood of any point on the join with $k\ne0$. Define
$$
 \Delta=\beta J-A^2\chi^2 B_0>0,\qquad
 d_*=\frac{A^2\chi H}{\Delta},\qquad u_*=\frac{-A\beta H}{\Delta}.
$$
The first four columns form an invariant subspace of $M_1$ with invertible matrix $M_f$ given by the first four rows and columns of (17). Indeed $\det M_f=-B_0\Delta$. The kernel of $M_1$ is given by $y=e=0$, $d=d_*s$, $u=u_*s$. Split into these two spaces by subtracting $d_*s,u_*s$ from $d,u$ respectively. The last four coordinates are unchanged. The leading row $C_5$ kills the first space.

The following two determinants control the leading coefficient.

* On the first space take the row $L_f$ given by the restriction of $T C_5+C_5 M_0+C_4 M_1$ to its four columns, in the coordinates of (17). Use the four rows $L_f M_f^j$ for $j=3,4,5,6$.
* On the kernel take the row $C_s=(J,H,0,0)$. For its next three rows use $C\mapsto TC+C M_s$, where $M_s$ is given by the last four rows of $M_0$ in (17) with $d=d_*s$, $u=u_*s$. The derivative of the change of variables has zero last four rows, so no additional term enters $M_s$.

**Degree count.** Here are details justifying that these are the only contributions at the highest possible order. After this splitting the leading matrix is $\lambda\,\mathrm{diag}(M_f,0)$. Formally change the scaled column by matrices $1+\lambda^{-j}Q_j$, successively for $j=1,2,\ldots$, with only off-diagonal blocks in $Q_j$. In the differential system the change $Z=G\widehat Z$ gives matrix $G^{-1}(\mathsf M_{\rm scaled}G-TG)$. At degree $1-j$ the correction is the commutator of $\mathrm{diag}(M_f,0)$ with $Q_j$, invertible on off-diagonal blocks by invertibility of $M_f$. The derivative term starts one degree lower. Thus one can separate the blocks to any finite order. Only formal Laurent series are being used. The row recursion transforms by right multiplication by the same column change, as follows by the product rule. All changes have determinant with leading value one.

In these coordinates the last block of each scaled row is $O(1)$ and its constant term follows the second recursion above. Row zero has first block $O(\lambda^{-1})$. Row one has leading first block $L_f$, unchanged by the near-identity changes since the whole row one was already bounded ($C_5 M_1=0$). At row $j\ge1$ the first block is
$\lambda^{j-1}L_f M_f^{j-1}+O(\lambda^{j-2})$.
In the scaled determinant the largest possible exponent is therefore $3+4+5+6=18$, using the first block in the last four rows. The coefficient at this order is the product of the indicated determinants up to sign. Undoing the scaling adds $8\cdot5-16=24$ to the exponent. Since $D=\lambda^2$, the degree is at most 21, with $a_{21}$ equal to this product up to sign.

This bound extends to a whole collar. On the join $\beta=k$ is analytic along the meridian and not identically zero as explained in [geometry.md](geometry.md). At each joining point some $T^j\beta$ is nonzero, so $\beta\ne0$ is dense on a sufficiently small collar by compactness. All coefficients of (16), including any of degree above 21, are smooth across its zeros. The argument for (10) is complete.

## 3. The first factor

Let $\widehat S=S+\eta q/(1+\eta)$. The first row simplifies to
$$
 L_f Z=-4\big\{ f B_0\widehat S(\beta d+A\chi u)
                       +m(A\chi B_0 d+J u)\big\}.                  \tag{18}
$$
Indeed the unsimplified row is
$$
 J(C_d d+V_u u)+H A(V_u c B_0 d+C_d f u)
      +C_Y(\beta d+A\chi u)+C_E(A\chi B_0 d+J u).
$$
Use $T\eta=2q\eta$, $T B_0=-2t B_0$ and the definitions in (13)–(17). The two displayed linear forms in (18) have determinant $\Delta$, hence $L_f=0$ exactly when $m=\widehat S=0$.

Any nonzero such **real** row is cyclic for $M_f$. On the pair $d,u$, the square $M_f^2$ acts by
$$
 \begin{pmatrix} A\chi B_0&J\\ \beta B_0&A\chi B_0\end{pmatrix}
$$
with no real eigenvalue since $\beta J>0$, $B_0<0$. The row and its second iterate thus span the dual of that pair. Multiplying by $M_f$ gives the complementary pair, and the shift by three powers preserves invertibility. In particular the first determinant has a nonzero finite flux Taylor coefficient at any point with $\beta\ne0$ where $m,\widehat S$ are not both flat in flux. To see this, divide (18) by the first common power of $\psi-\psi_0$ along the transverse $X$ curve, and apply the same cyclicity at the limit.

## 4. The second factor

On this same patch put
$$
 F_0^*=\frac HJ,\qquad
 a_s=p_u+C_d d_*+V_u u_*,\qquad
 b_s=A(V_u c B_0 d_*+C_d f u_*+V_u-m).
$$
In the rest of this calculation write $F_*=F_0^*$ for this smooth ratio, unrelated to the norm $F$ of the main proof. The system defining the second determinant is
$$
 Ts=a_s s+I'h,\qquad Tw=b_s s+p_u w+I'r,\qquad
 Th=0,\qquad Tr=-A m h.
$$
The scalar observed by its successive derivatives is $J s+H w$. Direct substitution of $d_*,u_*$ gives
$$
 a_s-p_u=-F_*(b_s+A m).                                            \tag{19}
$$
For instance $1+cB_0 d_*=\beta J/\Delta$ and $Hc=\chi$ give this after collecting separately $C_d,V_u$.

Take $Z_0=s+F_* w$, $Z_1=h+F_* r$ and use a dot for $T/I'$. Set
$$
 \mathcal G=\frac{T F_*+A m F_*^2}{I'}.
$$
Equation (19) gives
$$
 \begin{aligned}
 \dot Z_0 &=Z_1+\mathcal G w+\frac{p_u-F_* A m}{I'}Z_0,&
 \dot Z_1 &=\mathcal G r-\frac{F_* A m}{I'}Z_1,\\
 \dot w &=r+\frac{b_s}{I'}Z_0+\frac{p_u-F_* b_s}{I'}w,&
 \dot r &=-\frac{A m}{I'}Z_1+\frac{F_* A m}{I'}r .
 \end{aligned}                                                      \tag{20}
$$
Replacing the output by $Z_0$ and the differentiation by a dot multiplies the determinant by a smooth unit, by the triangular product rule and $J I'\ne0$.

Let $\xi=\psi-\psi_0$. Suppose on this patch $\mathcal G=\xi^j G+O(\xi^{j+1})$, with $j=0$ or $1$, where $G$ is on the join. The remainder convention includes any fixed number of tangential derivatives. All the displayed fractions **in (20)** are $O(\xi)$ since $A$ vanishes on the join. After eliminating the first two columns $(Z_0,Z_1)$ by the first two rows, the last two rows on $(w,r)$ have leading terms
$$
 \xi^j\begin{pmatrix} \dot G&2G\\ \ddot G&3\dot G\end{pmatrix}
 + O(\xi^{j+1}).
$$
Indeed in differentiating $Z_1+\mathcal G w$ one gets $\dot{\mathcal G}w+2\mathcal G r$ plus multiples of $Z_0,Z_1$ and terms with an extra $O(\xi)$ factor. Derivatives in the first two columns can only return to the last two via a factor $\mathcal G$ or its derivative. Hence, up to a smooth unit, the second determinant has expansion
$$
 \xi^{2j}\left(3(\dot G)^2-2G\ddot G\right)+O(\xi^{2j+1}).             \tag{21}
$$
[The geometry lemma](geometry.md) checks the required finite order of (18) and (21) for the rotational joining jets. No property of an unknown-side zero set entered these calculations.
