# X172 · From leafwise angles to the angular action

**Draft for careful review.** Assignment C in
[the plan](../../rounds/R24/formalization/implementation.md#start-here).
English first at `73d1589`, then the three interfaces at `50dcb0d`,
`89d2581`, `95a760a`. The tested pressure tree is `b618dab`.
All three paper statements and their three witness statements have named
whole-proof `sorry` stubs in the matching files of
[QS/Proofs](../../lean-pressure/QS/Proofs/), as requested. No mathematical
proof is claimed here. All requested objects could be stated.

## Statements, choices and quantifiers

The [companion register, 01–03](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core)
selects parts of the cited graph entries. I used the
[public contract](../../rounds/R24/formalization/README.md#contract-for-english-and-lean)
and the conventions retained in the [X171 review](../X171/REVIEW.md).

### 01 · [QS.JointBoozerAtlas](../../lean-pressure/QS/Statements/JointBoozerAtlas.lean) · [English](../../lean-pressure/statements/JointBoozerAtlas.md)

Sources [5a3f3149](../../knowledge/graph/5a3f3149.md),
[X162/geometry §1](../X162/geometry.md#1-the-regular-interval),
[X145/surface §1](../X145/surface.md#1-the-angular-condition-implies-a-rank-condition),
[Q5 §1](../../rounds/R22/strategy/REVIEW.md#1-angular-equations-normalization-and-existing-criteria).
See [RegularBand.lean](../../lean-pressure/QS/Defs/RegularBand.lean).

* **Scope.** The band consists of the open-domain equilibrium and the frozen
  regular-label predicate. Its image is the given nonempty open interval.
  The additional chart hypothesis supplies the tori. This retains full compact
  connected levels and a submersion without a core, preferred marking, enclosure
  hypothesis or boundary. Restriction to an open subinterval keeps those full
  levels. In particular the regular argument applies on a shell.
* **Scope.** I separated existence and changes of joint charts from the extra
  premise of an angular strength on every leaf. X162 derives the coordinate
  facts before using the nonconstant waveform. The assignment starts with
  joint leaf charts, so the first part assumes these charts, without assuming
  radial regularity. Recovering charts from a closed coframe alone is outside 01.
* **Scope.** A chart has both constant rows, including
  $c(w)=\nabla s\cdot(B\times w)/|\nabla s|^2$. Retaining only straight lines
  and the covariant row would allow a nonlinear relabeling on rational leaves.
  The same chart must carry the primitive phase. Both the marking and the
  waveform may initially depend arbitrarily on the leaf, as allowed in
  [X162 review, link 1](../X162/REVIEW.md#verdicts) and
  [X165/fields §1](../X165/fields.md#1-a-literal-low-regularity-formulation).
* The local family is jointly smooth in the label and both lifted variables,
  on an interval about each given label. Each slice has exactly the stated
  period lattice, range and immersion. A change is $Y(u)=X(Lu+d)$, with
  $L$ integral of determinant a unit in $\mathbb Z$. Both signs are possible.
  For smooth families one $L$ works on the whole common interval. Translations
  have smooth local lifts. This leaves the origin free. In a fixed marking the
  induced map on cycles is the identity, so $L=1$.
* The phase conclusion quantifies over **every** smooth family on **every**
  nonempty open subinterval. One primitive pair works on that interval.
  Each leaf can have its own waveform and every other primitive pair there
  in that family differs at most by simultaneous sign. This expresses local
  constancy in a transported basis, extended by connectedness. Coprimality
  excludes $(0,0)$, making the real linear phase onto. A nonconstant waveform
  therefore gives actual variation, even if its least period is smaller.

### 02 · [QS.RegularAngularAction](../../lean-pressure/QS/Statements/RegularAngularAction.lean) · [English](../../lean-pressure/statements/RegularAngularAction.md)

Sources [5a3f3149](../../knowledge/graph/5a3f3149.md),
[X162/geometry §1](../X162/geometry.md#1-the-regular-interval) and
[S6 lines 47–83](../../rounds/R22/strategy/strategy.tex#L47).
See [AngularAction.lean](../../lean-pressure/QS/Defs/AngularAction.lean).

* **Scope.** S6 initially fixes a helicity and asks for globally nonconstant
  pressure. I used separate helicities as in link 1 above and the pressure
  scope of [X164/audit](../X164/audit.md) and [its review](../X164/REVIEW.md#verdicts)
  throughout 01–03. Pressure is smooth and constant on each level. Repeated
  values, shoulders and global constancy all qualify. No assumption restricts
  $J\cdot B$, the magnetic return, shear or phase speed.
* One existential choice of $\Phi,K,\Psi,A,a$ serves the entire interval.
  `IsFreeCircleAction` specifies all real times, smooth joint dependence,
  exact domain images, group law, initial value, velocity, nonvanishing
  generator and point stabilizers precisely $2\pi\mathbb Z$. Every primitive
  representation gives the lifted translation and its tangent in direction
  $\epsilon(N,M)$. The sign precedes all angles and times, and one sign works
  on an entire smooth family with a fixed pair. A universal sign in arbitrary
  input charts would even fail for a pair and its negative. Reversing time
  gives $-K,-A,-a,C-\Psi$ for every real $C$.
* The map pushes $B$ forward by its **spatial** derivative. Oriented volume
  preservation means determinant one. The infinitesimal equations include
  $[K,B]=DB\,K-DK\,B=0$ and zero divergence. The scalar `angularPairing` is
  spatial. $A,a$ are smooth label profiles. The spatial primitive has
  $\nabla\Psi=B\times K=a(s)\nabla s$, which implies $c(K)=a(s)$, with
  the sign of the frozen second row. The radial antiderivative $\psi$ with
  $\psi'=a$ is existential. Only the **pair** $(A,a)$ must stay nonzero.

### 03 · [QS.AngularDefect](../../lean-pressure/QS/Statements/AngularDefect.lean) · [English](../../lean-pressure/statements/AngularDefect.md)

Sources [5a3f3149](../../knowledge/graph/5a3f3149.md),
[a2d18233](../../knowledge/graph/a2d18233.md),
[X162/geometry §§1–2](../X162/geometry.md#1-the-regular-interval),
[X165/fields §§1,6](../X165/fields.md) and [X164/audit §§1–2](../X164/audit.md).
See [ActionAverage.lean](../../lean-pressure/QS/Defs/ActionAverage.lean).

* **Scope.** Two universal assertions use given action data. The regular one
  needs just the angular band and the conditions returned by 02. The second
  uses the filling and an already extended free action and primitive. It
  imposes the regular profile and orbit conditions only on the complement
  of the axis. The same total functions denote the extension and its
  restriction. A separate construction can use functions agreeing on that
  open complement, where their derivatives also agree. No extension of the
  label, any profile or a chosen chart is required. The spatial identities
  hold on all of $U$, and $h,r_h$ vanish on the axis as in X162 §2.
* **Meaning.** The covector mean tests every constant spatial vector $w$ at
  every base point against $B(\Phi_v x)\cdot D\Phi_v(x)w$. Omitting the
  differential changes the answer. For example at $(1,0,0)$ in the resonant
  filling, with $w=e_y$, the pullback integrand is 1 and the untransformed
  dot product is $\cos v$. Smoothness for fixed $w$ gives smooth coefficients
  in the Cartesian basis. The Lie derivative tests
  $DB(x)K(x)\cdot w+B(x)\cdot DK(x)w$. The identities include transverse slots.
* The sign is $h=\bar\lambda-\lambda$ for $\lambda=J\cdot B/F$.
  The weighted **negative** integral specifies $r_h$ even on an open set
  where the form equation alone would leave it undetermined. See
  [X162 review, correction to S6 line 945](../X162/REVIEW.md#errors-and-overstatements).
  Its $K$ derivative is $-h$. Both scalars have zero mean and are transported
  by $B$. The smooth transported coefficient in $ds$ is $h_s=a(s)h$.
  Neither coefficient is presumed to be a current profile.
* At zero speed, the conclusion gives **spatial** $dA=dp=0$ and $h=0$ on
  each such leaf. In the source the averaged equation at two strengths forces
  both label derivatives to vanish since $A\ne0$. Divergence of the current
  then gives $B\lambda=0$, and $K$ is parallel to $B$. At nonzero speed the
  local primitive is regular and the source obtains $Bh=0$ from
  $J=-p_\Psi K-(A_\Psi+h)B$ by divergence. The formal identities cover both
  regimes without dividing by speed. Relative flatness, secant profiles and
  the azimuthal theorem for open zero-speed intervals are separate results.

## Application audit

[AngularInterfaces.lean](../../lean-pressure/QS/Tests/AngularInterfaces.lean)
contains elementary checks with the paper propositions as arguments.
It imports no proof modules.

1. **41 to 01 and 02.** For the actual hypothesis `IsAngularFilling`,
   $V=U\setminus\Gamma$ is open by the label field. Restrict the equilibrium
   by inclusion and use the label unchanged. The field `angular` gives
   `HasAngularLeaves` directly. Project its first conjunct on each level for
   `HasJointCharts`. The test applies 01 to these data and uses its local
   families and common pair in exactly the orientation condition of 02.
   The existence proof of 02 will still need to glue the local signs on $I$.
   The predicate and the statement do not assume an atlas or global sign.
2. **02 to 03 and 05.** Apply 03's first part to the very action returned
   by 02. Its primitive and both profiles work even with zero speeds. The
   response to 05's choice of opposite orientation is supplied by 02's
   reversal clause. Given a full extension of that choice, both parts of
   03 apply to the same functions. Proving extension belongs to 05.
3. **33.** For $A\ne0$ use $h_s$ with the regular label. The strain test
   rewrites $DB\,K=DK\,B$ in the Lie derivative and checks both signs against
   $(\mathcal L_K g)(B,w)$. Subtracting a Euclidean rotation leaves the
   strain unchanged. The test also extracts transport at zero speed. There
   $K=A B/F$, and on an open zero-speed interval $A$ is constant by 03.
   The common $B/F$ period $2\pi|A|$ and force-free equation then feed 32.
   On nonzero-speed leaves the constant direction of $B/F$ in the joint
   chart is transverse to the $K$ circles. Whole circles, the required
   nonzero tangential differential of $F$ somewhere and the patch argument
   use freeness, variation and commutation as in
   [X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid)
   and [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122).
4. **34.** At $A=0$ the test extracts $a\ne0$ and the profile primitive with
   that derivative. Thus $d\Psi\ne0$ there. Inverting $\psi$ locally gives
   $A$ and $p$ as smooth functions of $\Psi$. A smooth pressure profile in
   $s$ follows by a local section of the submersion and pressure equality
   on the full level. These are proof steps, without extra input to 41.
   Use the $-h\,d\Psi$ version of the strain and $Bh=0$ for
   [X155/continuation](../X155/continuation.md#statement-and-strategy).
   No order of vanishing or isolation condition on $A$ enters.
5. **35.** The interval is connected. Tests restrict the band and the
   **same** oriented action to $V\cap s^{-1}(D)$ for any nonempty open
   subinterval $D$. The full leaves agree there and 03 can be applied
   again. Known-side agreement with a specified rotation, or flat agreement
   at a join, comes from the continuation setup. Neither follows from 02
   alone. Smoothness gives flat agreement at an interior endpoint of a
   shell of equality, as in [X155 review §6](../X155/REVIEW.md#6-the-interval-and-the-axis).
   No hypotheses on an axis are needed in these three applications.

Companions 33–35 are planned interfaces. Their analytic conclusions and
the supporting flow, smooth section and inverse function arguments are
outside these definition checks. I found no missing input in the planned chain.

## Witnesses and guards

All three witnesses are **stated and unproved**. The following are internal
hand checks of the choices. They use [the examples of 41](../../lean-pressure/statements/AngularRigidity.md#witnesses)
and the [X171 witness review](../X171/REVIEW.md#witnesses).

* [QS.JointBoozerAtlas_witness](../../lean-pressure/QS/Statements/JointBoozerAtlas_witness.lean).
  In the resonant example the meridian can be reparametrized by integrating
  its nowhere-zero $c$ coefficient and normalizing the period. The nonzero
  determinant and the absence of a meridional field component give constant
  rows. The construction varies smoothly for $0<t<1/4$. The integral shear
  $(\theta,\phi)\mapsto(\theta-m\phi,\phi)$ takes the pair $(1,0)$ to
  $(1,m)$ with exactly the same waveform for all integer $m$.
* [QS.RegularAngularAction_witness](../../lean-pressure/QS/Statements/RegularAngularAction_witness.lean).
  I chose the difference $B$ of the varying and resonant fields to test
  zero pairing on a full band. With $K=e_z\times x$, its divergence is zero,
  $\operatorname{curl}B=-10K$, $B\times K=-\nabla s$, $B\cdot K=0$, and
  the force is $-10\nabla s$. The gradient is nonzero on $V$, so $B$ is
  nonzero there. On $S_t$ its squared strength at $z=0$ is $16t$, and at
  $R=1$ it is $4t+4t^2$, distinct throughout $I$. On a meridian the $b$
  coefficient is nowhere zero and $c$ vanishes. Normalize the meridian
  by the integral of $b$. The azimuthal coefficients are $(0,-1)$.
  Rotation has $\Psi=-s$, $a=-1$. This example is confined to the band
  since the field vanishes on the omitted circle.
* [QS.AngularDefect_witness](../../lean-pressure/QS/Statements/AngularDefect_witness.lean).
  Use both original fillings with arbitrary additive pressure constant
  and vertical rotation. Each has $A=1$. The resonant field has $a=0$
  and constant primitive. The varying-pressure field has $a=-1$,
  $\Psi=-s$, $J=-10K$ and $\lambda=-10/F$, which varies on every leaf.
  The two squared strengths at $z=0$ are $16t+1/(1\pm\sqrt t)$.
  In every example the displayed rotation has primitive period and
  preserves both rows, so it is a translation in joint angles. Variation
  and primitivity select its direction up to sign. These tests allow
  $h=0$ and do not require a nonsymmetric filling.

All spatial norms are Euclidean. On the open spatial domains the label
gradient in the chart denominator is nonzero wherever a chart is used,
and $F>0$ by nonvanishing of $B$. Smoothness on these domains, the open
intervals, and the full lifted angle planes for the $C^1$ charts guards
all derivatives. Time derivatives and the one-dimensional antiderivative
use `HasDerivAt`. Action images stay in the same open set, so no arbitrary
off-domain values enter the means. Smoothness gives continuous integrands
on the compact period interval, including the spatial differential in
the covector integrand. The normalization $2\pi$ is positive. In the
examples $s<1/4$ forces $1/2<R^2<3/2$. No roots, logarithms or natural
subtractions are used in the new definitions. Neither $A$ nor $a$ is a
denominator.

## Mechanical checks and delivery

At the clean pressure commit `b618dab` on the assigned worktree branch
`X172`, both required commands passed.

~~~sh
python3 lean-pressure/interfaces.py --files
SW_MEM_GB=4 swarm/sw lean-pressure X172 check.sh
~~~

[Import audit](interfaces.txt) found zero problems in seven paper statements.
The [package check](check.txt) covered 47 project files, 24 rows, all 15
frozen hashes, zero forbidden hits and 317 audited declarations. The 13
expected proof stubs comprise seven inherited and six new ones. I also
reread the comment-free 16-file closure of the six new statements from
`check.sh blind`. The independent review, freeze, proofs and comparator
replay are separate tasks. No files in `lean/` were edited.

The direct sync helper could not lock the sandbox's read-only worktree
index. Its elevation request failed. Named commits used the approved Git
commands on the actual index. I ran `swarm/sw sync X172` with a scratch
copy of the clean index and checked the real worktree separately.
