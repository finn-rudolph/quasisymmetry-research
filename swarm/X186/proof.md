# Angular rigidity allowing arbitrary isodynamic levels

**CLAIM, internally checked.** This proof uses the checked smooth filling theorem on a smaller solid and checked local calculations at a rotational torus. It consists of this file, [rotation.md](rotation.md) and [sources.md](sources.md). The fixed-line case needs only this file and rotation.md.

## 1. Statement and reduction to a regular torus

**Theorem.** Let a smooth nowhere-zero magnetic field \(B\) and smooth scalar pressure \(p\) in a Euclidean solid torus satisfy
\[
 \operatorname{div} B=0,\qquad (\operatorname{curl}B)\times B=\nabla p .
\]
Suppose the complement of an embedded closed magnetic axis is filled by nested compact connected regular magnetic level tori of a smooth first integral, and \(p\) is constant on each torus. Use the filling conventions of [9bf982ee](../../knowledge/graph/9bf982ee.md) and [X162 §1](../X162/geometry.md#1-the-regular-interval). Pressure may be constant everywhere. On each torus suppose \(|B|\) is a periodic function, possibly constant, of one primitive integral phase in joint covariant and contravariant Boozer angles. The choices can be separate on every torus.

Then the axis is a circle and one group of Euclidean rotations preserves \(B\) and every given torus. There is an inner interval of varying-strength tori. On every varying-strength torus the phase \(M\vartheta-N\varphi\) has \((M,N)=\pm(1,0)\) in the positive meridian and zero-linking longitude. On a constant-strength torus the data do not specify a line, though the same phase can be used.

**The two rays.** The compact inner subsolids shrink to the axis since they are nested with that intersection. At a point of the axis take opposite short normal rays with endpoints off the axis, inside an embedded tube. Every sufficiently small enclosing torus meets both segments since the common base point is interior and both endpoints are exterior. For any smooth scalar constant on a sequence of those tori tending to the axis, its derivative in that normal direction must vanish. Otherwise along sufficiently short segments the differences from the value at the base point have opposite strict signs. The scalar is also constant on the axis by continuity, using shrinking intersections at each point with the same sequence. No comparison of the two intersection distances is needed.

In particular \(dp=0\) on the axis. Put \(L_B=|B|^2\). Force balance gives \(\nabla_B B=\nabla(p+L_B/2)\). Its projection to the normal plane along the axis is \(L_B\) times the curvature vector, nonzero somewhere since the axis is closed and regular. The two rays at such a point exclude a sequence of isodynamic tori tending to the axis. This argument excludes a wholly isodynamic filling even without angular assumptions.

Apply [9bf982ee](../../knowledge/graph/9bf982ee.md) on an inner solid consisting only of varying regular leaves and the axis. It gives the circle and a rotation generator \(R\) of least period \(2\pi\). On the regular interval use one transported marking. The leafwise closed forms
\[
 B^\flat|_{T_s},\qquad \iota_B\nu_s,\qquad
 \nu_s=dS/|\nabla s|
\]
with the level orientation are a coframe. Indeed the current is tangent by force balance, including at \(dp=0\) where it is parallel to \(B\). Solenoidality gives the other closedness, and the wedge is \(L_B\nu_s\). Normalized primitives give smooth period angles, unique up to origins in this marking, by the degree-one covering argument of [X162 §1](../X162/geometry.md#1-the-regular-interval). This is the joint Boozer convention. In particular \(Y=B/L_B\) and any fixed period vector are translations on each leaf.

On the inner solid \(R\) preserves the coframe, so acts by translations. Its period vector is integral, constant and primitive by continuity and its least period on the free tori. These tori are disjoint from the rotation axis, as also follows from the action in [5a3f3149](../../knowledge/graph/5a3f3149.md). Denote the smooth extension of that translation by \(Z\), so \(Z=R\) on the inner levels. Nonconstant angular data determine the annihilator line uniquely from any nonzero Fourier frequency. On the inner levels it is the line of \(Z\). Equality \(Z=R\) on a band implies \(R\) preserves the given leaves and \(B\), by the reconstruction below or the coframe and rotational metric.

**Local assertion.** The same equality extends past any interior frontier of an initial interval of equality. This assertion also applies on a regular collar with a given inner rotation of field and leaves. Indeed the rotation preserves the coframe there, hence gives that same fixed translation construction. A nontrivial rotation on a regular invariant torus preserving the coframe acts freely, since a translation with a fixed point would be identity and no torus lies in the rotation axis.

To see the reduction, take the frontier at level zero, with equality on the negative side. A varying leaf has an angular neighborhood, by persistence of a nonzero Fourier coefficient. There use [22ddbfcd](../../knowledge/graph/22ddbfcd.md). At an isodynamic leaf with some nonzero-frequency coefficient of \(L_B\) of finite transverse order, that coefficient is nonzero on both sufficiently small punctured sides, so use [f78b2eda](../../knowledge/graph/f78b2eda.md). Otherwise the complete transverse jet of \(L_B\) consists of flux functions by Fourier uniqueness in the smooth period angles. This includes every nonisolated isodynamic frontier and any interval of such leaves. We prove the local assertion in this last case below.

The local assertion precludes a first interior endpoint by taking the supremum of the initial interval. An included outer boundary follows by continuity. On every varying leaf invariance under \(Z\) forces the same primitive line by Fourier uniqueness, giving the pair stated above from the inner marking. This proves the theorem subject to the local assertion.

## 2. The rotational jet and the departure

Use the last case of §1. The coframe gives \(A=B\cdot Z\) and \((B\times Z)^\flat=w_s\,ds\) with leaf-constant coefficients. If \(w_s=0\) on the joining torus, then \(B\parallel R\) everywhere there and \(|B|=|A|/\rho\), impossible on a torus of revolution with cylindrical radius \(\rho\). Thus we can use
\[
 \nabla\Psi=B\times Z,\qquad \Psi=0\ \text{on the join},\qquad
 B=\frac{Z\times\nabla\Psi+A(\Psi)Z}{|Z|^2}.
\]
Reverse \(Z,R\) together if needed so \(\Psi\) increases toward the unknown side. Write \(p=p(\Psi)\). On a rotation-invariant collar take \(R=\partial_\phi\), \(\psi=\langle\Psi\rangle_R\) the rotation average, and
\[
 B_*=\frac{R\times\nabla\psi+A(\psi) R}{\rho^2}.
\]
These are the actual flux and field on the inner side. The two fluxes have the same differential on the join and are regular nearby. The reference levels are tori of revolution.

Here and below we use the following checked jet facts. The joining meridian has two simple radial turns, \(A\ne0\), and \(P_0=p'+\Phi'/2\ne0\) there, where \(\Phi(\psi)\) denotes the flux jet of the squared strength. Both the actual period slope and the reference azimuthal advance per poloidal circuit have nonzero transverse derivative. See [0eb11dc3](../../knowledge/graph/0eb11dc3.md), [M186 shell check](../M186/review/shell.md#what-must-hold-at-the-join) and [the closure and shear calculation](../M186/review/shell.md#closure-and-shear). These inputs require only the rotational jets with flux pressure, regular poloidal flux and constant strength jets on the levels. The known side can itself contain isodynamic leaves. The transfer of shear uses agreement on that side and smoothness. No assumption about the derivative of the pressure or the slope at other levels enters.

Put \(v=Z-R\), \(\alpha_B=B^\flat\) and \(\sigma_a=Z\log L_B\). The subscript \(a\) indicates an actual scalar before a change of variables in §3. Translations preserve \(L_B\) times volume, commute with \(Y\), and \(\mathcal L_Z\alpha_B\) vanishes on tangents by the coframe. Thus
\[
\begin{split}
 [Z,B]&=\sigma_a B,\qquad \operatorname{div}v=-\sigma_a,\qquad
 \mathcal L_Z\alpha_B=-h_a\,d\Psi,\\
 (\mathcal L_v g)(B,\cdot)&=-h_a\,d\Psi-\sigma_a\alpha_B,\qquad
 Bh_a=p'\sigma_a. \tag{1}
\end{split}
\]
For the last equality apply \(\mathcal L_B\) to the Lie derivative and use \(\mathcal L_B\alpha_B=dp+dL_B\). The result is \(d(\sigma_a L_B)-\sigma_a d(p+L_B)-L_Bd\sigma_a=-\sigma_a dp\). Both \(h_a,\sigma_a\) have zero \(Z\)-mean by periodicity. These identities agree with [M186, starting equations](../M186/review/modes.md#starting-from-the-field-equations).

Choose smooth period angles \((\theta,\beta_B)\) with \(Z=\partial_{\beta_B}\) and
\[
 Y=\tau_0(\Psi)(\partial_\theta+q_B(\Psi)Z).
\]
Here \(\tau_0\) is nowhere zero by regular flux, and \(q_B'\ne0\) by the jet input after shrinking the collar. We may take \(\theta\) oriented along the poloidal motion at the join. If one line is supplied on all the varying leaves of the filling, it is the inner line, so \(\sigma_a=0\) also on the isodynamic set. Then \(Yh_a=0\) implies \(h_a=0\) by density of irrational leaves and its zero mean. This proves the requisite common-action identities through arbitrary closed sets.

Suppose \(F=F_\epsilon=\sup_{D_\epsilon}|v|>0\) on arbitrarily short reference slabs \(D_\epsilon=\{0\le\psi\le\epsilon\}\). We may take the maximum on the last meridian (including its rotation orbits), by cutting at a maximizer. Flatness gives \(F^\delta=o(\epsilon)\) for every \(\delta>0\). For every fixed derivative order \(j\) and every small \(\gamma>0\), the following are \(O_{C^j}(F^{1-\gamma})\) on this slab,
\[
 v,\quad \Psi-\psi,\quad B-B_*,\quad \sigma_a,\quad h_a . \tag{2}
\]
Indeed interpolate \(v\) on one-sided product grids of mesh \(F^{1/m}\) using bounded \(m\)-th derivatives, giving \(O(F^{1-j/m})\) for \(j<m\). Take \(m\) arbitrarily large. Integrate \(R\Psi=-v\Psi\) around rotations, reconstruct \(B\), and use (1). Products of two such quantities or derivatives are **quadratic errors**, \(O_{C^j}(F^{2-\gamma})\) for all fixed \(j,\gamma\) as above. All estimates apply with \(F_t\) on any shorter slab, also when \(F_t=0\).

The rotation-frame mean of \(v\) is a quadratic error in value. Indeed integrate the derivative of \(\operatorname{Rot}_{-t}\exp(t Z)x\) over a full period. The \(Z\)-orbit stays within \(O(F)\) of the rotation orbit by flow comparison. Substituting the latter in the integrand costs \(O(F^{2-\gamma})\) by Taylor expansion there with (2) and bounded second derivatives on a fixed larger collar. This is the argument of [X155 §1](../X155/continuation.md#1-the-rotational-reference-and-the-error-size).

## 3. Keeping the exact source supports

Write \(D=\partial_\phi\), let \(T\) be the plane unit tangent in the direction of the poloidal part of \(B_*\), and put
\[
 b=|\nabla\psi|/\rho,\quad N_\perp=\nabla\psi/|\nabla\psi|,\quad
 \ell=1/(b\rho),\quad X=\ell N_\perp,\quad L=A/b,\quad
 \omega=L/\rho^2,\quad P=T+\omega D=B_*/b.
\]
Use \(\psi\) and a fixed meridian parameter transported by \(X\), so \(X=\partial_\psi\) and \(T=\partial_l\) in arclength on a single meridian.

Only the scalar sources need changing. There is a smooth map \(G\) from reference to actual levels such that
\[
 \Psi\circ G=\psi,\qquad G_*D=Z,\qquad
 G-\mathrm{id}=O_{C^j(D_\epsilon)}(F^{1-\gamma}).
\]
On the half-plane \(\phi=0\), move by the \(X\) flow until \(\Psi\) is the required \(\psi\). From this point follow \(Z\) for time \(\phi\). Periodicity makes the map smooth across the cut. It is the identity on the known side and a diffeomorphism on a sufficiently short collar by compactness and agreement of first jets. In particular it maps complete level tori onto complete level tori. The first displacement estimate follows by implicit differentiation, using \(X\Psi\) near one. For the flow estimate, the difference of the two flows solves a linear inhomogeneous equation with bounded smooth coefficients (integrate the derivative of \(Z\) between the two paths) and forcing \(v\) evaluated on the rotation path. All derivatives of those coefficients are bounded on a fixed collar for one period. This proves the asserted bounds also at slab ends.

Set \(\sigma=\sigma_a\circ G,\ h=h_a\circ G\). The replacements cost only quadratic errors in any fixed derivatives by (2), Taylor expansion at the reference point and bounded higher derivatives on the fixed collar. In (1) we may therefore use \(B_*,d\psi,\sigma,h\) in place of the actual quantities, to quadratic errors. In particular
\[
 Ph=(p'/b)\sigma+\text{quadratic error}. \tag{3}
\]
The exact \(D\)-modes of the new sources are their \(Z\)-modes on the correct actual torus. This avoids any requirement that a varying-strength interval contain a whole reference torus in physical space.

For \(D=in,\ N=|n|\ge1\), denote the size of a quadratic error in that mode by
\[
 E_n=C_{m,\gamma} N^{-m}F^{2-\gamma}
\]
for arbitrary fixed \(m\), by integration by parts. Constants can change between occurrences. We retain this convention under fixed polynomial losses in \(N\).

## 4. Mode conclusions and the two versions

Use the following two estimates proved in the accompanying files.

1. [Rotation estimate](rotation.md). For a mode with \(\sigma_n,h_n\) and their required derivatives negligible on the full slab, the same holds for the mode of \(v\) on the last torus, with at most polynomial loss in \(N\), uniformly for sufficiently large \(N\). More precisely one can use any error class \(C_m N^{-m} F^{1+\eta_0}\), all fixed \(m\), with fixed \(0<\eta_0<1\). For each fixed \(n\ne0\) the same implication follows from transverse integration alone.
2. [Changing lines](sources.md). For all sufficiently high modes, \(\sigma_n,h_n\) satisfy such an estimate on the whole slab, including any preassigned finite number of derivatives (with some \(\eta_0>0\)). For each of the finitely many remaining nonzero modes the mode of \(v\) is \(o(F)\) uniformly on the slab.

With one given line both sources vanish by §2 and only estimate 1 is needed. In the general case use estimate 2 first, then 1 for high modes. Sum with \(m>2\), including the mean from §2. The rotating frame \(T,N_\perp,R\) and its inverse are uniformly bounded, so \(|v|=o(F)\) on the last torus, contradicting the maximum. This proves the local assertion, hence both versions of the theorem.
