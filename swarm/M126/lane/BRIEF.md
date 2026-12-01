# Exactly quasisymmetric vacuum fields near a closed magnetic axis: a geometric approach

## The problem

Let $\Gamma\subset\mathbb R^3$ be an embedded closed curve and $\Omega$ an open neighbourhood of it. Consider pairs
$(\mathbf B,\mathbf u)$ of $C^2$ vector fields on $\Omega$ with

1. $\nabla\times\mathbf B=0$ and $\nabla\cdot\mathbf B=0$ (a vacuum magnetic field);
2. $\nabla\cdot\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $\mathbf u\cdot\mathbf B=1$;
3. on $\Gamma$: $\mathbf B\ne0$, $\mathbf B$ is tangent to $\Gamma$, and $\mathbf u\parallel\mathbf B$;
4. the axis is elliptic. The 1-form $(\mathbf B\times\mathbf u)\cdot d\mathbf x$ is closed by 1 and 2, and it vanishes
   on $\Gamma$ by 3, so it is $d\psi$ for a function $\psi$ on a tube around $\Gamma$. Ellipticity means that the
   Hessian of $\psi$, restricted to the normal planes of $\Gamma$, is definite.

These conditions imply $\mathbf u\cdot\nabla|\mathbf B|=0$. So $\mathbf B$ is an exactly quasisymmetric vacuum field,
with small nested flux tori $\{\psi=\text{const}\}$ around the magnetic axis $\Gamma$.

- **(N)** No such pair exists.
- **(N$_\sigma$)** The same, with the extra hypothesis of stellarator symmetry. Here $\sigma$ is the rotation by $\pi$
  about a line, $\sigma(\Omega)=\Omega$, $\sigma(\Gamma)=\Gamma$, and $d\sigma\,\mathbf B(x)=-\mathbf B(\sigma x)$.

**The Killing case is closed.** Suppose $\mathbf u$ is a Killing field ($\operatorname{sym}\nabla\mathbf u=0$) near a
point of $\Gamma$. Then it is a Killing field on the tube (analyticity, see 2 below), and it has the closed orbit
$\Gamma$, so it is a rotation. Hence $\mathbf B$ is axisymmetric, and $\psi$ is the poloidal flux of a curl-free
poloidal field: $\Delta^*\psi=0$. By the strong maximum principle, $\psi$ has no strict extremum, which contradicts 4.
So (N) is equivalent to: **$\mathbf u$ must be a Killing field.**

## Known results you may use

Status labels: *proved*; *checked* (verified by hand, not refereed); *evidence* (counts or searches, not proofs).

1. **Elementary identities (proved).** Write $\beta=\mathbf B\cdot d\mathbf x$, $F=|\mathbf B|^2$, $G=\mathbf B(F)$,
   $H=\mathbf B(G)$ and $S=\operatorname{sym}\nabla\mathbf u$.
   - $\mathcal L_{\mathbf u}\beta=0$, hence $\mathbf u(F)=\mathbf u(G)=\mathbf u(H)=0$.
   - $S\mathbf B=0$, from $\mathcal L_{\mathbf u}\beta=[\mathbf u,\mathbf B]^\flat+2(S\mathbf B)^\flat$.
   - On $\Gamma$, $|\mathbf B|$ is a constant $b$ and $\mathbf u=\mathbf B/b^2$. The curvature of $\Gamma$ is positive
     (shown in `notes/torsion-obstruction.tex`).
2. **The witness and tube coordinates (checked).** The attached note `notes/torsion-obstruction.tex` (its last
   section) shows the following.
   - $W=\det(\nabla F,\nabla G,\mathbf B)\ne0$ on $\Gamma$, and there $\mathbf u=(\nabla F\times\nabla G)/W$.
   - Item 2 of the problem is then equivalent to $\mathbf u(W)=0$ and $\mathbf u(H)=0$.
   - $(\chi,F,G)$ are global coordinates on a tube, where $\chi$ is the potential, circle-valued. In them:
     $\mathbf u=\partial_\chi$, $H=h(F,G)$, $W=w(F,G)$, $\mathbf B=F\partial_\chi+G\partial_F+h\partial_G$, the
     volume form is $W^{-1}d\chi\, dF\, dG$, and $d\psi=(h\,dF-G\,dG)/w$.
   - The axis is elliptic iff $h_F(b^2,0)<0$. The half-turn acts as $(\chi,F,G)\mapsto(-\chi,F,-G)$.
3. **The flat-metric form** (derived for this brief from 2; check it before relying on it). In the coordinates of 2,
   the inverse Euclidean metric, i.e. the Gram matrix of $d\chi,dF,dG$, has first row $(F,G,h(F,G))$ and determinant
   $w(F,G)^2$. The other entries $|\nabla F|^2$, $\nabla F\cdot\nabla G$, $|\nabla G|^2$ are unknown functions on the
   tube, periodic in $\chi$.
   - Conversely, suppose $h,w$ satisfy $\partial_F(G/w)+\partial_G(h/w)=0$, and a flat metric has this first row and
     this determinant. Then items 1 and 2 hold on the developed tube.
   - $\mathbf u$ is Killing iff the metric does not depend on $\chi$.
   - Two global conditions enter: periodicity in $\chi$, and trivial holonomy of the flat metric around the core loop.
   - With a translation as holonomy (a straight, periodic system), helically symmetric vacuum fields give Killing
     solutions with an elliptic axis. So a proof must use the trivial holonomy, or first force $\mathbf u$ to be
     Killing.
4. **Finite type (proved).** At points where $W\ne0$, $S\ne0$ and the level surface of $\chi$ is not umbilic, a
   formal solution is determined by finitely many derivatives at one point. So local solutions form a
   finite-dimensional family. The attached `notes/off-axis-rigidity.tex` gives a version of this.
5. **Local evidence (evidence).**
   - At a generic point, Taylor jets with non-Killing $\mathbf u$ exist up to order 9.
   - Order 10 adds 5 more conditions than there are free parameters.
   - On special loci, local solutions with non-Killing $\mathbf u$ do exist. Example:
     $\mathbf B=\nabla(c_\phi\phi+c_ZZ)$ in cylindrical coordinates, with $\mathbf u=\alpha(R)\partial_\phi+
     \beta(R)\partial_Z$, $c_\phi\alpha+c_Z\beta=1$, $\alpha$ arbitrary. There $W\equiv0$ and there are no flux tori.
   - So expect a rigidity that is local but of high order. An argument of low order has to bring in global structure.
6. **A negative (evidence).** A search found no integral identity of differential order $\le2$ in $\mathbf u$ that
   shows the obstruction. For example, $\int|S|^2=(\text{boundary})-\tfrac12\int\mathbf u\cdot\Delta\mathbf u$ has
   no sign, and Gauss–Codazzi on a single flux surface imposes no constraint.
7. **Three short notes (checked; attached in `notes/`).** Each excludes something, but none proves (N) or
   (N$_\sigma$). Where a note says "the statement in `theorem.txt`", read (N$_\sigma$) above.
   - **Torsion obstruction:** $\oint_\Gamma(\Delta\psi+2\tau)/\kappa^2\,ds=0$. It excludes axes with an
     orientation-reversing self-isometry, but not stellarator-symmetric ones.
   - **Off-axis rigidity:** a universal differential-algebraic relation on axes. It excludes generic axes.
   - **Exterior theorem:** there is no pair if $\mathbf B$ extends as a decaying vacuum field to a connected domain
     reaching infinity (fields from coils). The note also gives an elongation bound.

Literature worth knowing (look it up yourself):
- Burby, Kallinikos and MacKay on the strong form of quasisymmetry. Their 2025 global result is on a toroidal annulus,
  and the case with an axis is left open.
- Garren and Boozer (1991): near-axis overdetermination at third order.
- Landreman and Sengupta (2019).

## How to work

- **No big Taylor expansions.** Go at most a few orders at a point. No Gröbner bases, certificates or numerical
  searches. Use computer algebra only for identities a reader can rerun in minutes.
- **Methods welcome:** Fourier expansion in $\chi$, structure equations, integral identities, maximum principles,
  analytic continuation, dynamics of flows, holonomy and index arguments.

## What is wanted, in order of value

1. A proof of (N), or of (N$_\sigma$).
2. A proof of (N) or (N$_\sigma$) under a hypothesis weaker than the exterior one, or for an open class of axes or
   tubes. One example of such a hypothesis: the field extends across a closed winding surface carrying a current sheet.
3. A reduction to a smaller, classical or two-dimensional problem, with a proof of equivalence.
4. Either of two outcomes:
   - a solution with non-Killing $\mathbf u$, for example with non-trivial holonomy or over $\mathbb C$;
   - a precise negative result: no argument of a stated type can work.

`result.md` is for a mathematician: statements, proofs, and what failed, with its exact scope.

## Setup at the start

- Started: 2026-11-30 19:58 (workstation time; the command date shows it). Time limit: 12 hours, until 2026-12-01 07:58.
- Cores: 8 (0-7). Memory: 6144 MB for all your processes together.
