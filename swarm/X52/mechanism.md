Last updated 2026-11-27 14:30 by X52

# Why stage 10 localizes at a crossing

## 1. The two quotients

Work over characteristic zero. In vacuum, use the invariant crossing jets of M40 and the polynomial residual
$\Phi_j=[\Delta(u\cdot\nabla|\nabla\chi|^2)]_j$. At stage 9, let $y$ denote an invariant jet and let
$\widetilde y$ run over the invariant stage-9 family with the same levels through 6, including the seven
still untested even level-9 coordinates. In this family the stage-10 rows are $b+A a$ in a
12-dimensional even row space $W_{10}^{+}$, where $b=\Phi_6(y)$ for a chosen representative. Set
$$
D_{10}=\operatorname{coker} A,\qquad o_{10}=[b]\in D_{10}.
$$
The class is invariant under the indicated fibre motions. Its vanishing is equivalent to stage-10 extension
**with levels through 6 held fixed**. Fixing levels 7–8 as well gives a different test.

Write $M=[C\mid D]$ for the odd stage-9 Jacobian in the 28-dimensional row space $W_9^{-}$.
$D$ has columns $c_P,c_u$ for the two odd second-jet coordinates $P,u_{11}$. Put
$Q_9=W_9^{-}/\operatorname{im} C$, let $p_9$ be the row quotient, and set $S=p_9D$.
Then $\Pi=\ker S$, the image of $\ker M$ in the two odd second-jet coordinates.
The Frenet displacement of those coordinates is
$$
v=(q+4hs,-q+(g-4h)s),\qquad q=\partial_x^2 u_z(0),\qquad v_P+v_u=gs.
$$
M40 Lemma 1 gives these numbers. M63 gives the full odd re-centring vector $\xi$ with
$M(\widetilde y)\xi(\widetilde y)=R\Phi_6(\widetilde y)$, where $R$ differentiates the degree-six
polynomial by $z$, puts the result in the stage-9 rows and is zero in stages 4–8. The normalizing
rotation acts on a previous homogeneous residual of value zero. The identity holds before extension.
The even level-9 stream block fills the three $z$-free stage-10 rows. Consequently extension with
levels through 8 fixed is exactly the vanishing of the **whole** $M\xi$. [M40, Lemma 1 and Theorem 2](../M40/theorem.md) · [M63, §§2–3](../M63/result.md) · [d23b8cb5](../../knowledge/graph/d23b8cb5.md)

**Statement.** On each of the three strata in §2, there is a fibrewise linear map
$$
\lambda_{10}:D_{10}\longrightarrow Q_9,\qquad
\lambda_{10}(o_{10})=S v.
\tag{1}
$$
It factors through projection onto the stage-10 rows of $z$-exponent at least two, modulo the projected
image of $A$. On the $s=0$ face off $\Omega_0=0$, that projection can be reduced further to three
functionals. If $C_8$ is the odd nuisance block on the earlier rows, then
$$
\operatorname{im}\lambda_{10}
  =\ker\!\left(Q_9\longrightarrow\operatorname{coker} C_8\right).
\tag{2}
$$
The map and the rank formula are pointwise even at rank drops. In charts of constant ranks they describe maps
of vector bundles.

**Proof on the supplied strata.** Let $Z\subset W_9^{-}$ be spanned by the three $z$-free stage-9 row
vectors $e_{500},e_{320},e_{140}$ and $e_{311}-e_{131}$. The jet-specific inputs are $Z\subset
\operatorname{im}C(\widetilde y)$ and $\operatorname{im}(M(\widetilde y)-M(y))\subset Z$ throughout
the family. They are verified stratum by stratum in §2. Thus the odd row quotient and $S$ are
constant throughout the family. On applying that quotient to re-centring one obtains
$p_9 R(b+A a)=S v$ for every $a$. Since $v$ depends on the 3-jet, $p_9 R A=0$, giving (1).
The $z^0$ input rows are killed by $R$, and the $z^1$ input rows reach only the three $z$-free
row vectors in $Z$. This proves the required factorization. The image of $R$ is the entire
stage-9 row summand. Projection onto the rows of stages 4–8 sends $\operatorname{im}C$ onto
$\operatorname{im}C_8$ since the level-8 columns vanish on the earlier rows. Taking the quotient by
the stage-9 row summand gives (2). [M96, §§0–3](../M96/theorem.md) · [M101, verdicts 1–3](../M101/REVIEW.md) · [M103, verdicts 1–3](../M103/REVIEW.md)

In particular $\operatorname{rank}\lambda_{10}=\dim Q_9-\dim\operatorname{coker} C_8$. Equivalently,
the only covectors of $Q_9$ invisible to the transfer are odd left relations supported entirely
on the earlier rows. This makes M96 Corollary 4's rank hypothesis a lower-stage test once
$\operatorname{rank} C=26$. A pivot presentation of $S$ is a Schur complement, and
$\operatorname{rank}M=\operatorname{rank}C+\operatorname{rank}S$. With rank $C=26$, the familiar
matrix $S$ is $2\times2$. Its invertible stratum excludes $S v=0$ when $gs\ne0$. At rank one,
a left-kernel relation of $S$ gives a homogeneous relation on the transferred functions, and a
nonzero row gives M40's displacement test up to a nonzero factor. At rank zero all transferred
values vanish, with the rest of $o_{10}$ still to test. In particular $L F=0$ on $E_T$ works
also at rank zero. The homogeneous relation from rank one is nontrivial when the corresponding
covector has nonzero transfer. [M96, Corollaries 2–4](../M96/theorem.md) · [Standard linear algebra](standard.md#linear-algebra-and-schemes)

## 2. The parameter strata and the functionals they read

Use the following conventions for the stage-10 even row covectors, with brackets denoting coefficient
extraction and $H=h+2s$:
$$
\begin{aligned}
l_1&=[xz^5],& l_2&=[xyz^4],\\
l_3&=3[x^3z^3]+[xy^2z^3],&
l_4&=[x^3yz^2]+[xy^3z^2]-12H[x^3z^3],\\
l_{5o}&=[x^3y^2z]+2[xy^4z]-2H([x^3yz^2]-[xy^3z^2]),&
\widetilde l_5&=2240hs\,l_{5o}-\Omega[x^3z^3].
\end{aligned}
$$
Write $F_i=l_i(b)$ for $i\le4$, $G=[x^3z^3](b)$, and $F_5=\widetilde l_5(b)$.
M63 also displays $l_5=\widetilde l_5/(2240hs)$ when $hs\ne0$.
$\Omega$ is the polynomial in the parameters and 3-jet in M63 §5. This convention for $F_5$
is the one used in the shear residue below. [M63, §5](../M63/result.md)

### The torus $hgs\ne0$

The odd level-8 block has the constant three-row pivot and fills $\langle e_{500},e_{320},e_{140}\rangle$.
The odd level-7 harmonic column hits $960s(e_{311}-e_{131})$ modulo those rows. Derivatives of $M$ along
each even free direction of levels 7–8 land in $Z$. Those are the three inputs of M96 Lemmas 1–2.

On the even side, the top stream block has rank 3 and the five lower free directions have rank 4
modulo it. The four pivots on $z$-type rows come from a level-8 harmonic direction, a level-8
stream shear, the completed mixed harmonic direction and the completed level-7 direction. Their
leading coefficients in the M63 basis are $2688s,-336g,1680h,2240hs$. In $z^{\ge2}$ only the
last two columns have leading terms. This proves the projected image has rank 2 using the M63
columns, so the four $l_i$ for $i\le4$ form its annihilator. The full obstruction has dimension
5, with the additional direction read by $F_5$. [75e0c575](../../knowledge/graph/75e0c575.md) · [f306189d](../../knowledge/graph/f306189d.md) · [M63, §§2, 4–5](../M63/result.md)

In coordinates, for any $\kappa\in(\operatorname{im}C)^\perp$ one has
$\kappa_{500}=\kappa_{320}=\kappa_{140}=0$ and $\kappa_{311}=\kappa_{131}$.
The covector $\kappa R$ has $l_1,\ldots,l_4$ coefficients
$(5\kappa_{104},4\kappa_{113},3\kappa_{122},2\kappa_{311})$ by the row labels and the factors from
$\partial_z$. Matching the $[x^3z^3]$ coefficient gives
$\kappa_{302}=3\kappa_{122}-8H\kappa_{311}$. With a basis of the odd left kernel, (1) is
$Sv=L(F_1,F_2,F_3,F_4)^{\mathsf T}$ with those coefficients in $L$.
Thus the four common zeros force $E_T=\{v\in\Pi\}$ without a rank assumption. On $E_T$
where $\operatorname{rank}L=2$, the four values already lie in a two-dimensional kernel.
Their two coordinates and the fifth test $F_5$ suffice for extension. The exact
count of coordinates here concerns the row map. Independence of the resulting functions
as equations on the cover is a separate dimension question. [6cde18ab](../../knowledge/graph/6cde18ab.md) · [2755f7f2](../../knowledge/graph/2755f7f2.md)

### The face $s=0$, $hg\ne0$

The harmonic odd column loses its $s$-pivot. The completed stream combination
$o7_1+6o7_2-20o7_3+6o7_4$ reaches $-1920h(e_{311}-e_{131})$ modulo the $z$-free block.
The free level-7 direction switches to $e7_0$ and the changes of $M$ still land in $Z$.
The pure $z$-row formula, obtained by applying $\kappa$ to re-centring at $y$, is
$$
q\,\kappa(c_P-c_u)=5\kappa_{104}F_1+4\kappa_{113}F_2+3\kappa_{122}F_3
 +2\kappa_{311}F_4+3(\kappa_{302}-3\kappa_{122}+8h\kappa_{311})G.
\tag{3}
$$
This formula uses only $h\ne0$ for the odd column span. M101's additional span of
$e_{311},e_{131},e_{302}-3e_{122}$ in $\operatorname{im}C$ holds where
$\Omega_0=-13440h(e3_1-3e3_2+20he3_3)\ne0$. It leaves only $F_1,F_2,F_3$ in (3).
Thus for $q\ne0$ those three zeros force $(1,-1)\in\Pi$, the condition defining $E_A$.
The full even obstruction on this chart still has dimension 5, read by
$(F_1,F_2,F_3,F_4,G)$. With transfer rank 2 the residual tests are one coordinate of
$(F_1,F_2,F_3)$ in the transfer kernel, plus $F_4$ and $G$. At $\Omega_0=0$ the even rank
drops to 6 and $l_{5o}$ supplies a sixth obstruction, while (3) still applies. [634ee970](../../knowledge/graph/634ee970.md) · [M101, verdicts 1–6, 8–9](../M101/REVIEW.md) · [f306189d](../../knowledge/graph/f306189d.md)

### The wall $g=0$, $hs\ne0$

The original odd level-7 harmonic pivot is still available. The new even free direction $k_0$
in §4 changes $M$ only on row 500, so $Z$ and the factorization survive. The projected even
block in $z^{\ge2}$ still has rank 2, with the same four annihilators (M103's minor is
$15052800h^2s$). The same transfer ranks and coordinate formula as in (1) apply pointwise, with
$$
v=w(1,-1),\qquad w=q+4hs=-2e3_3,\qquad w S(1,-1)^{\mathsf T}=L F.
$$
Consequently the first four common zeros on the wall lie in
$V\cup P=\{w=0\}\cup\{c_P-c_u\in\operatorname{im}C\}$. This uses no simple-zero hypothesis on
$g$. The extra even direction takes over the lost $g$-pivot on $[x^5z]$ if $\kappa_6\ne0$.
At $\kappa_6=0$ that pivot is lost, $[x^5z]$ is an extra functional in the full even obstruction,
and the projection continues to discard it. [53994033](../../knowledge/graph/53994033.md) · [M103, verdicts 1–5](../M103/REVIEW.md)

## 3. From the local map to the two field containers

For a field in Theorem 1 the real crossing jet is invariant, has $g\ne0$, and the Hessian test gives
$g(g-4h+4s)>0$. M40's re-centring necessity uses the full stage-10 extension and applies also at
$h=0$. It gives $E_T(\mathbb R)$ when $s\ne0$. This step needs no density or extension of
the four-row identity onto $h=0$. At $s=0$, the proved finite results (ii-a), second target,
and (ii-b) force $\mathrm{nr2}\ne0$ for the jets of a field. The reason is that $\mathrm{nr2}=0$
would force $n_2=s_1=n_3=0$ and trigger Lemma F and the Killing contradiction. This establishes
the failure of the (ii-a) first target at such data at each stage $L\ge10$. It gives the conditional
exclusion in 30948700 when the first target is assumed. The accepted dictionary $q=2\,\mathrm{nr2}$
on the face makes $q\ne0$, so full re-centring also forces $E_A(\mathbb R)$. This gives 4fdfb117
with only the two proved finite inputs. A field's data must be in the respective projected real
container at every crossing, within its elliptic region. The formula (3) sharpens the finite
jet test on its chart and is unnecessary for this field implication. [Container theorem, §§1–2 and SR1–SR2](../../rounds/R10/container_theorem.md) · [30948700](../../knowledge/graph/30948700.md) · [4fdfb117](../../knowledge/graph/4fdfb117.md) · [6394de0d](../../knowledge/graph/6394de0d.md)

## 4. The shear degeneration and a single residual column

The even stage-9 system on M94's fixed-free-coordinate chart is affine in the 14 high
coordinates of levels 6–8. Call it $b_9+A_9 y_{\rm hi}=0$, with coefficients depending on the
low jet and parameters. Here $A_9$ denotes the whole 28-by-14 even matrix of M94, distinct from
the level-9 columns in §1. The shear $\delta u=x^n e_y$ admits the level-$(n+2)$
compensation in M94 Fact 2. The coefficient of $x^n z$ in its first relevant variation
of $u\cdot\nabla |B|^2$ is $\partial_{yz}|B|^2+2h=g$. Applying $\Delta$
gives the shear pivot $n(n-1)g$ on $x^{n-2}z$. The $y$ part is a $z$-free row
that can be absorbed by the top stream block. This explains both the appearance of $g$ as
a pivot and the transfer to the next generation when $g=0$. The identities identify the
corresponding coordinates for $n=4,5,6$ and give
$$
A_9(0)k_0=0,\qquad A_9(0)k_1=\kappa_6 e_{401},\qquad
A_9(g)k(g)=O(g^2),\quad
k(g)=k_0-\frac{30g}{\kappa_6}k_1+3hg\,e8_3 .
\tag{4}
$$
Here $e_{401}$ is the row vector of stage 9, $k_0=e7_1-(6e3_3+3h^2)e8_3$, and $k_1$
has coefficient 1 on $e6_2$ with the compensations in M94. The last identity holds on the
$\kappa_6$-unit chart. The $30g$ shear row and the wall column $\kappa_6$
are the two data that prescribe the first-order correction of $k_0$. [M94, Fact 2 and derivation](../M94/theorem.md) · [M94, verdict 4](../M94/REVIEW.md) · [68342c39](../../knowledge/graph/68342c39.md)

The following Schur-complement calculation is an alternative to tracking the last
singular vectors in 0d44ccda. Suppose $h,s,y_{\rm lo}$ converge, $\kappa_6$ is a unit at the
limit and $A_9(0)$ has rank 13 there. Choose the 13 coordinate columns excluding $e7_1$
and denote their domain inclusion by $J$. They are independent at the wall since $k_0$
spans the kernel and has $e7_1$-coordinate 1. Write $y_{\rm hi}=Jx+t k(g)$, so $t=e7_1$.
Use a nonzero 13-row minor of $A_9J$ to eliminate $x$ and let an overbar denote the resulting
15 residual rows. Equation (4) gives the exact reduced system
$$
g^2 t\,r(g)=-\overline b_9(g),\qquad
r(g)=\overline{A_9(g)k(g)/g^2}.
\tag{5}
$$
All its coefficients are regular in the limiting low coordinates on this chart. Over the reals,
the non-degeneracy $\sigma_{\min}(A_9)\gtrsim |g|^2$ is equivalent along a convergent arc to
$r(0)\ne0$. Indeed the bounded row and column operations of the Schur complement give a
uniformly invertible 13-column block and the last column $g^2 r$. The standard singular value
bounds under invertible factors give comparability. This identifies the hypothesis as a
single divided-column test. It gives a coefficient limit for $g^2t$ by (5) using any component
of $r$ nonzero at the limit. The other coordinates in the adapted chart remain bounded.

When $\overline b_9(0)\ne0$, the limit of $g^2t$ is nonzero, and (4) gives the secondary pole in
$e6_2$. When $\overline b_9(g)=O(g)$, $t=O(g^{-1})$, and the bounded representative $Jx$
converges to a stage-9 jet on the wall. The equality $\overline b_9(0)=0$ alone is only a statement
about the limit. Lemma L's left-kernel limit is the annihilator of the 13 wall columns and the
one extra residual column $r(0)$ in this chart. The last of the 15 wall compatibility
conditions is equivalent to the vanishing of the scalar along $r(0)$.
[0d44ccda](../../knowledge/graph/0d44ccda.md) · [M94, verdicts 5–6](../M94/REVIEW.md) · [Standard perturbation and limits](standard.md#estimates-and-lifts)

The exact U35 calculation concerns the variation of the stage-10 obstruction along $k(g)$. On
stage-9 zeros the first four $F_i$ have derivative $O(g^2)$ along $k(g)$ after localizing
at $\kappa_6$. The apparent order-$g$ term $400gP_3$ in $[x^3z^3]$ belongs to
$g(g,E_5(0,1,0))$. For the polynomial fifth functional,
$$
d_{k(g)}F_5
 =2240hs\,g\,\frac{3600P_5}{\kappa_6}+O(g^2).
\tag{6}
$$
The $O(g^2)$ here holds on the stage-9 variety and hence for bounded low coefficients on the
chart. The pure $[x^5z]$ row can have a nonzero order-zero term. It is discarded in this
obstruction presentation as well as by the odd row quotient. This accounts for the first-order
footprint on $[x^3y^2z]$ among the rows the obstruction functionals read.

For $t=O(g^{-1})$, the first four limits agree with those on the bounded representative.
When $gt\to c'$, (6) adds $2240hs(3600P_5/\kappa_6)c'$ to its fifth limit. For
$g^2t\to C\ne0$ and nonzero $P_5$ at the limit, the fifth has a simple pole with
$g F_5\to2240hs(3600P_5/\kappa_6)C$. This calculation explains the two conditional
asymptotics using exact identities. It does not classify arcs where the rank or unit hypotheses
fail, or prove the characteristic-zero emptiness of $Z_0$. The observations on 21, 28, 1 and
20 half-arcs (two classes, one higher pole and unresolved) are numerical. In the odd quotient a
class-1 end can retain a finite $k_1$ shift since $M$ kills the divergent $k_0$ change in the
quotient but need not kill the $k_1$ change. This accounts for M103's choice of reference point
for its numerical comparisons. [13108f34](../../knowledge/graph/13108f34.md) · [319e2825](../../knowledge/graph/319e2825.md) · [b5b9aa4b](../../knowledge/graph/b5b9aa4b.md) · [M103, verdict 8](../M103/REVIEW.md)


## 5. Why stage 10 is the first vacuum threshold

The vacuum symbol at level $n$ has the planar stream part of dimension $n+1$, and four harmonic
directions from $\chi=f(x,y)+z k(x,y)$, with $f,k$ harmonic of degrees $n,n-1$. The two
harmonic directions of each parity and the stream monomials give
$\lfloor n/2\rfloor+3$ even and $\lfloor(n+1)/2\rfloor+2$ odd directions.
The compatibility polynomial of stage $L$ has degree $L-4$. The $b+c$ odd monomials
$x^a y^b z^c$ are the even-system rows at the crossing. For each $j=b+c$ there are $j+1$
terms, giving $k(k+1)$ even and $m^2$ odd rows, for
$k=\lfloor(L-3)/2\rfloor$, $m=\lfloor(L-2)/2\rfloor$.
The kernel counts are a consequence of the symbol description. The ranks after putting
the stages together require the column identities or measurements. [M63, §2](../M63/result.md) · [M100, prior-art §§2–3 and review verdicts 1–2](../M100/PRIOR_ART.md) · [f04ab334](../../knowledge/graph/f04ab334.md)

| Stage | Even coordinates and rows | Odd coordinates, including the displacement coordinates, and rows | What the count uses |
|---|---:|---:|---|
| 8 | $26,\ 16$ | $26,\ 19$ | Before the square reduction. Rank $C_8=19$ is measured. |
| 9 | $33,\ 28$ | $32,\ 28$ | Five even free directions and four odd idle directions are supplied by the high columns. This leaves $28$ against $28$ in each sector. |
| 10 | $40,\ 40$ | $39,\ 44$ | The even extension has exactly five obstructions on the torus by §2. Four odd idle directions give a measured odd excess of nine equations. |

In stage 9 the even four-plus-one directions are the top-level kernel and the previous harmonic
direction, with compensation. Their odd counterparts supply the upper rank bound
$\operatorname{rank} C\le26$. Equality and the odd stage-10 ranks $33,35$ have the scope of
their measurements. X39 gives the five **sliding** even fibre directions at all later stages
in the indicated chart, without a global rank statement about directions that move the lower
levels. Summing the row and column counts with the idle counts gives M100's excess cubics.
The five even stage-10 obstructions have an exact proof independent of extrapolating those
cubics. The even and odd square counts come apart at $g=0$ when the new even shear direction
joins. [bcdabf6c](../../knowledge/graph/bcdabf6c.md) · [eaaacfba](../../knowledge/graph/eaaacfba.md) · [049269e1](../../knowledge/graph/049269e1.md) · [M100 review](../M100/REVIEW.md)

There are three distinct readings of the threshold. In the line model the reduced stage-9 (i)
problem is generically a nonempty finite cover, of generic degree 536 (M68, accepted in
outline). Thus the stage-9 **exclusion** is already false generically over the complex
parameters in that model. Stage 10 is the first subsequent stage, and its generic validity
is proved by the separate exact result fc3ae9bc. Structurally, the five obstructions on a
three-dimensional reduced cover suggest a margin of two. On the rank-two transfer chart
the same margin is three residual equations on the expected one-dimensional $E_T$.
The identity proves localization even without that count. Actual emptiness on the
exceptional parameter set or inside the real container needs additional input. [13abce5a](../../knowledge/graph/13abce5a.md) · [fc3ae9bc](../../knowledge/graph/fc3ae9bc.md) · [R11 strategy, §§4–5](../../rounds/R11/STRATEGY.md)

## 6. Pressure and what the dimension test needs

### Infinitesimal re-centring in the Cartesian pressure system

Use M35's pressure normalization, with $C(p)\ne0$,
$$
\nabla\times B=-P(\psi)u-\ell(\psi)B,\qquad
|B|^2u=B+\nabla\psi\times B,\qquad
\nabla\cdot B=B\cdot\nabla\psi=u\cdot\nabla |B|^2=0.
$$
The Cartesian filtration includes the quasisymmetry row $Q=u\cdot\nabla |B|^2$
at its M19 order. At a crossing in the normalized frame $B_0=u_0=e_z$ and
$\nabla\psi(0)=0$. A stage-$(L+1)$ jet whose stage-$L$ truncation is invariant
produces an infinitesimal re-centred stage-$L$ jet over the dual numbers.
Indeed translation by $\epsilon e_z$ uses one extra coefficient in every retained
equation and preserves its vanishing modulo $\epsilon^2$. The equations, including
$Q$, are covariant under the Frenet rotation. The order-one part of $B\cdot\nabla\psi=0$
gives $\nabla^2\psi(0)e_z=0$, so $\nabla\psi=0$ still holds at the displaced
base point to first order. The profile Taylor centres have zero derivative.
At an invariant crossing, $|B|$ and the curvature magnitude are even in field-line
arclength, since the half-turn reverses the field and preserves these scalars. Thus
the normalizing rescalings are stationary to first order. These statements use the
invariant low jet and apply equally when only the truncation is invariant.
Projection to the odd tangent space retains the two odd coordinate velocities.
Consequently $v^{\rm p}\in\Pi_L^{\rm p}$. The pressure Frenet velocity from
6770bf8b is $(q_v+4hs,-q_v+(g_0-4h)s)$, where $q_v$ is the $xx$-derivative
of the $z$-component of the witness rescaled by $c(\psi)$ with $c'/c=\ell$
and $c(\psi_c)=1$. Its entries sum to $g_0s$ in the physical
normalization. This argument is for the Cartesian jet system. The corresponding
pcross coordinate signs and $q_v=2\,\mathrm{nr2}$ remain dictionary checks.
[M35, §0](../M35/theorem.md) · [M19, setting and Lemma 1](../M19/theorem.md) · [6770bf8b](../../knowledge/graph/6770bf8b.md) · [X46, verdicts 4 and 12](../X46/REVIEW.md)

### The pressure top columns at a crossing

The following calculation gives the pressure analogue of the first-generation vacuum
block in the Cartesian equations. Use the corrected residual $\Phi$ of M19, with
physical $p$ and witness $u_{\rm phys}=C(p)u$. At an axis-type point $P_0=C(p_c)\ne0$.
Changing from $p$ to $\psi$ is invertible on finite jets there. At level $n\ge3$,
fixing the profiles, a symbol perturbation is
$$
\delta B=\nabla(f+zk),\qquad \delta\psi=\zeta(x,y),
$$
with $f,k$ planar harmonic and $\zeta$ homogeneous of degree $n$.
This follows from M19's top block where $\nabla p(0)=0$ and
$u_{\rm phys}(0)=P_0 e_z$. Profile Taylor variables carry even parity.
At an invariant jet the half-turn preserves $F,p$ and reverses $B,u_{\rm phys}$
in the sense of their pullbacks. The residuals $E_1,E_2$ also reverse, so
$(B\cdot\nabla)E_2-B\cdot\nabla\times E_1$ is even. Thus M19's corrected $\Phi$
is odd, by identity (I2), giving the same row-parity count as in §5.
The stage-$(n+1)$ transfer of this perturbation is
$\mathcal C_{n+1}(\delta E_1,\delta E_2,\delta Q_{\rm phys},\delta E_3)$ by M19
Lemma 1(e), using the degree-$(n-1)$ entries of the first three residuals.

In the normalized frame put $F=|B|^2$. The first jet has
$\nabla F(0)=2e_x$, $\partial_z B_1=e_x$ and $\partial_z u_1=e_x$.
The last equality uses $\nabla^2\psi(0)e_z=0$ and $\partial_z F(0)=0$.
For the symbol perturbation one has
$$
\begin{aligned}
\delta u_{n-1}&=\delta B+\nabla\zeta\times e_z-2k e_z,\\
\delta F_{n-1}&=2k,\qquad \delta F_n=2B_1\cdot\delta B .
\end{aligned}
$$
Thus $\partial_z \delta u_{n-1}=\nabla k$, the $z$-derivative of the degree-$(n-1)$
current variation is $(P_0+\ell_0)\nabla k$, and the divergence variation vanishes.
For the normalized $Q$, the three terms differentiating its degree-$(n-1)$ variation
give
$$
\partial_z(\delta Q)_{n-1}
 =\nabla k\cdot 2e_x+e_x\cdot\nabla(2k)+\partial_z^2(2B_1\cdot\delta B)
 =8 k_x .
$$
The physical $Q$ has the same formula multiplied by $P_0$.
In $\partial_z\mathcal C_{n+1}$ the Laplacian therefore kills the $Q$ term, the curl
kills the current term, and the divergence term is zero. The top image is $z$-free.
It fills all $z$-free rows in each parity by the stream transfer of M19 Lemma 2,
using $w=2e_y$ and $\delta p_n=P_0\zeta$ at the crossing. Thus the odd
level-8 and level-9 images have ranks 3 and 4 respectively. The proof uses
the Cartesian pressure normalization and the symbol and residual of M19.
It supplies the top block, without asserting that the lower odd columns absorb
pressure fibre motion as in §1. [M19, Lemmas 1–2](../M19/theorem.md) · [67e22ac9](../../knowledge/graph/67e22ac9.md)

In particular the newest block has three idle odd directions, so the Cartesian pressure
matrices of the stated shape satisfy $\operatorname{rank} C_9^{\rm p}\le27$
and $\operatorname{rank} C_{10}^{\rm p}\le34$. Their cokernel dimensions
$k_9^{\rm p},k_{10}^{\rm p}$ are at least 1 and 10 respectively.
At a stage-10 jet the pressure velocity is already compatible with stage 9 by re-centring.
The section $S_{10}^{\rm p}v^{\rm p}$ then lands in the kernel of
$Q_{10}^{\rm p}\to Q_9^{\rm p}$, the quotient by the new-row summand. The rank of
that kernel is $k_{10}^{\rm p}-k_9^{\rm p}$. If the stage-9 rank is at least 26
on the stratum under consideration, this number is at least 8. This is a sharper
conditional count than using 37 potentially independent columns at stage 10. A pointwise
bound on the rank of the Jacobian of the resulting section along its zero set
still requires information on lower columns.

### The dimension test

On a smooth constant-rank chart let the even stage-$L$ base have dimension $d+f$,
where $d$ is the dimension of the parameter stratum and $f$ the effective fibre
dimension after genuinely idle directions are removed. Write $k_{\rm eff}$ for
the rank of the bundle receiving $S_L v$, using the relative cokernel when the
earlier-stage compatibility is automatic. On a chart where $v\ne0$, put it in
the first domain slot. In the space of unrestricted maps into a rank-$k_{\rm eff}$
quotient, compatibility is the vanishing of a whole first column, of codimension
$k_{\rm eff}$. For the jet cover this gives an **expected** codimension.
At a zero it is a dimension statement if the differential of that column has
rank $k_{\rm eff}$ there. With this codimension on all components being counted,
an image of dimension at most $d+f-k_{\rm eff}$ is proper when
$k_{\rm eff}>f$. For $k_{\rm eff}\le f$, dominance requires a check such as full
vertical rank at a zero of a smooth chart. The interval $f<k_{\rm eff}<f+d$
is the expected positive-dimensional proper case. Equality $k_{\rm eff}=f+d$
can give a finite proper set, and a negative expected dimension is a
general-position prediction. Generic rank two of $S_L$ alone is insufficient:
for instance columns $(a,0)^{\mathsf T}$ and $(0,1)^{\mathsf T}$ give rank
two generically but for $v=(1,0)^{\mathsf T}$ impose only $a=0$.
The relation to rank loss at a zero is automatic because a nonzero $v$ is in
the kernel there. [Standard dimension results](standard.md#dimension-and-genericity) · [X46, verdict 4](../X46/REVIEW.md)

- **Vacuum (i), stage 9.** The count uses $f=0,d=3,k_{\rm eff}=2$ where $C_8$ is
  onto and $\operatorname{rank} C_9=26$, giving the expected curve $E_T$.
  The exact localization and the existence of real points use the separate
  jet identities and certificates.
- **Pressure (i), stage 9.** X46 measures four effective profile-tail directions
  $p_1,\ell_1,p_2,\ell_2$ beyond the vacuum count. With $d=5,f=4$
  and $k_{\rm eff}\le2$ at vacuum-like odd ranks, the first-column count
  does not give a proper image. The measurements putting zero residual
  conditions on the even extension with tails free were at random ambient
  points. Dominance is the expected reading, with no claim for every parameter.
- **Pressure (i), stage 10.** The even count gives $d=5,f=0$. With
  $\operatorname{rank}C_9^{\rm p}\ge26$ and general position on the relevant
  chart, the relative odd count is at least 8. The expected container is
  already empty there. This explains the limited payoff of a stage-10
  pressure container under the count assumptions. It is separate from M100's
  even **stage-11** margin $11-5=6$, and from the margin $12-4=8$ for the
  (ii-a) first target. On that face the measured even stage-10 locus is
  expected to have dimension 3 and the velocity condition reads the
  $q_v\ne0$ branch. Generic ranks do not certify either finite statement.
  [X46, verdicts 2–8](../X46/REVIEW.md) · [028c727c](../../knowledge/graph/028c727c.md) · [M100, §§1–3](../M100/result.md)

The pressure transfer and the vacuum identities fit the same filtered re-centring
mechanism. The top blocks provide the projection, the supplied lower-block
identities give its passage to the obstruction quotient, and the displacement
provides the section to localize. The g-wall chain is the loss and replacement of
one of the even pivots in this filtration. Its second-order column and its U35
footprint are additional identities, independent of odd rank counting.

