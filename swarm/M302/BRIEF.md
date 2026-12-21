# M302 · A closed-form smooth field that is quasisymmetric on a shell, without symmetry on the shell

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside round R25's aim. The user asked for it on 20 Dec:
"a closed form example (smooth, necessarily non-analytic) that is QS on a shell of positive thickness". It is the
shell analogue of M295.

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation). Construct, **in closed form**, a pair
$(\mathbf B,p)$ with:

1. **Equilibrium.** $\mathbf B$ is $C^\infty$ and nowhere zero, with $\nabla\cdot\mathbf B=0$ and
   $(\nabla\times\mathbf B)\times\mathbf B=\nabla p$. Force-free fields are allowed. Say which class you are in.
2. **Shell.** There is an open interval $s_1<s<s_2$ of regular tori $S_s$ of a smooth first integral $\psi$, with
   $p=P(\psi)$. Every $S_s$ is angular QS, $|\mathbf B|=b_s(M\vartheta_B-N\varphi_B)$ in joint Boozer angles, with one
   primitive $(M,N)$ for the whole interval and every $b_s$ nonconstant.
3. **No symmetry on the shell (strong sense).** No nonzero Euclidean Killing field $R$ has $[R,\mathbf B]=0$ on any
   open subset of the shell. If $\mathbf B$ is real analytic on the shell, it suffices to exclude this on the whole
   shell, because $[R,\mathbf B]$ is then analytic there.
4. **Filling, as a second stage.** The field extends to a solid torus $U$ with a closed magnetic axis $\Gamma$, and
   the regular levels of $\psi$ are nested tori filling $U\setminus\Gamma$. Nothing is asked of the tori outside the
   shell.

**Closed form** is as defined in [M295's brief](../M295/BRIEF.md#the-problem), with the smooth extension of its
"Addendum 10:45", part 2. That extension allows finitely many uses of the flat function $E(x)=e^{-1/x}$ ($x>0$),
$E=0$ ($x\le0$), and one formula must hold on $U$. Every property needs a written proof or an exact check: symbolic
identities, plus interval arithmetic for inequalities on explicit compact sets.

**Deliverables, in order of value.**
- **(A0)** A closed-form standalone collar: properties 1–3 on a neighbourhood of a compact shell, with no axis.
  No such object is known in any regularity (item 5 below), so (A0) is already the main result.
- **(A1)** The same with property 4.
- **(N)** Failing both: an exact exclusion of the explicit class you tried, naming the condition that fails.

**Does not count:** a field that is rotational on the shell and loses the rotation elsewhere. That is X167's example
(item 1). It is not in closed form, but a closed-form version would still be a tokamak shell. If one falls out on the
way, write it down separately, so the user can decide.

**Shape of the tori.** Property 3 does not by itself require the shell tori to be surfaces of revolution or not.
A torus of revolution with rotational strength forces a rotation ([adc439ff](../../knowledge/graph/adc439ff.md)).
State, for the example, whether any shell torus is a surface of revolution.

## What is known that the problem needs

1. **The only smooth QS shell is rotational on the shell.**
   [5a842a33](../../knowledge/graph/5a842a33.md) (X167, ACCEPTED) is a field with no global symmetry, exactly QA on
   a sheared pressure interval. It is rotational from the core through that interval and departs flatly farther out,
   in a band of constant rational transform. It is not closed form. Existence comes from an implicit function theorem
   with analytic strip estimates, and the filling tunes a shape parameter and three pressure jets to a simple zero.
   Its scripts check only algebra and test data ([result.md](../X167/result.md), last paragraph of "Other results").
   A rotation on an open subshell fills the connected shell ([22ddbfcd](../../knowledge/graph/22ddbfcd.md)) and
   crosses most joins ([ff24018c](../../knowledge/graph/ff24018c.md), [f78b2eda](../../knowledge/graph/f78b2eda.md)).
   So X167's mechanism cannot give property 3.
2. **Where a shell cannot be.** These are facts, with the class each covers:
   - a real-analytic filling, or a smooth filling analytic from the core into the shell
     ([da88e81d](../../knowledge/graph/da88e81d.md); [M180 REVIEW, 2c](../M180/REVIEW.md#L24));
   - QS on every torus from the axis out ([9bf982ee](../../knowledge/graph/9bf982ee.md), X186). So in (A1) the
     region between the axis and the shell must fail QS somewhere;
   - an open resonant band, $M\iota=N$, even with variable force-free current
     ([b018fce0](../../knowledge/graph/b018fce0.md)). So the shell tori are transverse;
   - a vacuum enclosed solid, or vacuum QS accumulating at a torus ([ff4c5d30](../../knowledge/graph/ff4c5d30.md)).
     Constant $\lambda$ makes the field analytic, and an isometry of the trace on one torus is then a symmetry of the
     field near it (M289, `flat.md`, Theorem V, CLAIM). So the current $\lambda=\mathbf J\cdot\mathbf B/B^2$ must vary;
   - a full-profile shell with $K(|K|^2)=0$ for the QS generator $K$
     ([6628b8e7](../../knowledge/graph/6628b8e7.md)). So $|K|$ must vary along $K$.
3. **Small amplitude with shear is rigid.** M281 is running; see its `NOTES.md` and `linear.md`. First variations
   about axisymmetric pressure shells that keep QA on an open subshell solve a linear system. In the slab, shear makes
   every mode rigid (proved). On Solov'ev tori the 2-jet kernel is trivial (numerical). Rigidity fails only where
   $k_\parallel=0$ on every torus of the band, that is at zero shear with constant rational transform.
4. **The one open site: a smooth force-free band of closed lines**
   ([M180 smooth.md §3, "Transverse rational bands"](../M180/smooth.md#transverse-rational-bands), CLAIM). Take
   constant pressure and constant rational transform with $M\iota\ne N$. Then the band is a principal circle bundle
   over an annulus with area form $\bar\omega$, and $\alpha=\mathbf B^\flat$ is a connection with curvature
   $\lambda\bar\omega$. The QS generator is $K=\mathrm{hor}_\alpha(X_\Psi)+A(\Psi)\tilde{\mathbf B}$. Its defect from a
   rotation is $h=\langle\lambda\rangle_\Psi-\lambda$, and nothing in the bundle structure forces $h=0$. The remaining
   conditions are $K(|\mathbf B|^2)=0$ and flatness of the metric. A rotation needs $h=0$, so **$\lambda$ must vary
   along the shell tori.** Analyticity on the solid enclosed by the band forces a rotation, through an elliptic
   closed line $\Gamma'$ of that solid. So **the non-analyticity must separate the band from every elliptic closed
   line** inside it. The band itself may be analytic. "Necessarily non-analytic" holds for the filled field (A1),
   and is open for the standalone collar (A0): see [5c4e1065](../../knowledge/graph/5c4e1065.md) and
   [2f603818](../../knowledge/graph/2f603818.md), both partial.
5. **No example in any regularity.** The literature has no exact nonsymmetric QS field on an open set
   ([refs/Exact_QS_surface.tex](../../refs/Exact_QS_surface.tex), introduction). Heuristic count, from l. 480 of
   that file: near one torus the local equations leave one free function of two angles, and QS on each further torus
   asks for another.
6. **The class $\mathcal K$ in a line-time chart** ([M183 result.md §1](../M183/result.md), Proposition A,
   [93bf8dad](../../knowledge/graph/93bf8dad.md), ACCEPTED for smooth $\mathcal K$). A chart
   $X:D\times\mathbb R/T_0\to U$ with $X_\tau=\mathbf B/F$, $F=|\mathbf B|^2=|X_\tau|^{-2}$, gives a $\mathcal K$ field
   if and only if $F\det DX=\omega$ and $F\langle X_\tau,X_{\sigma^i}\rangle=\beta_i$ do not depend on $\tau$. Then
   $\lambda=d\beta/\omega$ is a function on $D$. A torus $S_C$ is of type (T) when
   $F|_{S_C}=\tilde b(\tau+k(\sigma))$ and the sign condition (1.1) holds. On a single torus the filling is free.
   **On a band it is not**, which is the brief writer's remark, to be checked. The band's curves fix the label up to
   $\psi(s)$, so they fix the spacing angle $\alpha'_s$ through $\omega$. Then (1.1) becomes a condition on the field,
   linking $k$, $\beta_\sigma$ and $\omega$ on every curve.
7. **Single-torus results on congruent lines.** In [X170 rational.md](../X170/rational.md), Theorem 2 has an
   exceptional form (2): a torus of congruent planar lines,
   $X(t,u)=Z(u)+\mathrm{Rot}_a(ku)R_0r(t)$, with $Z'=v(u)\,\mathrm{Rot}_a(ku)R_0e_3$. These are analytic,
   finite-degree statements on one torus. [caustic.md](../X170/caustic.md) excludes form (2) at nonzero shear for
   convex profiles. Zero shear is not covered. M295 (`NOTES.md`, hand CLAIM): in $\mathcal K$, lines that are single
   line-time harmonics (ellipses) force a symmetric field.

## What is wanted, and what it teaches

**Wanted:** (A0) or (A1), with `result.md` and a script that checks every identity exactly. Failing that, (N).

**If it works.** We get the first exact QS field on an open set without a symmetry there, in any regularity. That
answers Question 2.a in its strong form, and answers M180 Problem S negatively in the smooth class. Every rigidity
theorem for shells must then use analyticity, shear or pressure. If the example lies in $\mathcal K$, it has zero
shear, constant pressure and closed lines, so it says nothing about sheared or pressure shells (M281). State what it
does and does not cover. For (A0) alone, say exactly what blocks the filling.

**If it fails.** Name the class that is excluded and the condition that fails first. For example: congruent-line
bands in $\mathcal K$ force $h=0$, or force $K(|K|^2)=0$. Then say where a shell could still live, for example lines
that are not congruent on a torus. That is a structural statement about the only open site of item 4.

## Angle

Build the shell so that QS holds by construction, and do not test a family after the fact (item 5 says why that
fails). Work in $\mathcal K$, at constant pressure and zero shear, which is the site of item 4. In $\mathcal K$ the
field is a chart, so flatness of the metric is automatic.

The suggested ansatz is **congruent lines on each torus**: $X(s,\sigma,\tau)=Z(s,\sigma)+R(s,\sigma)Y(s,\tau)$ with
$R\in SO(3)$. Then $F=|Y_\tau|^{-2}$ depends on $(s,\tau)$ only, so every torus is a travelling profile with $k=0$.
The $\mathcal K$ conditions become identities in $\tau$, for each $(s,\sigma)$, on the body velocities
$w=R^TZ_{(\cdot)}$, $\Omega=(R^TR_{(\cdot)})^\vee$ and the curve family $Y$.

**First test, by hand: circles.** Take $Y=\rho(\cos\theta,\sin\theta,0)$ and normalize $\beta_\sigma=1$ by
reparametrizing $\sigma$. The $\beta_\sigma$ identity then holds if and only if two things are true. The speed is
$\theta_\tau=d_3-c_1\sin\theta+c_2\cos\theta$. And the body velocity along $\sigma$ has in-plane translation
$\rho(c_1,c_2)$ and spin $\Omega_3=d_3$, with constants $c_1,c_2,d_3$. The normal translation $w_3(\sigma)$ and the
tilt rates $\Omega_1(\sigma),\Omega_2(\sigma)$ stay free. So the tori may differ from tori of revolution, and $|K|$
may vary along $K$. Still to impose:
- the $\beta_s$ identity, which needs $\theta_s$ to be a degree-one trigonometric polynomial in $\theta$;
- the volume identity, a trigonometric identity of degree 2 in $\theta$;
- equal period $T_0=2\pi/\sqrt{d_3^2-c_1^2-c_2^2}$ on all tori;
- compatibility of $(w,\Omega)$ in $s$ and $\sigma$ (Maurer–Cartan), and closure in $\sigma$;
- embeddedness, (1.1) on the band (item 6), and $h\ne0$ (item 4).

These are finitely many algebraic and ODE conditions, decidable exactly. Then try planar star-shaped profiles, as in
form (2) of item 7, and nonplanar ones.

**Sanity check.** An analytic nonsymmetric band of this kind cannot extend analytically to an elliptic closed line
(item 4). If your solution seems to, look for the error.

For (A1), the core must fail QS (item 2) and be non-analytic between the band and the axis. Free functions of $s$
left by the ansatz may be switched with $E$. Gluing two $\mathcal K$ charts needs agreement to infinite order, so say
what you can and cannot do. This is a starting point. If you see a better route, take it and say why in `NOTES.md`.

## Setup

Opus 5.5, max effort, in the repository (main checkout). Cores 12–13, at most 3 GB locally
(`SW_MEM_GB=3 swarm/sw run M302 ...`). The cluster is available under [rules/CLUSTER.md](../../rules/CLUSTER.md).
Four hours from launch; the orchestrator adds the start time.

Neighbouring lanes running now:
- M295: closed form on a single torus, in $\mathcal K$ type (R) first;
- M281: QS shells with $dp\ne0$, small-amplitude rigidity;
- M289: shear at a single QS torus;
- M290: sums of QS fields; its (A2) classifies fields that share a QS generator.

Leave pressure shells to M281 and single tori to M295. Read their `NOTES.md` before you use their methods.

## Reading

- [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md), Questions 2.a–2.b;
- [M180 smooth.md](../M180/smooth.md) §§1–3, especially "Transverse rational bands";
- [M183 result.md](../M183/result.md) §1;
- `swarm/sw facts show` for 6628b8e7, b018fce0, 22ddbfcd and adc439ff;
- [X170 rational.md](../X170/rational.md), Theorem 2 and form (2);
- M295's brief, "Addendum 10:45", part 2, for closed form with flat functions.
