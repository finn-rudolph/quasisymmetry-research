# M295 · A closed-form analytic field that is quasisymmetric on one flux surface

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside round R25's aim. The user asked for it on 20 Dec:
"a closed-form example of an analytic field that is QS on a single surface".

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation) and the setting of
[Question 2](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface).
Construct, **in closed form** (defined below), a pair $(\mathbf B,p)$ and a torus $S$ with these properties:

1. **Equilibrium.** On a solid torus $U\subset\mathbb R^3$, $\nabla\cdot\mathbf B=0$ and
   $(\nabla\times\mathbf B)\times\mathbf B=\nabla p$. Force-free fields ($p$ constant) and vacuum fields are allowed;
   say which class you are in. $\mathbf B$ is real analytic in Cartesian coordinates on $U$, including the axis, and
   nowhere zero.
2. **Nested tori.** There is a closed magnetic axis $\Gamma\subset U$, and a first integral $\psi$, with $p=P(\psi)$,
   whose regular levels are nested embedded tori filling $U\setminus\Gamma$. $\psi$ need only be smooth.
   With constant pressure the field does not fix $\psi$: choose it.
3. **No symmetry.** No line $L$ exists such that $\mathbf B$ is invariant under all rotations about $L$. For analytic
   $\mathbf B$, prove the stronger statement: no nonzero Euclidean Killing field commutes with $\mathbf B$ on any open
   set. Then no screw symmetry exists either.
4. **One QS surface.** $S=S_{s_0}$ is one regular level on which
   $|\mathbf B|=b(M\vartheta_B-N\varphi_B)$ holds exactly in Boozer angles of $S$, with $(M,N)$ coprime and $b$
   nonconstant. The torus may be resonant or transverse. Nothing is asked of the other tori.
5. **Shape.** $S$ is not a surface of revolution about any line.

**Closed form** means the following.
- $\mathbf B$, $p$ and the data that define $S$ are given by finitely many explicit expressions. These may use
  rational, algebraic, exponential, logarithmic and trigonometric functions, and named special functions (Bessel,
  elliptic, hypergeometric).
- Parameters are explicit numbers: rational numbers, or roots of explicit equations with certified isolation.
- $S$ may be given implicitly in one of three ways: as a regular level set of an explicit function, as the union of
  the field lines through an explicit curve, or as the image of an explicit chart.
- $\psi$ may be any smooth function that is shown to exist, because with constant pressure it is a free choice.
- Field lines need not be integrable in closed form, provided the QS property is proved exactly.

Not allowed: perturbative existence (small amplitude, large $m$), fixed points of iterations, infinite series whose
coefficients are given only by a recursion, and numerical solutions. Every property 1–5 must have a written proof
or an exact check: symbolic identities, plus interval arithmetic for inequalities on explicit compact sets.

## What is known that the problem needs

1. **No closed-form example exists in the repository.** The examples for Question 2 are perturbative:
   - X141, resonant vacuum QA with $\iota=0$ ([99f4cd15](../../knowledge/graph/99f4cd15.md));
   - X144, force-free QH with $(M,N)=(1,2m)$, $\iota=m$, large $m$ ([a808ac75](../../knowledge/graph/a808ac75.md));
   - X148, QA and QH with $dp\ne0$ ([d4dd018b](../../knowledge/graph/d4dd018b.md)).

   M187 proves the X144 and X148 examples analytic through the axis
   ([2c218e3f](../../knowledge/graph/2c218e3f.md), [7a6b145b](../../knowledge/graph/7a6b145b.md)). Each exact field
   is a fixed point near an explicit seed. The leading correction of X144 is explicit
   ([spin-checks.md](../X144/spin-checks.md), "Explicit leading correction"). The selected tori of these examples are
   not surfaces of revolution, for the reasons in
   [rounds/R25/qs_torus_shape/answer.md](../../rounds/R25/qs_torus_shape/answer.md) (the "axis lemma"; graded CLAIM
   except for X148 QA).
2. **Every explicit toroidal family checked so far has no QS torus:**
   - Landreman's integer and sheared families, and Issan's families, on every regular pressure torus
     ([a8cbc327](../../knowledge/graph/a8cbc327.md));
   - López and harmonic-morphism vacuum fields with rational data ([c88d7cfc](../../knowledge/graph/c88d7cfc.md);
     the rational case of [fed719ab](../../knowledge/graph/fed719ab.md));
   - the harmonic-morphism class, which has no torus with $M=0$ at all ([2229f7c4](../../knowledge/graph/2229f7c4.md));
   - the Jacobi vacua ([b640a3af](../../knowledge/graph/b640a3af.md));
   - the separated ellipsoidal Beltrami fields ([0c055d3d](../../knowledge/graph/0c055d3d.md));
   - the Gardner deformation ([0d9f7da2](../../knowledge/graph/0d9f7da2.md)).

   The common tool is the rank condition ([caa0259d](../../knowledge/graph/caa0259d.md)). With $F=|\mathbf B|^2$
   and $G=\mathbf B(F)$, QS on $S$ forces $d_SF\wedge d_SG=0$ on $S$. That is one equation in two variables. The
   torus has one function of one variable as freedom, and a family adds finitely many parameters. So an explicit
   family tested after the fact generically fails. With $dp\ne0$ the tori are the pressure levels, which removes
   even that freedom.
3. **Field lines all closed, constant pressure: QS on one torus is a condition on the field alone.** Take
   M183 Proposition A ([result.md §1](../M183/result.md); [93bf8dad](../../knowledge/graph/93bf8dad.md), ACCEPTED
   for the smooth one-turn class $\mathcal K$). In a line-time chart
   $X:D\times\mathbb R/T_0\to U$ with $X_\tau=\mathbf B/F$, a torus $S_C=X(C\times S^1)$ over a curve $C\subset D$ is
   QS in some filling if and only if $C$ is a **candidate**:
   - **(R)** $F|_{S_C}$ is independent of $\tau$ and nonconstant (resonant); or
   - **(T)** $F|_{S_C}=\tilde b(\tau+k(\sigma))$ (transverse), with the sign condition (1.1) on $k'$.

   Any finite nested set of candidates is realized by one smooth filling. In vacuum
   ($\tau$ = the potential, $\beta=0$), (T) with $M\ne0$ needs $k$ strictly monotone. The case $M=0$ would make $F$ a
   function of the potential, which is open ([7903ea55](../../knowledge/graph/7903ea55.md)). X141 is of type (R) and
   X144 of type (T). Proposition A reproduces X144 §5 exactly.
4. **Restrictions.**
   - A resonant QS torus has $p'(s_0)=0$ ([bde114cd](../../knowledge/graph/bde114cd.md)).
   - A transverse QS torus in a smooth vacuum filling is itself open ([3c2a0e8c](../../knowledge/graph/3c2a0e8c.md)).
   - In vacuum, a torus of revolution forces $\mathbf B=c\nabla\phi$ inside it (answer.md §1). So a nonsymmetric
     vacuum example satisfies property 5 automatically.
   - An analytic QS shell forces a rotation ([da88e81d](../../knowledge/graph/da88e81d.md)). So the example must be
     QS on isolated tori.
5. **Closed forms elsewhere.**
   - Exact QS surfaces in closed form exist only as local vacuum solutions near a surface in slab and cylinder
     geometry: the travelling waves of [refs/Exact_QS_surface.tex](../../refs/Exact_QS_surface.tex), §"Solutions of
     the QS equation in different geometries". They have no axis and no torus in $\mathbb R^3$.
   - The explicit nonsymmetric toroidal equilibria come from coordinate ansätze in field-line coordinates. Issan
     ([refs/equilibria_arbitrary_field_periods.tex](../../refs/equilibria_arbitrary_field_periods.tex), appendix
     "Origin of the equilibria") sets $\mathbf B=\partial_\zeta\mathbf x$ with finitely many $\zeta$-harmonics, and
     force balance reduces to separable linear ODEs. Landreman ([refs/analytic_3d_equilibrium.tex](../../refs/analytic_3d_equilibrium.tex))
     deforms an axisymmetric solution with $\mathbf B\cdot\nabla\mathbf B=-\nabla Q$, $Q$ quadratic. In both, the
     pressure slope is fixed by the ansatz, so neither gives the constant-pressure class directly.
   - López ([refs/vacuum_closed_line_field.tex](../../refs/vacuum_closed_line_field.tex)) gives a closed-form
     vacuum field in class $\mathcal K$.

## What is wanted, and what it teaches

**Wanted:** an example satisfying properties 1–5 in closed form, with `result.md` and a script that checks every
identity exactly. Failing that, a theorem or exact computation that rules out a named explicit class, with the
point where it fails.

**If it works.** We get the first explicit exact QS surface in a nonsymmetric equilibrium filled to the axis. It is
checkable line by line, unlike the fixed points of X141, X144 and X148, and it gives a benchmark. If it lies in
$\mathcal K$, all lines close and $\iota$ is constant. Then the example says nothing about shear (Question 2.c,
lane M289) or about nonconstant pressure. State what it does and does not cover.

**If it fails.** Say which explicit class is excluded and why. Example: finitely many line-time harmonics in
$\mathcal K$ allow no candidate curve without symmetry. Say what a closed form would then need, for example an
infinite line-time spectrum of $F$ (compare M183 B″). That is a structural statement, more than a record of one
failed family.

## Angle

Build the field and the QS curve together. Don't test a known family after the fact; item 2 says why that fails.
The class most likely to work is constant pressure with all lines closed ($\mathcal K$). There Proposition A frees
the filling and turns QS into explicit conditions on one curve of line space. With a finite-harmonic line-time
chart, those conditions become finitely many equations on $C$:
- for (R), the nonzero $\tau$-harmonics of $F$ vanish on $C$;
- for (T), $F$ is a travelling profile on $C$.

The seed types of X141 (R, vacuum, $\iota=0$) and X144 (T, force-free, $(1,2m)$) show where solutions exist.
The vacuum transverse case is open even for smooth fields, so prefer (R), or force-free (T). This is a starting
point. If you see a better route, take it and say why in `NOTES.md`.

## Setup

Fable 5.2 xhigh, in the repository (main checkout). Cores 0–1, at most 3 GB locally (`SW_MEM_GB=3 swarm/sw run
M295 ...`). The cluster is available under [rules/CLUSTER.md](../../rules/CLUSTER.md). Four hours from launch; the
orchestrator adds the start time.

Neighbouring lanes running now:
- M289: shear on a single QS torus;
- M281: QS shells without symmetry;
- M290: sums of QS fields. Sums of linear Beltrami fields with different screw symmetries fail weak QS on open
  sets, but a single torus is not excluded. Read `swarm/M290/NOTES.md` before using superposition.

Leave shear and shells to those lanes.

## Reading

- [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md) Question 2;
- [M183 result.md](../M183/result.md) §§1–2;
- `swarm/sw facts show caa0259d`;
- [X144 transverse.md](../X144/transverse.md) §§1, 5 and [spin-checks.md](../X144/spin-checks.md);
- [rounds/R25/qs_torus_shape/answer.md](../../rounds/R25/qs_torus_shape/answer.md), the axis lemma and §1;
- the Issan appendix named in item 5.

If you work in vacuum, also read [X145 vacuum.md](../X145/vacuum.md), to avoid the excluded harmonic-morphism
cases.

## Addendum 10:45 (the user)

The user raised two points. Does the repository already exclude finite-harmonic constructions? And smooth,
non-analytic closed-form fields now count. Both change the angle.

### 1. What finite-harmonic exclusions exist

"Finite" means different things in different facts. Each line below gives the finiteness hypothesis, the setting
and what is excluded. All are single-torus statements unless marked.

- **Position along the QS generator orbits.** Finite Cartesian Fourier degree $n$ of the embedding in generator
  time, with arbitrary dependence on magnetic time; transverse QS; one torus; no shear or pressure hypothesis.
  These results are stated in X170's analytic filling, and analyticity along $\mathbf B$ from one analytic orbit
  suffices (X170 C9).
  - Irrational transform: excluded ([dbb32847](../../knowledge/graph/dbb32847.md)).
  - Rational transform $p_0/q_0$ with $J=|Mp_0-Nq_0|>1$: the generator is a physical rotation, so the torus is a
    torus of revolution. Two exceptions remain: the top harmonic is static along $\mathbf B$, with $J\mid n$ and
    $n\ge\max(2J,J+3)$ ([d5878711](../../knowledge/graph/d5878711.md);
    [X170 rational.md](../X170/rational.md) Theorem 1).
  - $J=1$: the only extra possibility is (2) of rational.md, congruent strictly star-shaped planar lines,
    $X(t,u)=Z(u)+\mathrm{Rot}_a(ku)R_0r(t)$ with $Z'=v(u)\,\mathrm{Rot}_a(ku)R_0e_3$ and $v$ a nonconstant
    trigonometric polynomial of mean zero. The planar-line results of X169 restrict it further
    ([f8a0624e](../../knowledge/graph/f8a0624e.md), [9d82e1fc](../../knowledge/graph/9d82e1fc.md),
    [74af2f38](../../knowledge/graph/74af2f38.md), open).

  For this lane: X144's helicity $(1,2m)$ at $\iota=m$ has $J=m$. Take a transverse design in $\mathcal K$ whose
  chart is trigonometric jointly in $(\sigma,\tau)$, with $k$ affine in a uniform $\sigma$. Its generator orbits
  are trigonometric, so it is excluded outside these windows.
- **Along field lines, resonant.** Finite spectrum in constant-speed time forces circles and more, but only **with
  shear** ([a63fcd5b](../../knowledge/graph/a63fcd5b.md), X170 C6). On a torus of type (R), $|\mathbf B|$ is
  constant along each line, so line time is constant-speed time. Class $\mathcal K$ has zero shear. **Not
  covered.**
- **$|\mathbf B|^{2/k}$ a Laurent polynomial in joint Boozer angles** with a common finite support bound on a collar:
  resonant, with shear and nonconstant pressure
  ([63f3e5d1](../../knowledge/graph/63f3e5d1.md), [c8f8fa67](../../knowledge/graph/c8f8fa67.md),
  [97d4a312](../../knowledge/graph/97d4a312.md), [e7405adc](../../knowledge/graph/e7405adc.md); X170 A1–A9).
  Not covered: zero shear, or a single torus without a collar condition.
- **Finite double spectrum of the embedding** in uniform magnetic time or joint Boozer angles on a collar. This
  precludes shear and needs no QS ([71828523](../../knowledge/graph/71828523.md),
  [26c2e7eb](../../knowledge/graph/26c2e7eb.md), [2bc5eeb3](../../knowledge/graph/2bc5eeb3.md)). Zero shear is
  unaffected.
- **Finite azimuthal spectrum on a torus of revolution**
  ([0b4ac231](../../knowledge/graph/0b4ac231.md), X170 C7). Irrelevant here, because the torus must not be one.
- **Two tori.**
  - M183 B″: a nonsymmetric harmonic-morphism vacuum field has no two QS tori on which $|\mathbf B|^{-2}$ is a
    trigonometric polynomial of the symmetry angle.
  - M183 Theorem D: monomial rigidity at first order at the rapid-spin seed.
  - [2229f7c4](../../knowledge/graph/2229f7c4.md) (accepted part).

  None of these is a single-torus statement.
- **Field data with finitely many harmonics, or rational data, in vacuum.**
  - López and harmonic-morphism fields with rational data have no QS torus, for any filling
    ([c88d7cfc](../../knowledge/graph/c88d7cfc.md); the rational case of
    [fed719ab](../../knowledge/graph/fed719ab.md)).
  - No QS torus with $M=0$ (quasi-poloidal) exists in a filled vacuum when the potential is an azimuth plus
    finitely many corrections: elementary, separated or implicit terms, cylindrical Bessel terms, toroidal
    harmonics, or circular filaments ([35a48f9c](../../knowledge/graph/35a48f9c.md),
    [fefb7665](../../knowledge/graph/fefb7665.md), [14ac0715](../../knowledge/graph/14ac0715.md); X149).
  - A resonant vacuum torus with $G$ vanishing to normal order two forces $c\nabla\phi$
    ([a03ad950](../../knowledge/graph/a03ad950.md)). So a vacuum design of type (R) must have $G$ of exact normal
    order one.
- **Published explicit families** are not even weakly QS ([2e5d241d](../../knowledge/graph/2e5d241d.md)).

I found no finite-harmonic exclusion in X141, X144 or X148 themselves.

**What remains open for this lane.**
1. **Type (R) in $\mathcal K$ at zero shear and constant pressure**, with finitely many line-time harmonics. This
   is now the primary target. Prefer force-free ($\lambda\ne0$). In vacuum, avoid the harmonic-morphism
   rational class and respect a03ad950.
2. **The exceptional windows of the generator results:**
   - for $J>1$, a static $J$-divisible top harmonic of degree at least $\max(2J,J+3)$;
   - for $J=1$, form (2) of rational.md, which is itself an explicit torus shape and a natural closed-form
     transverse target.
3. **Transverse designs that are finite only in line time**, with non-trigonometric generator orbits, for
   example a transcendental $k$.

The brief's earlier "or force-free (T)" applies only in cases 2 and 3.

### 2. Smooth, non-analytic fields

**Scope.** Properties 1–5 stand, with "real analytic" in property 1 replaced by $C^\infty$, including the axis.
Keep the strong sense of property 3: no nonzero Euclidean Killing field commutes with $\mathbf B$ on any open set.
Report analytic and smooth results separately.

**Closed form for smooth fields.** The vocabulary of the brief, plus finitely many occurrences of the flat function
$E(x)=e^{-1/x}$ for $x>0$ and $E(x)=0$ for $x\le0$, and of expressions built from it by the allowed operations
(for example the step $E(x)/(E(x)+E(1-x))$). A piecewise definition is allowed only in this form, so that one
formula holds on $U$. Prove smoothness at the transition sets from these expressions, and prove every property
exactly on each region.

**Where smoothness can enter, and what it opens.**
- **Only through a profile.** Vacuum fields are harmonic, and Beltrami fields with constant $\lambda$ solve an
  elliptic system with analytic coefficients. Both are analytic. So a smooth non-analytic field needs a
  nonconstant current or pressure profile.
  - In $\mathcal K$, $\lambda$ is any smooth function on line space $D$, since $d\beta=\lambda\omega$. It need not
    be a function of $\psi$: this is a free function of two variables.
  - With $dp\ne0$, the profile $p(\psi)$ can be flat.
- **Flat switching of current.** Current can be supported only inside, or only outside, a band of line space, with
  infinite-order contact. Gluing two exact solutions needs them to agree to infinite order across the joining
  torus. That is X167's mechanism, and it needs an exact family with a free profile. Proposition A is ACCEPTED for
  smooth $\mathcal K$, so the candidate test still applies.
- **The analytic exclusions of section 1 weaken only near $S$.** X170 C6 and C9–C11 and X149 use analyticity of the
  filling, or along $\mathbf B$ on one orbit. If the flat pieces are active only away from $S$, the field is
  analytic near $S$ and those results still apply. Smoothness helps the single-torus problem only where
  non-analyticity reaches $S$.
- **X167's local-rotation trick fails property 3 in the strong sense.** That trick rotates on a subsolid and loses
  the rotation outward. Its QS tori are also tori of revolution. A variant would keep a rotation near $S$ and take
  $S$ to be a non-revolution union of closed lines. That is the "nonsymmetric choice of surfaces" that Question 2
  excludes, localized. It does not count here. If you find such a construction, write it down separately, so the
  user can decide.

**Next.** The flux label is already free in $\mathcal K$, so smoothness adds nothing there. The new freedom is a
flat $\lambda$ on $D$, or a flat $p$. Use it only if your analytic route reaches an obstruction that a free profile
would remove, and state which obstruction.
