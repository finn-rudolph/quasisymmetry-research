# X140 · Vacuum shells, accumulating tori and the integer transform

**CLAIM, written proofs pending independent review.** For a smooth vacuum
filling with a definite axis label, any one of the following forces
$B=c\nabla\phi$ about a line, $c\ne0$ constant.

* **2.a** — a nonempty open interval of Boozer QS tori.
* **Regular accumulation** — infinitely many distinct QS tori tending to a
  regular level in the filling.
* **Axis accumulation** — infinitely many distinct QS tori shrinking to the
  axis.

The coprime integers may vary from torus to torus in **all three** statements.
This would exclude the requested nonaxisymmetric field also in Question 1
for these vacuum fillings, including $\iota(0)=N$. The field conclusion
holds throughout the connected vacuum region by analytic continuation.
No example is claimed.

**Read first for all three statements** —
[continuation.md](continuation.md) §§1–4,
[moment.md](moment.md) §§1–6 and [periodic.md](periodic.md) §§1–4.
These three files are the complete short proof. They use just one
specialized theorem, [(N)](../../lean/statements/N.md), exact ACCEPTED
[2f15dd88](../../knowledge/graph/2f15dd88.md), in the smooth formulation
[a221f893](../../knowledge/graph/a221f893.md) from
[M156 §0](../M156/composition.tex). The reference to Lean is to the
statement. No new computation, level-five analysis, X62, C7 or optional
rank-one argument is required. [S5](../../rounds/R21/strategy/strategy.tex)
is the unrefereed proposal. The proofs here derive the steps used.
I found no counterexample to those steps.

**Stronger, with a longer proof** — I also claim 2.a and regular accumulation
without a definite axis label, even without any interior foliation of
the compact solid bounded by the collar. At the axis the extension covers
all foliations admitting a smooth defining function with any nonzero
finite-order jet there. The periodic case with only flat defining functions
at the axis has a precise remaining field problem. See §§4–5 below.
These extensions can be reviewed separately.

## 1. Interval theorem and referee route

### Exact setting

Use a connected open region in Euclidean three-space. The field $B$ is
$C^\infty$, nonvanishing, curl free and divergence free. The filled tube
has an embedded closed magnetic orbit $\Gamma$ and a smooth first
integral $\rho=0$ on it. Its positive levels $0<\rho<\rho_*$ are regular
nested embedded compact invariant tori filling the punctured tube,
enclosing compact inner solids and shrinking to $\Gamma$. For the short
theorem, **some** smooth first integral for the same foliation near the
axis is critical on $\Gamma$ with definite transverse Hessian there.
The supplied $\rho$ itself can have zero jet. Smooth means $C^\infty$.

A selected leaf has nonconstant $|B|=b(M\vartheta_B-N\varphi_B)$
in the joint Boozer coframe of that filling, with coprime integers. The
literal angular definition includes $M\iota=N$. The short theorem applies
if all leaves in $\rho_1<\rho<\rho_2$ are selected, for any
$0<\rho_1<\rho_2<\rho_*$. A smaller interval suffices. No irrational
transform or arithmetic hypothesis is imposed. For $B=c\nabla\phi$
every invariant torus is a union of full rotation orbits and
$u=\partial_\phi/c$ is a normalized Killing witness. The surviving
angular case is resonant, with $B(|B|^2)=0$.

### Proof and what to check

1. [Continuation §§1–2](continuation.md). Normalize the vacuum potential
   to period $2\pi$. On its section disk the magnetic area is
   $\omega=ds\wedge d\theta$ and the return is
   $P(s,\theta)=(s,\theta+2\pi\iota(s))$. In potential time $t$,
   $B=f\partial_t$ with $f=F=|B|^2$. The two surface forms give Boozer
   angles $\theta+\iota t,t$ even on rational tori. Split the selections
   into three types, passing to a sequence if needed. For $M=0$ the
   common kernel of the section differentials of $f(\cdot,t)$ would be a
   line field on the disk tangent to a boundary circle. A bounded complete
   magnetic orbit cannot be straight, which rules out a common zero
   of all those differentials. Resonance on a uniqueness set gives
   $G=B(F)\equiv0$ and [moment §6](moment.md) applies.
2. In the remaining, transverse, case put
   $X=\nabla F\times\nabla G$, $W=B\cdot X$. The Hopf argument in
   [continuation §2](continuation.md) gives $W\ne0$ somewhere on **each**
   magnetic line of a selected torus. On one fixed disk write $X$ at
   $t=0$ as $N_0+W_0\partial_t$ with $W_0\not\equiv0$. The identities
   (2) for the numerator propagate in the analytic charts for every
   time and every iterate. They use no normal derivative of a single
   QS equation.
3. [Continuation §3](continuation.md). If irrational radii are dense,
   recurrence on each such circle makes both components of $V=N_0/W_0$
   depend only on $s$ wherever defined. Hopf kills its radial component.
   The seam makes $\lambda+\iota$ rational and constant between bad
   circles. A first nonzero Taylor coefficient across each whole bad
   circle matches the constants. The field extends smoothly at the
   centre in definite action coordinates and even analytically by
   integration of one divergence equation. Thus (4) gives a normalized
   pair with
   $$
     u=\partial_t+\lambda(s)\partial_\theta,\qquad
     d\Psi=(B\times u)^\flat=-\lambda(s)ds,\qquad
     \lambda=c_0-\iota.
   $$
   $P\circ\exp(2\pi V)$ has finite order and preserves a nonzero
   covector at the centre, hence is identity. Thus $N/M=c_0\in\mathbb Z$,
   $|M|=1$ in this marking. A nonzero $\lambda(0)$ makes the pair elliptic
   and violates (N). Otherwise §3 below applies. The resulting azimuthal
   field contradicts transverse selection.
4. [Continuation §4](continuation.md) and [periodic.md](periodic.md).
   Failure of density gives a rational interval, hence $P^q=1$ on the
   entire disk by analyticity. The divergence numerator (5) vanishes.
   The waveform form $\langle f_t\,df\rangle/\langle f_t^2\rangle$
   is closed where defined, with nonzero period on a selected circle.
   At waveform zeros a rank-two Fourier mode gives an elliptic pair at
   a closed orbit, excluded by (N). A rank-one mode uses the weighted
   leading term of $dr\wedge dJ$ in (8). With no such modes the mean is a
   submersion. Both latter cases give analytic removal of the form,
   contradicting Stokes. Density is used only in step 3.

An alternative to steps 3–4 after obtaining (2),(5) is
[solid.md §§2–4 through (60) and the two shorter endpoints](solid.md).
Every genuine pole would lie on a smooth closed curve. On interior
primitive levels approaching an innermost pole the waveform would have
arbitrarily short periods, forcing analytic flatness of $G$. With poles
removed, area recurrence and local injectivity of $(F,G)$ give finite
order of $P\circ\exp(2\pi V)$, then a fixed point gives identity.
This also proves the periodic alternative without waveform division.

## 2. Accumulation with varying pairs

Keep the setting of §1. Instead of an interval take distinct selected
levels $\rho_n\to\rho_\infty$.

* **Regular limit** $0<\rho_\infty<\rho_*$. Every smooth function
  vanishing on the circles is flat on the limit by radial Taylor expansion
  and tangential differentiation. Apply this in the smooth chart and
  then transfer the zero jet to analytic coordinates.
* **Axis limit** $\rho_\infty=0$. Every ray from the section centre
  meets every sufficiently small enclosing circle. All homogeneous
  Taylor coefficients vanish on every direction. This requires no
  eccentricity estimate, constancy of the initial axis speed, or
  hypothesis about extrema of $|B|$ on $\Gamma$.
* A missing **outer edge** is outside the argument. A regular boundary
  limit works if the vacuum field extends across it and the regular
  smooth collar extends up to it, as in [solid.md §1](solid.md).

Pass to a subsequence of one type. All cleared analytic identities of
§1 are independent of the integers. The one delicate derivative is (5).
For any local defining label $\sigma$ put $A_0=N_0(\sigma)$ and
$E_0=W_0\operatorname{div}_\omega N_0-N_0(W_0)$. On selected circles
$A_0=0$ and $W_0\,dA_0=E_0\,d\sigma$ by **tangential** differentiation,
[continuation (6)](continuation.md). Both vanishing differences are flat
at the limit. At a regular circle $d\sigma\ne0$. At the centre a
definite label, or any nonflat one, gives a nonzero formal component of
$d\sigma$. Formal series have no zero divisors, so $E_0$ is flat and
analytic, proving (5). The rest of §1 is unchanged. For one fixed
definite filling only finitely many selections are possible in any
compact inner solid unless the field is azimuthal.

## 3. Standalone integer theorem for normalized pairs

**CLAIM** — [moment.md §§1–5](moment.md), independent of (N). Let
$(B,u)$ be a smooth pair along a closed embedded curve $\Gamma$ in
the sense of [N](../../lean/statements/N.md), so only $C^1$ regularity
of $u$ is required. Assume $d\Psi=(B\times u)^\flat$ with
$\Psi=\Lambda(s)$, $\Lambda'(0)=0$, for a smooth first integral $s$
zero and critical on $\Gamma$ with definite transverse Hessian. Then
$\Gamma$ is a circle, $B=c\nabla\phi$, $u=\partial_\phi/c$, and
$\Psi$ is locally constant. The proof recovers smooth one-sided
$\Lambda'$ by division on a Morse diameter. If invariance of $s$ is
omitted, the flat case also follows using C7
[edee85c6](../../knowledge/graph/edee85c6.md), proved ACCEPTED.

For the calculation read (10)–(14). They rederive the flux Hessian
identity of [9307579c](../../knowledge/graph/9307579c.md) without
ellipticity. In unit axis speed write $k$ for curvature, $y$ for
torsion, $x=k'/k$, $r=x^2+y^2$, $E=r+k^2/4$,
$S=xy'-yx'+(E+r)y$ and $J=k e_2$ in the binormal direction.
For $G=O(\delta^3)$ the trace and differentiated trace give
$E'=0$ and $D_J(\Delta G/4)=-4S''$. Full frame matrices and their
contractions are in §2 of that file. The cubic is
$-2\Lambda''(0) k Q Q_b$ where $Q$ is the definite quadratic of $s$.
Integration gives $\Lambda''(0)=0$ by strict positivity of the
binormal moment of $Q Q_b$. Thus $S$ is constant. The transverse
return is a shear preserving $Q$, giving $\oint y/k^2=0$.
These constraints force the circle. The first nonzero potential
difference from the azimuthal one would give a planar harmonic leading
term of $G$ with only one nodal line, impossible. The factorization
of the primitive is essential for the Killing assertion about a
particular witness, as the axial shear in [moment §7](moment.md) shows.

The brief's two intermediate expressions differ by exactly
$-16(yE')'$ when the binormal-square equation is still pending.
[Moment §2](moment.md) derives this directly from the same matrices,
with an [exact internal scalar check](moment_residual.txt).
The final identity under $G=O(\delta^3)$ is the same.

## 4. Optional extension past the definite-label case

**CLAIM, longer proof.** No normalized pair along an embedded closed magnetic
orbit has a strict transverse extremum of its primitive. Strict means
one strict sign off the axis after subtracting the axis value. This
would exclude every pair in [b43e3abd](../../knowledge/graph/b43e3abd.md),
which assumes that strict extremum and $W=0$ on the axis. In the dense
irrational case the analytic primitive from continuation §3 automatically
has this property, since it is constant on the shrinking circles and
has a nonzero leading term on some ray. The periodic case was already
excluded for regular accumulation or an interval without a label
hypothesis at the core. This proves the claimed extension of 2.a and
regular accumulation to all smooth fillings, and of axis accumulation
to every filling with some nonflat defining function.

Review in this order. Each row is a **CLAIM** with its written proof.

| File | Reduction or contradiction |
|---|---|
| [degenerate.md](degenerate.md) | Trapping gives analytic periodic $u$. The nonzero-$W$ axis theorems and the maximum principle exclude that case. At zero Hessian (20)–(21) match the accepted X62 periodic theorem, with a separate check of its hypotheses. Rank one with shear $\alpha\ne0$ remains. |
| [constant_energy.md](constant_energy.md) | If $G=O(\delta^3)$, the modified moment equations lead to (26). The short Killing derivative proof in §4 finishes the strict case. The fourth-order trace (27) and closure give a separate check. |
| [mixed.md](mixed.md) | Otherwise $G_2=4bXY$, $b\ne0$ after a shift. The sign bound (29), rational system (30)–(31) and companion constraint are the input to the next five files. |
| [algebraic.md](algebraic.md) | $1/k^2,m$ are algebraically independent. Finite-time poles have two exact internal contradictions, §§2–3 and §4. |
| [surface.md](surface.md) | An algebraic state over those two variables fails at $k^2=\infty$. In particular $k^2,m,E$ are independent. |
| [dimension.md](dimension.md) | The companion equation at large $E'$ bounds the transcendence degree by three. |
| [energy.md](energy.md), [angle.md](angle.md) | Over $E=\infty$ with $k^2/E,m$ independent, all bounded and unbounded angular branches fail. Check tied orders and the corrections in (41) onward. |

Additional specialized inputs here are [f27f23fa](../../knowledge/graph/f27f23fa.md),
[568b700f](../../knowledge/graph/568b700f.md) and the periodic result
[409e2084](../../knowledge/graph/409e2084.md), exact ACCEPTED.
[379126e2](../../knowledge/graph/379126e2.md) guided the constant-energy
analysis. The altered shear equations are treated directly.

**CLAIM** — [extremum.md](extremum.md) extends the result to a
possibly non-strict primitive extremum, with precisely the azimuthal
field and possible axial witness shear (57). In particular, with
$W$ nontrivial in every tube, even a non-strict extremum is impossible.
[solid.md](solid.md) now proves the collar theorem. A smooth nonvanishing
vacuum field on a connected neighbourhood of a compact solid torus,
tangent to its boundary, needs only a regular smooth invariant collar.
A QS subinterval or regular accumulation there forces the azimuthal
field. No interior axis or foliation need be given. The primitive on the
enclosed disk has an extremum and (60) supplies its closed orbit.

## 5. Remaining axis accumulation and other consequences

All results in this section are **CLAIM**, with proofs in the linked
files. Here $H=B(G)$ and $\mathcal T=\det(\nabla F,\nabla G,\nabla H)$.

* [flat.md](flat.md), [weak.md](weak.md) and
  [regularity.md](regularity.md). The only remaining nonazimuthal
  accumulation at an axis has finite return $P$, constant $F$ on
  the axis, $\mathcal T=0$ in the tube and $W$ nowhere zero off the
  axis. Conversely such a field would admit a smooth flat defining
  label selecting infinitely many transverse tori of one helicity.
  This is an existence statement about a choice of label **conditional
  on the field**. Equation (54) gives an equivalent rotating waveform
  with a disk homeomorphism analytic and invertible off the centre.
  The magnetic area label cannot even be $C^5$ there. Eventual ordering
  of leaves along analytic arcs also suffices to exclude this case.
  The failure of (6) to recover divergence when all jets vanish is the
  specific limitation. There is no construction of the field.
* [symmetry.md](symmetry.md) and [flat.md](flat.md). In (54) the
  order of $P$ is at most two in rank one, at most three in rank two.
  Improper Euclidean symmetries of the axis are excluded. Rank-one
  uniqueness also holds for the folded maps specified there.
* [weak_all.md](weak_all.md) treats zeros of $B\cdot U$ in the weak
  problem. [product.md](product.md) shows that vanishing of
  $\mathcal T$ on an open set forces magnetic return of order at most
  three in a compact invariant vacuum solid, without a supplied
  foliation. This does not force the field to be azimuthal by itself
  in the present arguments.
* [individual.md](individual.md), [single.md](single.md) and
  [selection.md](selection.md) distinguish a geometric candidate
  from selection by a fixed defining function. Outside the azimuthal
  case there are only finitely many candidate tori in a compact solid,
  even varying labels, unless $\mathcal T\equiv0$ and there is a
  transverse candidate. In that exception there would be an annulus
  of candidates. For finite return, any **finite nested** collection
  can be fitted by one analytic definite label. The construction does
  not fit an interval with a single label.
* [resonance.md](resonance.md) and [resonance4.md](resonance4.md).
  On a single smooth embedded invariant torus $S$ with $F$ nonconstant
  and $G=0$, no filling required, either $G=O_S(3)$ or
  $\mathcal T=O_S(4)$ forces the azimuthal field. Here $O_S(j)$
  means vanishing through normal order $j-1$. The second test with
  arbitrary shear uses the long mixed argument only when the chosen
  extremal line has both nonzero shear and a nondegenerate extremum
  transverse to the line on $S$. The other cases have a short proof in
  resonance4.md by the moments. A separate proof covers
  $\mathcal T=O_S(5)$, or order four with identity linear return on
  regular lines. The torus equation $G|_S=0$ alone is left open.
* Beyond the strict-extremum hypothesis of [b43e3abd](../../knowledge/graph/b43e3abd.md), see
  [circle.md](circle.md), [axis_moments.md](axis_moments.md),
  [uniqueness.md](uniqueness.md) and [rates.md](rates.md). Every
  normalized pair on a planar axis is rotational with circular axis,
  even for indefinite flux Hessian. At fixed unit speed a prescribed
  noncircular oriented axis admits at most 32 pair germs, at most
  eleven for constant curvature and at most one with $dG=0$ on the
  axis. These bounds do not require the long mixed exclusion.
  [sign.md](sign.md) and [zero_shear.md](zero_shear.md) use that
  exclusion to show that a nonrotational rank-one primitive requires
  a cusp, and for $dG=0$ the binormal quadratic of $G$ never vanishes
  on a noncircular axis. Classification without the extremum remains open.

For the optional waveform and shorter finite-order tests the level-five
and real-axis inputs used where indicated in the files are M145 (H)
and the M147 composition, [8af2d63b](../../knowledge/graph/8af2d63b.md),
[d25aee00](../../knowledge/graph/d25aee00.md),
[30ee138c](../../knowledge/graph/30ee138c.md),
[c398917b](../../knowledge/graph/c398917b.md) and
[38754102](../../knowledge/graph/38754102.md), exact ACCEPTED.
The level-two torsion condition [4e61c220](../../knowledge/graph/4e61c220.md)
is rederived where needed.

## 6. Evidence, limits and next work

[Checks and replay instructions](checks.md) identify the exact internal
algebra checks and their transcripts. They check identities and
eliminations, with separate scalar Frenet and trace calculations, and
two ways of treating the finite Laurent obstruction. They do not
independently establish the analytic or valuation arguments.
The exploratory direct symbolic substitution [chart.py](chart.py)
timed out at 900 s and is unused. Earlier naive substitutions were
replaced by smaller structural calculations. The full replay matched
all 29 transcripts. The additional scalar residual diagnostic also
matched on rerun. No run is outstanding and no cluster request was made.

**Heuristic.** The distinction that matters for finite selections is
whether one label supplies their transverse measures. The area constraint
survives an accumulating sequence at a regular level, while finitely many
transverse derivatives may be fitted separately. A fully flat label can
hide that constraint at the core only if the field admits the rigid
periodic waveform above.

**Next work.** First rederive (2), (6), (14) and the rank-one zero
removal in periodic.md from scratch, about 1–2 h of referee time, no
cluster. Then assign separate 4 h reviews of the shear reduction and
of the valuation split, with one core and 3 GB for replay. A subsequent
4 h investigation could test the waveform (54) against harmonicity
at its first nonradial area coefficient, starting in the rank-two
order-three case, or apply (91) and the general moments to residual
hyperbolic axes. No evidence here settles arbitrary one or two isolated
QS tori, a missing outer edge, or fields with current or pressure.
