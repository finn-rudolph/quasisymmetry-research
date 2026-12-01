# An identity that proves $h_F\ge0$ on a closed quasisymmetric axis, or a proof that natural identities cannot

## The problem

*Motivation (one sentence, not part of the statement):* the statement below says that no exactly quasisymmetric
vacuum magnetic field has nested flux tori around a closed magnetic axis, written as an inequality for one Taylor
coefficient at the axis.

Everything is real and real-analytic. $\det(a,b,c)=a\cdot(b\times c)$.

**QS germs.** Let $\Gamma\subset\mathbb R^3$ be a closed embedded curve and $V$ an open neighbourhood of $\Gamma$. A
**QS germ along $\Gamma$** is a vector field $B$ on $V$ with $\nabla\times B=0$, $\nabla\cdot B=0$ (so $B=\nabla\chi$,
$\chi$ harmonic, possibly multivalued around $\Gamma$) such that, with
$F=|B|^2,\ G=B\cdot\nabla F,\ H=B\cdot\nabla G,\ W=\det(\nabla F,\nabla G,B)$:
1. $\Gamma$ is an integral curve of $B$, and $|B|=1$ on $\Gamma$;
2. $W\neq0$ on $\Gamma$;
3. there are real-analytic $h,w$ near $(1,0)\in\mathbb R^2$ with $H=h(F,G)$ and $W=w(F,G)$ near $\Gamma$.

**Constants.** At $(F,G)=(1,0)$: $h_F,h_{FF},h_{FFF}$ are the first three derivatives of $h$ in $F$; $\omega_F,\omega_G$
the first and $\ell_{FF},\ell_{FG},\ell_{GG}$ the second derivatives of $\log|w|$.

**Elliptic axis.** The 1-form $(h\,dF-G\,dG)/w$ is closed near $\Gamma$ and vanishes on $\Gamma$, so it is $d\psi$
with $\psi=0$ on $\Gamma$. The axis is **elliptic** if the Hessian of $\psi$ on the normal planes of $\Gamma$ is definite.

**Statement (N$_h$).** For every closed embedded curve $\Gamma$ and every QS germ along $\Gamma$: $h_F\ge0$.

**Objects along the axis.** $s$ is arclength in the direction of $B$, $T=\gamma'$. $N\to\Gamma$ is the normal bundle
with inner product $\langle\cdot,\cdot\rangle$, area form $\omega(a,b)=\det(a,b,T)$ and normal connection $\nabla$.
$k=T'$ is the curvature vector, $\kappa=|k|$, $\tau=\omega(k,\nabla k)/|k|^2$ the torsion. $M$ is the Hessian of
$\chi$ on $\Gamma$ restricted to the normal planes, a symmetric trace-free endomorphism of $N$, and $D=\nabla+M$, a
connection on $N$. Points near $\Gamma$ are $\gamma(s)+\xi$, $\xi\in N_s$; $f_n(s,\cdot)$ is the homogeneous part of
degree $n$ in $\xi$ of a function $f$, a polynomial on $N_s$. $\mathcal D$ is the derivation of fibrewise polynomials
induced by $D$: $\mathcal D\langle p,\xi\rangle=\langle Dp,\xi\rangle$, extended by the Leibniz rule.
**Level $n$** ($n\ge2$) is the set of conditions $(H-h(F,G))_m=0$ for $m\le n-1$ and $(W-w(F,G))_m=0$ for
$m\le n-2$, with $h,w$ expanded at $(1,0)$. A QS germ satisfies every level. The constants of level 2 are $h_F$ and
$W|_\Gamma$, of level 3 $h_{FF},\omega_F,\omega_G$, of level 4 $h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$.

## What is asked

**(A) Levels 3 and 4 in operator form.** Level 2 is $D^2k=h_Fk$ (known result 2). Write levels 3 and 4 the same way:
as $\mathcal D$-equations for $F_2,G_2,H_2,F_3,G_3,H_3$ and for $W_1,W_2$, with the constants and the sources explicit
and invariant (built from $k$, $M$, the higher multipoles of $\chi$ and the geometry of $\Gamma$). Say which components
are genuine conditions once the multipoles fixed by the $W$-equations are eliminated. Check your equations against the
attached polynomials (`polys/`).

**(B) The inequality.** Find an identity or inequality around a closed axis that removes the constants without a
sign ($h_{FF},\omega_F,\omega_G,h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$, and those of any higher level you use) and
proves $h_F\ge0$, that is (N$_h$). Or prove that no identity in a natural, precisely stated class can do this.
*Natural* means: the class is defined intrinsically (not by the regime of known result 7), and it contains the
identities (S4.1), (LM) and identities that use levels 3 and 4, so that it is not chosen to fail. Make the
obstruction explicit, with the near-circle analysis of known result 7 as the test case. By that analysis a successful
identity must use the reality of the data at subleading orders.

**Both outcomes count as success.** In order of value: a proof of (N$_h$); $h_F\ge0$ by an identity for a class of
closed axes or germs not covered below, or under a stated extra hypothesis; the precise negative. (A) is wanted in
any case.

## How to work

Geometry and beauty first. Work with invariant objects: the normal bundle with its connection $D$, the frame
$(k,Dk)$, the curve of metrics in the hyperbolic plane, the derivation $\mathcal D$, the closed loop and its holonomy.
Look for variational, Bochner-type and convexity structure, integral identities around the loop, and positivity. No
coordinate expansions and no long polynomials: a short, beautiful argument on a special case beats a long case
analysis. `result.md` is for a mathematician: statements, proofs, and what failed, with its exact scope.

## Known results (do not re-derive them)

Status: *proved* (a refereed proof or an exact computation confirmed independently); *outline* (refereed in outline:
the argument is sound, details not written out); *checked* (exact computation or hand derivation, not refereed).

1. **Tube coordinates (proved).** $u:=(\nabla F\times\nabla G)/W$ satisfies $\nabla\cdot u=0$, $[u,B]=0$,
   $u\cdot B=1$, $u\parallel B$ on $\Gamma$ (the strong form of quasisymmetry; conversely, a vacuum field with such a
   $u$ and $W\ne0$ on a closed field line $\Gamma$ satisfies 1-3 after $B\mapsto B/|B|_\Gamma$). Near
   $\Gamma$, $(\chi,F,G)$ are coordinates, $u=\partial_\chi$, $B=F\partial_\chi+G\partial_F+h\partial_G$, the volume form
   is $W^{-1}d\chi\,dF\,dG$, and $\nabla\cdot B=0$ reads $\partial_F(G/w)+\partial_G(h/w)=0$ (D). Hence $h=h_G=0$ at
   $(1,0)$, and the other derivatives of $h$ there follow from the constants (list in `polys/README.md`). Along each field line, in the
   time of $B$, $(F,G)$ solves the planar system $F'=G$, $G'=h(F,G)$, which preserves $dF\,dG/w$ and $\psi$; the axis is
   its equilibrium $(1,0)$. The axis is elliptic iff $h_F<0$.
2. **Level 2 in operator form (proved; the operator reading checked exactly for this brief).** $D$ preserves $\omega$:
   it is an $SL(2,\mathbb R)$-connection, dual to the linearised field-line flow $(\nabla-M)\xi=0$. On fibrewise
   polynomials the degree-preserving part of $f\mapsto B\cdot\nabla f$ is $\mathcal D$; $F_1=2\langle k,\xi\rangle$,
   $G_1=\mathcal DF_1$, $H_1=\mathcal D^2F_1$. Level 2 is $D^2k=h_Fk$, and $W|_\Gamma=4\omega(k,Dk)=:4\omega_0\ne0$
   is constant. So $(k,Dk)$ is a frame of $N$ in which $D$ is constant ($D$ maps $k\mapsto Dk\mapsto h_Fk$). Up to a
   fixed isometry, the inner product of $N$ read in this frame is the point
   $z=a+iy:=(-\langle k,Dk\rangle+i\omega_0)/(\omega_0|k|^2)$ of the upper half plane, $y=\kappa^{-2}$; its hyperbolic
   speed $|z'|/y$ is $\sqrt2\,|\operatorname{sym}\nabla u|$ on $\Gamma$. Level 2 imposes no condition: any curve $z(s)$
   and constants $\omega_0\ne0$, $h_F$ give $\kappa,\tau,M$. $u$ is Killing iff $z$ is constant; a closed Killing axis is a
   circle with $\tau=0$ and $h_F=|Mk|^2/|k|^2\ge0$.
3. **Loop identities (proved).** With $\langle\cdot\rangle$ the mean around a closed axis,
   $$h_F\langle|k|^2\rangle=\langle|Mk|^2-|\nabla k|^2\rangle=\langle2\langle Mk,Dk\rangle-|Dk|^2\rangle,\tag{S4.1}$$
   from $\langle k,D^2k\rangle=\langle k,Dk\rangle'-|\nabla k|^2+|Mk|^2$; and
   $$h_F=\big\langle|Dk|^2/|k|^2\big\rangle-2\omega_0\big\langle\tau/|k|^2\big\rangle,\tag{LM}$$
   the mean of $(\langle k,Dk\rangle/|k|^2)'=h_F-|Dk|^2/|k|^2+2\omega_0\tau/|k|^2$. So (N$_h$) says
   $\langle|\nabla k|^2\rangle\le\langle|Mk|^2\rangle$ on every QS germ along a closed axis; planar closed axes are never
   elliptic, and elliptic ones have $-h_F\le\langle\tau\kappa^{-2}\rangle^2/\langle\kappa^{-4}\rangle\le\langle\tau^2\rangle$.
   Level 2 alone allows elliptic closed axes on every closed curve with $\langle\tau\kappa^{-2}\rangle\ne0$ (outline), so
   a proof must use levels $\ge3$. Level 2 is the "$\sigma$ equation" of first-order near-axis theory (Garren and
   Boozer 1991; Landreman and Sengupta, J. Plasma Phys. 2018); (LM) is its mean, (S4.1) its $\kappa^2$-weighted mean.
4. **Reality must enter (proved).** In $\mathbb R^{2,1}$, equivalently for complex-valued harmonic $\chi$ on a real
   tube, there is a QS germ with Killing $u$, a closed (circular) axis and $h_F<0$ (there the formal analogue of
   $|Mk|^2/|k|^2$ equals $h_F<0$). So no identity
   valid over $\mathbb C$ proves (N$_h$). Definiteness enters e.g. through $|Mk|^2=-\det(M)|k|^2\ge0$ and the Bochner
   identity $\Delta F=2|\nabla\nabla\chi|^2\ge0$.
5. **Level 3 (proved; the displayed form checked exactly for this brief).** For $n\ge3$ the harmonic part of $\chi_n$
   (the $2^n$-pole) is fixed algebraically by $(W-w)_{n-2}=0$ from lower data. With the sextupole eliminated, level 3 is
   one real condition, "$h_{FF}$ is constant along $\Gamma$":
   $$\frac{A_0}{\kappa^4}=h_{FF}-\omega_F\big(\omega_0^2(y^2-3a^2)+2h_F\big)-2\omega_G\,\omega_0^3\,a|z|^2
   +\big(\omega_G\,\omega_0^2|z|^2-2\omega_F\,\omega_0\,a\big)',$$
   with $A_0$ free of constants, a polynomial in $k,Dk,M,\nabla M,\nabla^2M$ (`polys/C3.txt` is $A_0-\kappa^4$ times
   the right side). Solutions of levels $\le3$ depend on an arbitrary function and include non-Killing ones.
6. **Level 4 (proved).** With the octupole eliminated and $M\ne0$, level 4 adds two real conditions: one fixes
   $[M,\nabla^3M]$ in terms of lower derivatives, the other ("$h_{FFF}$ is constant") is quadratic in $J=\operatorname{Im}(\bar QQ'')$ (notation of
   `polys/README.md`; $[M,\nabla^2M]=8J$ times the rotation by $-\pi/2$) with positive leading coefficient,
   so $h_{FFF}\ge\Xi(s)$ along the axis, for an explicit function $\Xi$ of $k,Dk,M,\nabla M$ and the other constants
   (the place where reality enters the level-4 equations). Whether levels
   $\le4$ have real non-Killing solutions along a closed axis is open. (N$_h$) is known for: Killing $u$ (2); planar
   axes (3); $M\equiv0$ on an arc (level 4 then forces Killing; proved); germs near nondegenerate helical Killing data
   at one axis point (an open set; proved); axes near a circle (7, last item; outline).
7. **Near a circle: where the decision lies (the test case; exact statements and scalings in `near_circle.md`).**
   Consider closed axes $\varepsilon$-close to a circle, with $W|_\Gamma$ of order $\varepsilon^2$ and bounded multipoles of order $\le4$.
   - At leading order, levels 3 and 4 collapse to one conservation law (proved). It admits closed elliptic axes:
     single Fourier modes, for suitable signs and large amplitude (checked).
   - These axes are excluded only at subleading orders. First, a combination free of constants carries a positive
     factor (proved). Then, on an exceptional set of modes, a non-vanishing minor at second order in the amplitude
     excludes them (proved).
   - Consequence (outline): no QS germ with $h_F<0$ has its axis $H^8$-close to a circle (length and $|B|$
     normalised) if $B$ is bounded on a tube of fixed radius around the axis.

## Setup

- Time limit: 4 hours from the start time below.
- Cores 8-15 (pin your processes, e.g. `taskset -c 8-15`); 4 GB of memory for all your processes together. No cluster.
- Python 3.12 with sympy and mpmath: `~/Code/lanes/.venv/bin/python`. Use it to verify identities (exact symbolic
  checks a reader can rerun in seconds), not for Gröbner bases or elimination. Singular is installed system-wide;
  do not use it for elimination either.
- Attached: `polys/`, levels 3 and 4 as exact polynomials, with conventions (`README.md`) and a loader (`ring.py`),
  for checking only; `near_circle.md`, the details of known result 7.

## Setup at the start

- Started: 2026-12-01 09:03 (workstation time; the command date shows it). Time limit: 4 hours, until 2026-12-01 13:03.
- Cores: 8 (8-15). Memory: 4096 MB for all your processes together.
