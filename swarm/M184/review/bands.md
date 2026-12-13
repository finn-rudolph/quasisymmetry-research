# A direct count on the regular interval

The check below proves the continuation step used at $r=6$ in M184. **Referee extension, CLAIM** for the lower threshold $r=4$ from an already known open shell. No core construction is part of this statement.

On a connected interval of the regular angular tori in [the review](../REVIEW.md), let $B,s\in C^r$, $A\ne0$, and suppose $K=R$ on an open shell for a fixed unit angular speed rotation. Here $r\ge4$, and $K,A\in C^{r-1}$ by [X165 fields §1](../../X165/fields.md#L5). Pressure is leafwise constant and $C^r$. Use $F=|B|^2$, $H=p+F/2$, $D=B\cdot\nabla$, $M=\nabla B$, $c=DB=\nabla H$ as in M184.

## Local proof for this particular variation

At a candidate first boundary of equality let
$$
 a=(B\cdot R)/A,\quad U=aK-R,\quad V=[R,B],\quad u=c\cdot U,\quad Z_1=DU .
$$
This is exactly $v-fK$ of [S6 lines 562–586](../../../rounds/R22/strategy/strategy.tex#L562) with $v=K-R$. One can dispense with the transported strain coefficient here. Since $Da=-u/A$, $DK=MK$, and the derivative of $R$ is skew,
$$
 \begin{split}
 A\operatorname{div} U&=K\cdot Z_1-(MK)\cdot U+(u/A)|K|^2,\\
 D^2 U&=-\nabla u+(\nabla c)U-2(u/A)MK
                  -\frac{K}{A}\big((Dc)\cdot U+c\cdot Z_1\big).
 \end{split}
$$
For the first identity use $\operatorname{div}U=Ka$ and differentiate $B\cdot R$ by $K$. For the second differentiate $DU=MU+V-(u/A)K$ and insert $DV=-MV-\nabla u$ and $DM+M^2=\nabla c$.

At $r=4$ we have $U\in C^3$, $Z_1\in C^2$, coefficients of the divergence in $C^3$ and those of the second equation at least $C^2$. In $\operatorname{div}D^2U$, commuting the divergence to the right introduces only $j^1 U,j^1 Z_1$, by $[\partial_i,D]=\partial_iB\cdot\nabla$. Two $D$ derivatives on the first row require $D^3 U$ at worst. A single $D$ on the second handles it since $D\nabla u=\nabla((Dc)\cdot U+c\cdot Z_1)-M^\top\nabla u$. No transverse second derivative of $U$ occurs separately. This gives the bound for $\Delta u$ in S6.

Where field-line curvature $\kappa>0$, $N,L$ and $\kappa$ are $C^3$. Write $U=(u/(F\kappa))N+zL$. Solving the divergence row for $Lz$ and differentiating once gives the stated bound for $L(j^1z)$ by $j^2u,j^1U,j^1Z_1$. All coefficients used here are bounded after shrinking. A point of nonzero tangential strength derivative exists on the endpoint torus. Its entire $K$ orbit has the same property. The tangent direction perpendicular to $B$ is independent of $K$ since $A\ne0$. Thus the derivative of $F$ in that direction is nonzero, giving $\kappa>0$ and $Ls\ne0$ by force.

The three integrations by parts of [S6 lines 588–616](../../../rounds/R22/strategy/strategy.tex#L588) and [Q5 §5c](../../../rounds/R22/strategy/REVIEW.md#L122) are valid at these orders. The phase needs four derivatives of $s$ for $\Delta^2\varphi$. The localized unknowns for the Laplacian, transport and magnetic interpolation are respectively $u$, $j^1z$ and $j^1U$, of classes $C^3,C^2,C^2$. One may mollify the compactly supported tests for each fixed weight. On $|b(s-s_0)|<1/8$ the convexifying term contributes $2b\, ds\otimes ds$ to the Hessian up to bounded terms and $D^2\varphi$ along the magnetic field stays bounded because $Ds=0$. Thus the estimates keep constants independent of large $b$ once $t$ is sufficiently large. With $X=X_t(u)$ and weighted norms $D_*,Y_*$ of $j^1U,j^1 Z_1$ they give, up to exponentially small cutoff errors on the unknown side,
$$
 tD_*\lesssim X+Y_*,\qquad
 Y_*^2\lesssim D_*(X+Y_*)+tD_*^2,\qquad
 \sqrt{b/t}\,X\lesssim D_*+Y_*.
$$
Indeed $D^2 j^1U$ uses only the differentiated second row and the above commutator. Hence $Y_*\lesssim t^{-1/2}X$, and taking $b$ large then $t\to\infty$ gives $U=0$ near the point. This needs an open known side. Use compactness to get whole nearby $K$ circles in the patch. Then $R=aK$, $Ka=0$, and the two least periods and the sign near the boundary give $a=1$.

## Extending the patch

For nonzero relative phase speed every magnetic line crosses the patch since its projection to the quotient circle has nonzero speed. Along each line both $R(\Phi^B_t x)$ and $K(\Phi^B_t x)=D_x\Phi^B_t K(x)$ are analytic by [X165 disk §1](../../X165/disk_regularity.md#L11). This extends equality to the leaf even when all its lines close.

On an open zero-speed interval use [X162 geometry lines 35–44](../../X162/geometry.md#L35). Averaging gives $dA+(A/F)dp=0$ there. Two strengths on each leaf imply $dA=dp=0$. Therefore $J=\lambda B$ and $Y=B/F=K/A$ has a common return with identity differential. Here are the orders and closure check of [S6 lines 648–730](../../../rounds/R22/strategy/strategy.tex#L648), using its letters locally.

* $T$ is $C^4$, $k,N,L,V=kL,W=N/k,\lambda$ at least $C^3$. Indeed $T\log|B|=0$ and $\nabla_TT=\nabla\log|B|$. A zero of that gradient transports around the line, which would be straight. The torsion and $x,y,E$ are $C^2$, and $d,S$ are $C^1$. The two frame commutations involve at most $k''$ and a further derivative, and both brackets and Jacobi are classical.
* Integrating $[Y,W]=e^{-f}(2y/b)V$ with $[Y,V]=0$ over the common return gives $\oint y/b\,dl=0$. Substitution of $V\tau,V\log k$ in $d'=V(2y/b)$ gives $V\lambda=8xx'+8yy'+2xb=4E'$. This is constant on each orbit and integrates to zero. For $D_{\rm res}=V+\lambda T$, $[T,D_{\rm res}]=0$, and using $E'=0$ gives
$$
 D_{\rm res} E=2(yx''-xy'')+(-4E+b/2)y'+bxy=S'.
$$
  Constancy along $T$ uses $E\in C^2$. Integration gives $S'=0$. These steps require at most fourth derivatives of $B$.
* On $x^2+y^2>0$ one obtains $x'=-b/4+H y$, $y'=-Hx$, $(bH)'=0$ with the $H$ of S6. At an endpoint $x'\to-b/4\ne0$. Each such zero is isolated, and $y''=-Hx'$ there matches the adjacent constants by one-sided limits. Accumulation of endpoints would give both $x'=0$ and $x'=-b/4$. Thus one positive component would allow integration around the whole orbit with the same $bH$, contradicting the zero integral. Consequently $x=y=0$ and closure of each constant-curvature constant-torsion curve gives $\tau=\lambda/2=0$. The frame equations now make $L$ fixed, $Wk=k$, $Tk=Vk=0$, and the derivatives of position plus $N/k$ along $T,W,V$ are $0,0,V$. This fixes the perpendicular center, and $|B|/k$ is constant.

Thus the open interval has the fixed azimuthal field of S6, and $K=A Y$ is a unit rotation there. Its agreement on an open patch identifies it with $R$. Any remaining zero-speed leaves follow by continuity. The maximal interval of equality has no interior endpoint in the nonzero-pairing component. This proves the claimed propagation with no assumption on the order or distribution of speed zeros.
