# A bounded distinguished surface prime

**Written deduction with exact support bounds, internally checked.** Fix the profiles and nonzero $w_0$. If there is a counterexample, take one of maximum dimension. If this is a surface, its degree in the coordinates below is at most
$$B=348281897067676763709573587692673535383961600.$$
For a surface contained in a larger invariant fixed-profile variety, the latter is already a witness for (T). This qualification allows a uniform bound without a general degree theorem for leaves of foliations. X75's input that $t$ varies and the position image has dimension at least two ensures that either $(t,c)$ or $(t,d)$ is a dominant projection. The bound then applies to the ramification and the absolute orders of the position and velocity coordinates at every prime over the generic $t=0$ divisor of that projection. It is intentionally coarse. [Position hypothesis](../X75/orbit_closure.md).

## Polynomial field on the guard

Use the ten affine coordinates
$$
 (t,c,d,x,U,V,Z,i_t,i_c,i_d),\qquad U=Dc,\ V=Dd,\ Z=D^2c,\quad ti_t=ci_c=di_d=1.
$$
They represent the seven-dimensional fixed-$w_0$ chart in the Frenet frame. The slopes are $x\pm\beta t$ and the first quadrupole jets follow from $U,V$ by the two Frenet twist corrections. In the scalar row $C_3$, the coefficients of $D^2d,D^2c$ are exactly $8tc,8td$. Thus $D^2d$ is determined and the alternating second-jet coordinate of the quotient is recovered from the two second jets, with only position-unit denominators. Conversely the quotient determines these Frenet coordinates. Any further open guard may be imposed by restriction to that open set in the degree argument below.

The equations are polynomial on this inverse-coordinate graph. To compute $f_d=D^2d$, multiply the negative remainder of $C_3$ by $i_t i_c/8$. Its $Z$ coefficient on the graph is $-d/c$. In $W_{11}$ the coefficients of $D^3c,D^3d$ are $16td,-16tc$. Substitute the derivative of $f_d$, initially taking $DZ=0$. Multiplying the negative remainder by $i_t i_d/32$ gives $D Z$. This constructs the full polynomial field; higher jets are ordinary derivatives along it. The $H,W$ equations through level five with profiles fixed, including the level-four radial row, cut out the required profile fibre on the chart. An invariant subvariety in that fibre satisfies the whole differential system. [Quotient interpretation](../../knowledge/graph/d5aef20e.md), [raw Frenet rows](../X78/irregular_jets.py).

The two pivots are checked by polynomial differentiation. With profiles of degree zero, the exact input supports bound the degrees of $f_d,DZ$ by $7,17$ and the polynomial field by $17$. For example $D^3d$ in the preliminary remainder requires differentiating $f_d$ with a field of degree at most seven. For the completed field, differentiating raises degree by at most sixteen. Propagating these bounds to the full fixed-profile rows gives maximum degree $75$. The bounds cover special values of every profile. [Degree calculation](degree_bound.py), [exact output](degree_bound.txt).

## A bounded cut detecting nontangency

Let $Y$ have dimension $d$ and degree $b$, and suppose a polynomial vector field $V_0$ of degree at most $a$ is not tangent to $Y$ at its generic point. There is a polynomial $P$ of degree at most $b$ vanishing on $Y$ whose derivative $V_0P$ does not vanish identically on $Y$. To see this, make a general linear change of coordinates $(l_1,\ldots,l_d,z_1,\ldots,z_{N-d})$ with the $l$'s a separating transcendence basis on $Y$. The closure of each $(l,z_j)$ projection is a hypersurface of degree at most $b$: intersect the image with general affine hyperplanes and pull these back to $Y$. Its irreducible defining polynomial depends on $z_j$ and has nonzero $z_j$ derivative at the generic point by separability. The resulting $N-d$ gradients are independent there since the $z$-block is diagonal. They span the conormal space. One of them detects nontangency, as asserted.

Start with the inverse-coordinate graph of degree at most $8$ by the three quadratic equations. At a component containing our witness, cut by any fixed-profile equation which is nonzero on that component. If all vanish and the component is invariant, maximum dimension makes it our witness. Otherwise cut by $V_0P$ as above. This vanishes on the witness by invariance. Retain an irreducible component of the cut containing it. Each cut drops the dimension by one, and affine Bézout bounds the next degree by
$$ b_{\rm new}\ \le\ b\max(75,b+16). $$
There are at most five cuts from dimension seven to a surface. Iteration from 8 gives the displayed integer. This argument makes no assumption about reduced finite-jet schemes.

## The chosen divisor

Assume $t,c$ are independent, exchanging the two positions if needed. The maximal surface field is a finite extension of $\mathbb C(t,c)$. On the generic curve over $\mathbb C(c)$ the degree of the projective closure in these coordinates is at most $B$, by intersection with the hyperplane specifying $c$. On its normalized proper model the coordinate functions are ratios of linear forms. Their zero and pole divisors have degrees at most $B$, including upon passage to algebraically closed constants. The same bound times $k$ holds for a nonzero polynomial of degree $k$ in these coordinates. The degree of the map $t$ is at most $B$, so the field degree and the ramification over the generic $t=0$ divisor are at most $B$. Residue extensions over $\mathbb C(c)$ are finite. In particular $\bar c$ is transcendental at the chosen prime. All normalized orders of any fixed input list belong to a finite, explicitly bounded set. At this prime the logarithmic loss of $D$ is read from $Dc$ and $Dt/t$, since $t^{1/e},c$ are tame local coordinates after taking a unit root. This supplies a finite set of initial orders for route C. It supplies no practically sized enumeration or exclusion of a surface with a polar second position. X83's examples of arbitrary further blowups remain outside this choice of divisor.

Run the bounds with the following command.

    swarm/sw run X84 swarm/X84/degree_bound.py
