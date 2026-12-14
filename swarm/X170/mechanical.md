# A horizontal projection test with separated total pressure

**Update.** [clocks.md](clocks.md) removes the critical-point exception at irrational direction and gives stronger rational cases under the same assumptions. The locked-phase argument in §§2–3 here is used there.

**CLAIM, internal proof.** A separate extension of the [vertical-energy calculation](vertical.md). Here assume separation of **total pressure** in some Cartesian direction,
$$
          p+\tfrac12|B|^2=F(x,y)-V(z).                            \tag{1}
$$
Take real analytic $F$ on an open neighbourhood of the horizontal projection of the collar under discussion, and $V$ analytic on the interval of heights. One may work locally about the selected torus. The right-hand side of (1) is allowed to be nonseparable in $x,y$. This family includes constant pressure, unlike the classification theorem in vertical.md. For varying pressure it allows nonlinear dependence on the energy of the vertical oscillator. We use only the ordinary nonrotational analytic filling hypotheses of the [brief](BRIEF.md) elsewhere.

**Theorem.** Suppose there is nonzero shear at the angular QS torus $S$. Under (1), if the transform there is **irrational**, each of the horizontal loops at a vertical turning height contains a critical point of $F$ which is a local maximum in the plane, and a critical point of $F$ which is a saddle in the sense of having both larger and smaller values arbitrarily nearby. These extrema need not be Morse. In particular the shear vanishes if, for example, $\nabla F$ never vanishes on the horizontal projection of just one turning loop, or that loop contains no planar local maximum. The hypotheses allow transverse QH of any winding.

Further necessary conditions, including some rational cases, are in §§3–5. The main alternative excluded in the proof is **locking of the two phases**. Only the mechanical equation, the coframe and the filled sheared collar are used. We do not assume a planar or regular axis. No general exclusion of critical points of $F$ is known here.

## 1. Two clocks

Use $q=(x,y)$ for horizontal position, $B=(u,v)$ and dots for flow derivatives. The MHD equations imply
$$
     \dot q=u,\qquad \dot u=\nabla F(q),\qquad
     \dot z=v,\qquad \dot v=-V'(z).
$$
The energy $E=V(z)+v^2/2$ is constant on each torus of the collar by density of irrational directions and continuity. There is no constant $V$ on the interval, since then $v$ is constant along lines and bounded height forces zero vertical velocity, preventing a dense line on a torus. On $S$ there is a nonconstant height oscillation: otherwise $v=0$ there and fixed $E$ would put the torus in a plane. All lines are recurrent (the closed Boozer coframe gives a straight direction). Hence this nonconstant vertical orbit is periodic between two ordinary turns, both with $V'\ne0$. The oscillator oval is a whole connected component of its energy level, so it is the image of all of $S$ by connectedness. At a turn $dE=V' dz\ne0$, hence $E$ is a regular label throughout $S$. In particular $S$ is analytic. Each turn is a union of simple closed horizontal loops and the projection $\pi:S\to\mathbb R^2$, $\pi(q,z)=q$, has full rank there. At every point of $S$ the vertical time phase $\alpha$ on the oscillator oval satisfies $\dot\alpha=1$ modulo its period. Its fibers are unions of horizontal circles.

In the transverse case take a similarly normalized strength phase $\chi$, so
$$
     \dot\chi=1,\qquad |B|^2=f(\chi).
$$
Indeed in the primitive Boozer phase the speed is a nonzero constant times $|B|^2$. Integrating its reciprocal normalizes time, with the sign of the phase chosen accordingly. The closed magnetic covector $\beta=B^\flat|_S$ satisfies
$$
        \beta=f(\chi)d\chi+\lambda,                             \tag{2}
$$
where $\lambda=L\eta$ for a real constant $L$ and a nonvanishing closed coframe form $\eta$ annihilating $B$. This follows in Boozer angles by subtracting the constant form $|B|^2d\chi$ from $\beta$. Thus $d\chi,\eta$ are a closed coframe, even at rational transform. On $S$ we have
$$
                    F(q)=p_S+f(\chi)/2+V(z(\alpha)).             \tag{3}
$$
The profile $f$ is analytic since a trajectory samples it in analytic time. All these phases can locally be taken analytic by regularity of $E$ and integration of the closed coframe.

For irrational transform $d\alpha$ is a constant linear combination of $d\chi,\eta$. Both $d\alpha$ and these forms are invariant under $B$ by Cartan's formula and constant evaluations, so their pointwise coefficients are constant by density. Thus either $d\alpha=d\chi$ or $(\alpha,\chi)$ is a covering of the product of the two phase circles. In the covering case $\chi$ traverses its entire circle on each connected turn loop. At its maxima and minima on that loop, (3) and regularity of the horizontal projection prove the two critical point assertions. In fact $V(z(\alpha))$ has a strict quadratic maximum there, and $f$ is nonconstant analytic. This reasoning for the two critical points also works at rational transform if the two phases are everywhere independent. In particular a regular point of their joint map on a turn with $f'=0$ has the corresponding type.

## 2. Two elementary properties of the mechanical projection

First, distinct lifts in $S$ over the same planar point have **distinct horizontal velocities**. Otherwise their planar motions would coincide for all time by Newton uniqueness. The vertical motions are translates of the same periodic oscillation. Their difference has mean zero, so the heights agree at some simultaneous time, forcing the entire spatial trajectories to coincide by uniqueness for $B$. This property does not require irrationality or QS.

Second, if $F$ is rotational about a planar center on an open disk of the projection, the analytic field $B$ is rotational under the shear hypothesis. Indeed the rotation derivative of total pressure vanishes on an open set, hence throughout by analyticity. Write $r,\phi$ for planar polar coordinates about that center. The angular momentum $\ell=r^2\dot\phi$ is conserved by the mechanical equations. On any nearby irrational torus it is constant. It is nonzero there, since otherwise a trajectory stays in a vertical plane through the center and cannot be dense. At a point on the rotation line the same statement follows by local analyticity and rotational invariance of the potential (or by continuing a planar orbit). Hence this torus avoids the line and
$$
        \ddot r=F_r(r)+\ell^2/r^3,\qquad \ddot z=-V'(z).
$$
Here rotationality gives a single radial profile of $F$ on the connected collar by continuation of one-variable germs. Both coordinates must oscillate nontrivially, since a compact embedded torus cannot lie in a cylinder or a plane. Each is a periodic scalar oscillator by recurrence. Their periods are commensurate: otherwise the joint image of the dense trajectory contains the full rectangle of ranges in its closure. At a corner on the torus both $dr$ and $dz$ would vanish tangentially, impossible for an immersion away from the rotation line. After a common period the trajectory and its velocity therefore advance by a rotation through $\int\ell/r^2\,dt$. It is an irrational rotation since the line is not closed. Its iterates and continuity show that the torus and field there are rotational. Density of the irrational tori and analyticity of $B$ give the assertion in the filling.

## 3. Locked phases and the two planar velocities

Suppose now $d\alpha=d\chi$ on $S$, allowing rational transform in this step. Each connected horizontal phase loop $C$ has one value of $F(q)$ by (3). Also $B^\flat$ on the positive tangent to these loops has everywhere one strict sign, or vanishes identically, by (2) and the coframe. More generally this same argument below works when the strength is constant on each connected $\alpha$-fiber and these sign and period properties hold. For a transverse nonconstant strength profile, constancy on each fiber already implies $d\alpha=d\chi$, first where $f'\ne0$ and then by density.

The zero tangential case is impossible at irrational transform. In that case $u$ and $\nabla F(q)$ are both normal to the horizontal curves. Thus along any line the planar trajectory is contained in a straight line, first on any arc of nonzero speed by parallel velocity and acceleration, then everywhere by analyticity. A dense line is impossible since $\pi(S)$ contains an open set. At rational transform this argument also rules out the zero tangential case if $\nabla F$ has no zero on the projection: a bounded straight-line motion cannot have nonzero acceleration of fixed sign there.

It remains to treat the strict sign case. The horizontal loops form a circle fibration after using connected components of the fibers (the base is a finite cover of the original circle). Their planar projections are simple regular closed curves since each has fixed height. Orient all loops continuously; the projections have the same planar orientation by connectedness. They are homologous in $S$, so $\oint_C u\cdot dq$ is the same for all of them by closedness of $\beta$.

The function $F\circ\pi$ is nonconstant: since the projection contains an open set, constancy would make $\nabla F=0$ there and hence on the connected projected neighbourhood, contradicting bounded nontrivial horizontal motion. Choose a regular value of $F\circ\pi$ attained near a turn where $\pi$ has full rank. Such values exist by analyticity, openness and Sard's theorem. In the resulting open projection patch also choose a regular value of $\pi$, keeping the regularity of $F\circ\pi$ on the entire level (compactness). It has at least two preimages since the signed degree of a compact surface in the plane is zero. Their horizontal loops project to the **same** planar curve $C_y$ at level $F=y$: each projected loop consists of regular points of $F$, and is an entire component by compactness. Moreover $\pi$ has rank two all along each of these loops because the image of its horizontal tangent is nonzero, lies in $\ker dF$, and $d_S(F\circ\pi)\ne0$ on that level. Continuing the two loops thus gives two planar sheets over a common band of closed level curves, one-to-one there after shrinking the band.

On each sheet the planar velocity $u_i$ has the same positive magnitude
$$
              R(y)=\sqrt{2(y-p_S-E)}
$$
and the covector $u_i\cdot dq$ is closed, by subtracting $v\,dz$ (closed on the common oscillator level) from $\beta$. Each $\nabla F\cdot u_i=\omega_i(y)$ is constant and nonzero on a loop, since $F\circ\pi$ depends just on its phase and $\dot\alpha=1$. The two tangential velocities have the same strict sign. The common circulation is therefore, up to this sign,
$$
   \int_{C_y}\sqrt{R(y)^2-\frac{\omega_i(y)^2}{|\nabla F|^2}}\,dl .
$$
Strict monotonicity in $|\omega_i|$ forces $|\omega_1|=|\omega_2|$. The velocities are distinct by §2, so the normal components are opposite and the tangential components equal. The difference of the two closed covectors equals
$$
                   \frac{2\omega_1(y)}{|\nabla F|^2}\,dF .
$$
Hence $|\nabla F|$ is constant on each such level. Their sum is a closed form in the unit tangent direction with nonzero magnitude constant on the level. Writing $N=\nabla F/|\nabla F|$ and the sum as $a(F)(i N)\cdot dq$, closedness reads
$$
                  0=\operatorname{div}(a(F)N)=a'|\nabla F|+a\operatorname{div}N .
$$
Thus the signed curvatures of the planar level curves are constant, so they are circles. They are concentric since $|\nabla F|$ depends on $F$ alone, making the integral curves of $N$ straight normal lines (differentiate $|\nabla F|^2$ tangentially). The second property of §2 gives rotational symmetry, excluded by hypothesis. Together with §1 this proves the theorem.

## 4. The rational exception and some other cases

On a transverse rational torus take a line label $y$ with $\eta=dy$ after constant normalization in (2), allowing $L=0$. We have $d\chi-d\alpha=g(y)dy$ with a smooth line function $g$ since the two clocks have the same velocity and the difference of differentials is closed. If it is not identically zero, the two phases need not define a covering. Nevertheless:

* If $\chi$ has nonzero degree on the horizontal turn loops, each such loop contains points with $f'=0$ at both extreme strengths. At all those points $\nabla F=0$ by (3), irrespective of independence. The type assertion of §1 at a maximum still follows from (3) for a non-strict maximum. If the degree is zero and the clocks are locked, §3 already excludes the strict-sign case, and excludes the remaining case under the no-critical-point condition on the projection.
* For a resonant angular trace $\chi$ with normalized period fixed but $\dot\chi=0$, (3) still holds with the line label in place of the strength time. Its differential and $d\alpha$ are independent, since the latter evaluates to one on $B$. The same two critical point assertions hold, with no arithmetic qualification.
* In particular if the projection of the entire torus lies where $\nabla F$ is nonzero, the only remaining angular possibility at nonzero shear in this family is a transverse rational torus with a nonconstant, zero-degree relative shift of the two time phases. The argument imposes no pressure slope at the trace, and includes force-free equilibria.

## 5. What is and is not assumed about the axis

In (1) nonzero shear on a collar suffices to make the vertical energy constant on its tori. Only that collar and (1) there were needed. If additionally $E$ is constant on **all** the given tori, it is critical on the axis by the same transverse-arc argument as for $p$ in [vertical.md](vertical.md). The axis is then horizontal at a strict well of $V$, and the meridional return argument of §2 there applies with $E$ in place of pressure whenever $\nabla v=0$ on the axis. These extra statements are not used for the projection theorem. An arbitrary analytic MHD filling is not known to satisfy (1).

## 6. Two stronger consequences

First, in the vacuum case the conclusion can be sharpened to **no shear anywhere on this collar**, even without QS and without excluding any critical points or rational phase shifts. See the factorization in [jacobi.md, §§1–3](jacobi.md). For arbitrary current (3) there gives a separate sign test.

Second, the resonant case in §4 is actually impossible under shear at **any** pressure. The field $A_0=\operatorname{curl}(v e_3)$ satisfies $A_0\times B=-\nabla E$ and commutes with $B$ by solenoidality. The gradient of $E$ is nonzero on the torus by §1, so the two fields are independent. On a rational torus the commuting flow of $A_0$ carries lines to lines preserving primitive magnetic periods, which therefore are constant across the torus by transitivity of the two flows. But at resonance the common positive circulation of $B^\flat$ is that period times the linewise squared strength, contradicting nonconstancy. Thus the two critical point conditions recorded for resonance in §4 are superseded. This exclusion also works whenever there is a second solenoidal field whose cross product with $B$ is the gradient of a regular label, without the separation ansatz.
