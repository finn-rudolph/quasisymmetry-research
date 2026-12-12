# A filled QP torus cannot have potential azimuth plus an algebraic function

**CLAIM, written proof, internal checks only.** Let $S$ be the smooth
boundary of a compact solid torus $\Omega$ in Euclidean three-space.
Let $B$ be vacuum, smooth, nonvanishing on a neighborhood of
$\Omega$, tangent to $S$. Suppose $S$ avoids some line, about which
$\phi$ is cylindrical azimuth, and on a neighborhood of $S$
$$
       B^\flat=d\chi=c\,d\phi+dH,\qquad c\ne0,
$$
with $H$ locally real analytic algebraic in Cartesian coordinates
(i.e. it satisfies a nonzero polynomial equation in position and
value). Assume $\chi$ is a potential angle in the chosen units.
Then **no nonconstant QP trace** $F=|B|^2=f(\chi)$ is possible on
$S$.

This includes any finite sum of harmonic polynomials, point-source
potentials and their multipoles added to the azimuth, provided the
field has the stated regularity and filling. The sources can be
anywhere outside the solid. There is no bound on their strengths,
number or frequencies. No reflection, angular monotonicity, closed
lines, particular knot type or analyticity of the torus is assumed.
The proof also gives a necessary condition for other algebraic fields
in §2.

## 1. Filling forces two independent ambient observables

Write $G=B\cdot\nabla F$. On $S$, $G=f'(\chi)F$. The function $f$
is analytic, since $B$ is analytic and $\chi$ along any field line
has positive derivative $F$, so the trace can be read using the
analytic local inverse on that line. In particular $d_S F\ne0$ on
a dense open subset of $S$ when $f$ varies.

The analytic two-form $dF\wedge dG$ cannot vanish identically in a
connected neighborhood of $S$. Indeed $\Delta F=2|\nabla B|^2\ge0$
throughout the solid, and $F$ is nonconstant. At a maximum on the
boundary the outward normal derivative of $F$ is strictly positive
by the boundary point lemma, so $dF\ne0$. If $dF\wedge dG=0$ there
and throughout a neighborhood, $G=g(F)$ locally for a smooth $g$.
At this maximum $G=0$ by tangency. Uniqueness for $\dot F=g(F)$
forces $F$ to be constant on a field-line interval, contradicting
analyticity and variation of $f$. By analyticity the two-form cannot
vanish on any ambient open subset of the connected neighborhood.

## 2. Algebraic arcs

This step needs only that the **components of $B$** be locally
analytic algebraic near $S$, which holds under the hypothesis since
derivatives of algebraic functions are algebraic. On every open patch
of $S$ there is a subpatch on which all the local $\chi$-level arcs
are algebraic in the sense that they have a Cartesian coordinate as
local parameter and the other coordinates are analytic algebraic
functions of that parameter.

First pass to $d_S F\ne0$. At points of ambient rank two for
$(F,G)$ the arcs are regular intersections of two constant levels of
$F,G$, since both are constant on an arc. If the rank is smaller on
the whole patch, choose a Cartesian coefficient of $dF\wedge dG$
not identically zero as an ambient analytic function. It vanishes
on the patch. Some finite-order Cartesian derivative is nonzero
somewhere on the patch, by analyticity. Choose the smallest such
order. Then a derivative $D$ one order lower vanishes on the patch
and has nonzero differential on a smaller patch. Use $F,D$ there
instead. Their differentials are independent since $d_S F\ne0$.
This proves the assertion by the algebraic implicit-function argument
below. It handles rank loss even on a nonanalytic candidate surface.

Here are details of the algebraic facts used. Ambient derivatives
are algebraic by differentiating an irreducible polynomial relation
in characteristic zero in the field of meromorphic germs. For two
independent level equations $A=a$, $C=b$ with analytic algebraic
functions, first solve $A=a$ for a coordinate as an analytic
function of the other two. This function satisfies the irreducible
polynomial relation of $A$ with its value set to $a$. The specialized
polynomial is nonzero, since otherwise the irreducible polynomial
would be divisible by the value variable minus $a$, forcing $A$ to
be constant. Restricting an analytic algebraic function to such an
algebraic graph again gives an algebraic function. To see this even at
exceptional graphs, substitute the solved coordinate plus an extra
variable $v$ for that coordinate in its polynomial relation. The
coefficients become polynomials in $v$ over the field of algebraic
germs in the remaining coordinates, not all zero by translation.
Cancel the largest common power of $v$ and set $v=0$ by continuity.
This gives a nonzero relation over an algebraic extension, as needed.
Now the restricted $C$ has nonzero differential, so solve for the
second coordinate in exactly the same way. This also proves
algebraicity of every restricted algebraic function used below.

## 3. Splitting the angle and the correction

On each such arc both $H$ and $Z=(x+iy)/R=e^{i\phi}$ are algebraic
functions of the parameter (use coordinates about the given line).
But $Z=\mathrm{const}\cdot\exp(-iH/c)$ there. A nonconstant $H$
would make the parameter algebraic over $\mathbb C(H)$, by reading
its polynomial relation the other way. Then $\exp(-iH/c)$ would
be algebraic over $\mathbb C(H)$. This is impossible, since a
nonzero polynomial identity in $w$ and $\exp(-iw/c)$ on an interval
continues to all complex $w$, and along $w=icr$, $r\to+\infty$, the
highest exponential dominates all lower ones. Hence $H$ and $\phi$
are separately constant on the arcs.

By density and continuity this proves
$$
                   d_S\phi\wedge d_S\chi=0                   \tag{1}
$$
on all of $S$. In particular this argument does not need the
strength to have nonzero derivative at the geometric point used next.

## 4. The minimum-radius obstruction

Since $d_S\chi\ne0$, (1) implies $d_S\phi=\lambda d_S\chi$ with
smooth $\lambda$. Taking exterior derivatives gives
$d_S\lambda\wedge d_S\chi=0$. Thus $\lambda$ is constant on
each connected $\chi$-fiber. Take the fiber component through a point
of global minimum $R_*>0$ of $R$ on $S$. It is a circle by compactness
and regularity. On this circle
$$
        |\nabla_S\phi|^2=\lambda^2 f(\chi)
$$
is constant. At the minimum the normal is radial, so the displayed
quantity is exactly $R_*^{-2}$. Everywhere else on the circle it is
at most $|\nabla\phi|^2=R^{-2}\le R_*^{-2}$. Equality therefore
forces $R=R_*$ on the circle. Since also $\phi$ is constant there,
this embeds a circle into a straight vertical line, impossible.

The filling is used in §1. The geometric step §4 works without
vacuum or algebraicity whenever (1), tangency, and the QP trace hold.
The algebraic assumption on $H$ leaves general analytic harmonic
corrections open, including infinite source distributions.
