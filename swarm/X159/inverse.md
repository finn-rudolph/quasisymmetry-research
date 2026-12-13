# Inverting the amplified transport

**Lemma I (CLAIM, exact internal checks).** At the pole of
[Lemma O](ordinary.md) the variable $z$ of [Lemma H](horizon.md)
must tend to zero. Also the pure $z$ line in Lemma H is impossible.
This argument uses only the same four lower equations with both
cubic harmonics allowed.

## Two regular equations without a size bound on the oscillator

Change $z$ here to the growing summand alone:
$$
 z=d_+ y c^2/n,\quad L=1/z,\quad f=n c m z=d_+ c^3/G,
 \quad W=w/z,\qquad C=In c .
$$
Keep $L,f,W$ instead of $z,z_c,w$ and keep $h$.
In particular $fW=\Pi y c^2$. Put
$$
 \lambda=1+2ncmv+n^2c^2(1-m^2),\quad
 \Lambda=4u-4-2a-\lambda,\quad
 \zeta=2u-2-2a-2\lambda+2C .
$$
The logarithmic derivatives under $\delta$ of $w,z$ are
$\Lambda,\zeta$, so $L,W,f$ have regular equations with factors
$-\zeta,\Lambda-\zeta,-2a-3\lambda+2C$. The ordinary polar
field uses the addition $-f/2$ to $\delta s$, plus the decaying
summand $-d_- c^3 m y/2$. The other polar components use no
oscillator. Include the direct cubic as
$$
 T_5=(-a_3+3c_3)c^5/(5G)
$$
in [X152's notation](../X152/transfer.txt). It is zero or has
logarithmic derivative $-5\lambda-2a+c\,r(h)$ with $r$ regular
at zero by the Laurent form. In particular the field is regular
near $h=0$.

Write $p_1=au-bv$ and $t_1=av+bu$. Use $N_{\rm all}$ for the
fifth-order residual including $T_5$. The exact decomposition is
$$
\begin{aligned}
 R&=R_b-3w/4+2(1+C)z(u-C),\\
 N_{\rm all}&=N_b+\tfrac4{15}(1+C)z[p_1-(2u-C)(u-C)] .
\end{aligned}                                                     \tag{1}
$$
Here $R_b$ is the unforced quartic with $w=0$, plus
$f[-8v-2b+(7nm-2I_2)c]$ and the full decaying addition.
In $N_b$ keep the signed lift of the original row evaluated using the
**changed** field, $T_5$, the full direct decaying addition, and
$$
 \tfrac{f}{15}\big[
 -64v+112mcn-16cI_2+112uv-148umcn+24uI_2c-32t_1
 +C(-60v+57mnc-4I_2c+(12b_{02}+6\,\mathrm{pp})c/n)\big].
$$
In particular both $R_b,N_b$ are regular without $w$ or $z$.
These identities follow by collecting the growing part of
[the formulas](hfull.py) with $C^2=-n^2 c^2$. For instance the
terms multiplying $z$ outside $p_1$ in the numerator of the second
row, after extracting $4/15$, are
$-(1+C)(2u^2-3uC+C^2)$.

Put
$$
 \mu=\zeta-\lambda-\lambda C/(1+C),\quad
 e=\Lambda-\mu-(2u-C)=2\lambda-2-C+\lambda C/(1+C),\qquad
 A_b=(\delta-\Lambda)R_b .
$$
By $\delta(u-C)=p_1-\lambda(u-C)$, the following equations hold:
$$
\begin{aligned}
 0&=L R_b-3W/4+2(1+C)(u-C),\\
 0&=S=(1+C)[p_1-(\Lambda-\mu)(u-C)]+L A_b/2,\\
 0&=M=N_b-2A_b/15+2e(3w/4-R_b)/15 .
\end{aligned}                                                     \tag{2}
$$
The second comes from $L(\delta-\Lambda)R/2$, the third from
$N_{\rm all}-2(\delta-\Lambda)R/15$ using (1).
Although $w$ may have a pole, $e$ is in the ideal $(c^2,cmv)$.
The products $c^2w=\Pi c y^2(u^2+v^2)/n$ and
$cmv w=\Pi c^2 yv/n$ are regular. This is why $W$ can replace $w$
in the whole argument. The change of charts is rational on the
open set. We take its irreducible invariant image closure near
the origin with these regular coordinates.

## Reaching the reciprocal section

Suppose first that $z$ has a pole or a nonzero residue over generic
$k$. By [Lemma M](moments.md) and the pole of $G$, we have
$$
 u,v,a,b,s,c,y,h,W,f,T_5\ \longrightarrow\ 0 .
$$
For $T_5$ this uses the disappearance of $B_5$ in that proof.
The limit of $L$ is either zero or a constant times $m^2$,
since the leading factors of $G$ and $kX$ are constants after
removing their clock powers. Thus taking $m=0$ on the residue
curve puts the origin of this chart in the closure.
Alternatively, if the finite chart contains the pure $z$ line,
move along its nonzero part into this chart. There $W=f=T_5=0$
by the change of coordinates and (1) of Lemma H, and $L$ varies
freely. Again the origin belongs to the closure.

Use [the quotient construction](section.md#why-a-positive-formal-curve-must-exist)
for negative eigenvalues with $c$ of logarithmic rate $-1$.
We obtain a reduced invariant curve through the origin, since
$m=0$ is a proper section. On it $m=L=0$ by their positive rates,
$c=0$ by the norm identity, and $h=0$ since the clock is stationary.
Also $W=8u/3$ by (2). Thus we need only the field on
$u,v,a,b,s,y,f,T_5$ and the two rows
$$
                   (a-2u)u-bv=0,\qquad N_b-2A_b/15=0 .         \tag{3}
$$
The spectrum is as in Lemma H with the $-4$ slot replaced by $-3$.
Write $\delta t=-t$ again. The free slots in half-integer series
are $u_1=X_1,v_1=V_1,y_2=Y,b_2=B,f_3=F,b_{7/2}=J$.
The $T_5$ slot at exponent five is solved by the second row.
At exponent two the first row gives $V_1^2=3X_1^2$.
[hinv.py](hinv.py) builds (3), with $f,T_5$ called z,K.
[invseries.py](invseries.py) runs the unique coefficient recursion
through power eight, including the following rational bases
([transcript](invseries.txt)):

* $X_1=1$ gives the unit ideal.
* $X_1=V_1=0$, $Y=0$ forces $F=J=B=0$.
* $X_1=V_1=0$, $Y=1$ forces $F=J=144B^2+d_{\rm prof}^2=0$.

Consequently the curve must have the polar part (H2) of Lemma H
and $f=W=T_5=0$. Indeed substitution satisfies the field and rows
with those slots and the recurrence is unique at all higher orders.
In particular the closure contains this curve at any finite $y$.

## Moving point test on the reciprocal section

Take $y=1$ or $2$ with $\delta y\ne0$, and fix it on approaching
open points by small flow time as in [X153 L](../X153/lifts.md).
Write $D=d_{\rm prof}$ for the profile in this test and use
$$
 a_0=Dy/12,\quad
 (a,b,s)=(a_0+A,j(a_0+B),j[-a_0(1+2a_0)+S_0]),\qquad
 (u,v)=(U,-jV).
$$
Take the normal size $\epsilon$ to be the largest magnitude of
$A,B,S_0,U,V,f,T_5,c$. Use a subsequence and denote division by
$\epsilon$ followed by taking limits by a prefix $q$. We have
$c=o(\epsilon)$ by $c^2=m y(U^2-V^2)$. Also $R_b=O(\epsilon)$
since it vanishes at zero normals for every $m,L,h$. Therefore
$$
 qW=8qU/3,\qquad (qU)(qf)=0.                                  \tag{4}
$$
In particular the limiting normal vector in the seven slots other
than $c$ is nonzero.

Use the linear parts of $S,M,\delta M,\ldots,\delta^4 M$ at
$m=L=c=h=0$. The determinant on the six columns omitting $f$,
up to a nonzero rational factor, is
$$
 D^5(4D+3)\,P_y(D),
$$
and that omitting $U$ is proportional to $D^5 P_y(D)$, where
$$
\begin{aligned}
 P_1&=(D+12)(39665D^3+470523D^2-550350D-31590),\\
 P_2&=(D+6)(158660D^3+941046D^2-550350D-15795).
\end{aligned}
$$
These two univariate polynomials are coprime. The moving condition
is included in their displayed linear factors. See
[invrank.py](invrank.py) and [values](invrank.txt).
This contradicts (4) except for $D=0,-3/4$.

For the two special tests take $y=1$ and the jets of $S,M$.
Here are precise truncation rules for [invnorm.py](invnorm.py).
The normal ideal is invariant for all $m,L$, with each base
derivative retained. The decaying terms of $R_b,N_b$ are in
$c^2(u,v,c)$ locally at the curve or of even higher normal order.
The $e$ term in $M$ starts at degree three. The $c\,r(h)T_5$ part
of the cubic equation and any terms in $c$ times the normal ideal
can be omitted for a comparison modulo $o(\epsilon^2)$. This is
an invariant error ideal since $c$ has a multiplicative derivative.
Thus for the quadratic tests one may use
$$
 S=p_1-2u^2+L A_b/2,\qquad M=N_b-2A_b/15 .
$$
Indeed the difference in $S$ is in that error ideal, even when
$a_0\ne0$. The distinction between the clock sign and $j$ in
higher products containing $c$ has the same property. The code
[gq.py](gq.py) builds the required lifted terms using $f$ as a
coordinate. The normal implementation uses x for $L$, z for
$f/j$, H for $T_5$.

### $D=0$

The limiting linear system gives $qA=-13qU/10,\ qT_5=0$.
Project the jets of orders zero through seven off **all** columns
of their linear parts, including the $c$ column, uniformly in
$m,L$. More explicitly, take the span over the rationals of the
constant columns multiplying each monomial in the two base variables
and profile constants in each linear column. This has dimension
three. Apply a constant matrix annihilating it before division by
$\epsilon^2$. The resulting quadratic rows evaluated at
$m=L=c=0$ must vanish on the limiting direction.
[Exact computation](invnorm.txt) gives, suppressing $q$ and writing
$F=f/j$,
$$
 F^2=9U^2/100,\qquad V^2=-3U^2.
$$
By (4) we obtain $F=U=V=0$. The same rows now include
$B^2+B S_0=0$ and $4B^2+4B S_0+S_0^2=0$. Thus all slots vanish.

### $D=-3/4$

By the linear system and (4) we have $qU=qV\ne0$ and $qf=0$.
Let $\Delta=U-V$. Here $\Pi\ne0$ since $qW\ne0$. From the
identities of the chart,
$$
 c=\Pi y^2 L(U^2-V^2)/(n W)=o(\Delta),\qquad
 f=\Pi y c^2/W=o(\Delta).
$$
Here $\Delta$ cannot vanish at open points, and $V$ is comparable
to $\epsilon$. The linear parts of the two jets of orders zero
through five admit the following kernel vector **for every** $m,L$,
with $V=U=1$ and $c=f=T_5=0$:
$$
 A=-5/4+m(I_2^2-3j b_{11}),\quad B=A+2,\qquad
 S_0=3/16+m(I_2^2-3j b_{11})/4.
$$
The columns $A,B,S_0,T_5$ have full rank at the origin in $m,L$
by the preceding minor test (the $U,V$ columns agree up to sign
in the first row, which vanishes on the four specified columns).
Thus the actual vector differs from $V$ times the displayed
vector by $O(|\Delta|+|V|^2)$ uniformly in the base parameters.
In $S,\delta S$ the columns on those four slots vanish at $L=0$,
so the associated errors are $o(|\Delta|+|V|^2)$.

Now [invodd.py](invodd.py) gives the two rows modulo this last
error ([transcript](invodd.txt)):
$$
              -\Delta/16-4V^2=0,\qquad 3\Delta/16+8V^2=0 .
$$
Equivalently $\delta(U-V)=(a+b/j-\lambda)(U-V)$, so $a_0\Delta$
has leading rate $-3$ whereas $V^2$ has rate $-2$.
The coefficient matrix is invertible, impossible after dividing by
the larger of $|\Delta|,|V|^2$. This finishes Lemma I.
