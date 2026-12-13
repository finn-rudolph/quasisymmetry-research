# First activation in degree two at the signed section

**Lemma W. CLAIM, exact internal checks.** This is a partial result
for $q=2$. More generally assume the first and third transported
degrees vanish and allow both phases of degree two. On the regular
chart below, the added source in the two boundary equations vanishes
on every invariant formal curve through $P_*$ on the section
$c=\ell=0$. In fact it vanishes on the whole reduced section germ
there. This gives the same projected candidates as in X153 at this
point. It does **not** exclude a separate oscillator direction, and
does not settle the case of degree-two activation.

## Coordinates and equations

Use the notation of [X153 Proposition S](../X153/boundary.md) with
$r=1/p$ in place of its $c$, $K=k^2,\ell=1/K$, $X=-n\sigma$,
$x=X/p,\ t=jT/p,\ v=T/p,\ \lambda=a-bt$, $j^2=-1$,
$\delta=D/p$. Write the cosine and sine coefficient of degree
two as $c_2,d_2$, with $D c_2=-2n d_2,\ Dd_2=2n c_2$. In addition
to S's $W=\Pi x^3 rY/(n\ell)$, take the coordinates
$$
 C_*=Kc_2/(Gp^3),\quad J_*=Kd_2/(Gp^3),\quad
 E_*=X J_*/n,\qquad U=C_*+E_* .
$$
Use the algebraic image closure on this chart, with all three
coordinates retained. Their field is regular, with
$L=2(1-x)-2a-3\lambda$,
$$
\begin{aligned}
 \delta C_* &= L C_*-2nr J_*,\\
 \delta J_* &= L J_*+2nr C_*,\\
 \delta E_* &= (L+x)E_*+2x C_*+
       (nr(1-\ell^2)+2\ell v)J_* .
\end{aligned}
$$
This follows from the base equations. The additional terms in
the original polar flow and the scaled quartic are checked in
[quadraticChart.py](quadraticChart.py) and [its output](quadraticChart.txt).
The only field change is $\delta s$ increased by $j\ell J_*/2$,
since $D^2\beta$ changes by $-d_2/(2G)$ in the rate notation.
Before restriction the increment to $\mathcal R=KQ_3/(Gp^4)$ is
$$
 2(1-x) C_*+2E_*+(-8v-2jb)\ell J_*
             +(7n\ell^2+2n-2I_2\ell)r J_* .
$$
The degree-lowered residual $N$ of [transfer.py](transfer.py),
including the changes to the subtractions by preceding rows,
has increment
$$
 \tfrac4{15}K(c_2+X d_2/n)(Dp-2p^2)+\tfrac45 K c_2 Xp
 +\text{remainder}.
$$
After dividing by $Gp^5$, the remainder vanishes at $r=\ell=0$.
The verifier tests that in each term, after factoring out the
oscillator, the degrees in $k$ and scaled state are at most two
each, with one strict, counting a first jet twice in the state.
In the particular part the signed lift of S still applies because
the rate field is regular and its modification vanishes on the
invariant section, as do all its tangential derivatives.

The relations $nr E_*=x J_*$ and
$C_*^2+J_*^2=(c_2^2+d_2^2)r^6Y^2$ have constant amplitude squared.
Thus on the reduced section $xJ_*=xC_*=0$. Consequently the field
projects onto the unchanged seven components and just one more
coordinate $U$, with the necessary residuals
$$
 \delta U=(2-x-2a-3\lambda)U,\qquad
 \mathcal R+2U=0,\qquad
 \mathcal N+\tfrac4{15}(\lambda-2)U=0.                    \tag{1}
$$
Here $\mathcal R,\mathcal N$ on the left are X153's original
section polynomials. In particular the extra variable $U$ need
not be added to the dimension of the projected variety.

## At the equilibrium

Take $P_*$ as in [V, Section 3](cubic.md), with $C_*=J_*=E_*=0$.
The new eigenvalue for $U$ is 8. In the series parameter with
$\delta z=2z$ its slot is $U_4$. The field for the original
variables is independent of $U$. All the resonant equations of
that field match for arbitrary slots, as checked by the recurrence
in [X153](../X153/P_ideal.py). The old pivots at orders two and
six still hold because the new scalar field is homogeneous in
$U$ and its coefficient is independent of $W$.
The recurrence we use is
$$
 U_i=0\ (i<4),\quad U_4=-\mathcal R_4/2,\qquad
 U_i=-\sum_{h=1}^i(x_h+2a_h+3\lambda_h)U_{i-h}/(2i-8)
 \quad(i>4).
$$
After this substitution the second row of (1) at order four
also vanishes identically. At order five the **first residual**
is divisible by $\mathsf X=[z]x$. The quotient is quadratic
in the slot $A=[z^2]a$ with leading coefficient $120$.

* On $\mathsf X\mathsf Y\ne0$, use this quotient as the monic
  reduction up to scalar. Use the same transformations and weights
  as in [V](cubic.md), imposing both rows in (1) through order
  eleven. [quadraticP.py](quadraticP.py) verifies **over the
  rationals** that the residual ideal after these operations
  contains $\mathsf X^8\mathsf Y^7$ for $V=0$ and
  $\mathsf X^{14}\mathsf Y^2$ for $V\ne0$ (using $W_0=0$ in the
  latter case). The square systems have sizes 511 and 2221 and
  the [transcript](quadraticP.txt) includes direct product checks.
  [quadraticReplay.py](quadraticReplay.py) repeats both solves
  after choosing pivots modulo 65519 and verifies the products in
  the original slot variables ([output](quadraticReplay.txt)).
  Thus this sector is impossible.
* For the other sectors [quadraticSmall.py](quadraticSmall.py)
  uses that same quotient **only** when $\mathsf X\ne0$. At
  $\mathsf X=1,\mathsf Y=0$ the rational basis gives $U_4=0$.
  At $\mathsf X=0,\mathsf Y=1$ it gives $U_4^2=0$. When both
  vanish, normalize the first nonzero of $B,V$ to 1, or take
  both zero. The resulting ideals contain $U_4,U_4,U_4^2$,
  respectively. See the [reductions](quadraticSmall.txt).

Thus $U$ is zero identically along every such series. Equations
(1) then reduce to the two original section equations.

For precision this computation suffices even if the section has
dimension above one. In the ambient seven-variable field the series
solution with the seven free slots at orders $1,2,6$ gives a formal
linearization. Indeed take its value as a series in the slots by
putting $z=1$. The terms are homogeneous for the indicated weights,
so this is well defined. Its linear part is invertible by the
eigenspace parametrization and the higher coefficients have no
resonances above order six. This construction is **before** using
the residuals to solve two of the slots. For $C_*,J_*,E_*$ on the
reduced section use $\delta C_*=LC_*,\ \delta J_*=LJ_*$ and
$\delta U=(L+x)U$. These equations extend to a regular ambient
field agreeing on the section. Each adds one freely chosen
order-four slot with no forcing before that order. Thus the full
section germ embeds into a formally linearized positive weight
space. Its completed invariant ideal is homogeneous there, by
projection onto the weight spaces in each finite power quotient
and closedness of ideals. A homogeneous equation is therefore
tested on the curves obtained by multiplying constant slot values
by the corresponding powers of $z$. More explicitly the polynomial
homogeneous parts of all its relations generate a polynomial ideal.
All complex zeros of this ideal give such series and obey the
residuals and the squared relation for $W$. The argument above
shows the order-four slot of $U$ is zero at every one. By the
Nullstellensatz a power belongs to the ideal, proving the assertion
on the reduced germ.

This section is reached, for instance, in the dimension-three
case of [U](signed.md) with second activation alone and $\gamma>0$.
There $G$ diverges, $p\sim \rho B/k^2$, $X$ stays bounded over
generic $k,X$, and the strict bound on $d_2$ makes
$C_*,J_*,E_*$ vanish in the residue. The signed field has
$a\to0,\lambda\to-2,\ t\to1,\ b\to2,\ s\to-4$ by the residue
derivation of U. This supplies the whole $\ell$ axis with the
other coordinates fixed, hence $P_*$. The proper section through
it then has pure dimension two by the principal ideal theorem,
since $r^2=\ell Y(1-t^2)$ and the original image is irreducible.

**A further restriction in dimension three.** In this divergent
norm case every component of the section through the indicated
point has $x=0$. Indeed if $x\ne0$ generically on a component,
$C_*=J_*=E_*=0$ there by the relations and $U=0$. The projected
slots for the original two equations then have $\mathsf X\ne0$
because $\delta x=x(x-\lambda)$ and $-\lambda(P_*)=2$.
By the [surviving slots of X153](../X153/boundary.md#surviving-slots),
or directly the $\mathsf X=1,\mathsf Y=0$ basis above, this leaves
only one scaling parameter. The field determines the entire
series from the slots, contradicting dimension two. Formally the
homogeneous cone just constructed would have a nonempty open
piece of dimension at most one. Completion preserves the pure
dimension for this local algebraic variety.

If $J_*=0$ identically on a component, again all three additional
coordinates vanish and the only possible dimension-two projection
is the angular graph (A) of S. This follows from its slot list
because (I) and the extra $W$ curve each carry only one scaling
parameter. If $J_*\ne0$ generically then $E_*=-C_*=\pm iJ_*$,
giving $X=\pm in$ where recovered as $nE_*/J_*$. This is a
condition on the section at infinite curvature, distinct from the
shifted residue over generic curvature in U. The lift of either
alternative is open. The original normal tests have fewer variables.

Reproduce sequentially from the repository root.

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 -u swarm/X152/quadraticChart.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 -u swarm/X152/quadraticP.py 11 15 16 1
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 -u swarm/X152/quadraticSmall.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 -u swarm/X152/quadraticReplay.py
~~~
