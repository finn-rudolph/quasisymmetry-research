# M183 result: two quasisymmetric tori in one field (Question 2.b)

**Outcome: (3) of the brief.** No construction of two angular-QS tori in a nonsymmetric field, and no general
rigidity theorem. What is here: one structural proposition that turns 2.b into a field-only question for closed-line
constant-pressure fields, rigidity theorems in two classes not covered by X142 (B, B′, B″, B‴ in the
harmonic-morphism vacuum class: **a nonsymmetric field of that class has no two QS tori whose $\lvert B\rvert^2$ is a
rational function of the symmetry angle**, e.g. $\lvert B\rvert$ with finitely many harmonics; what remains there
are pairs of non-resonant tori with $M_1M_2\ne0$ and transcendental profiles, in fields with non-rational data; D at first order at the rapid-spin
seed), and the exact points where each route stops. Theorem R (§3.3) removes the hypothesis on the profiles when
the field data are rational: **in the rational-data subclass of the harmonic-morphism class (instances of the
rational case of the open fact [fed719ab]), two nested QS tori of one filling force the azimuthal field.** For that subclass this is
outcome (2) of the brief, as a CLAIM written in the last hour; note that the X145 referee has proposed a stronger
single-torus statement for the same subclass (`swarm/X145/review/rational.md`, CLAIM, not accepted), which would
imply Theorem R; R is a separate proof by another route. For 2.b as a whole the outcome is (3). Nothing below is independently checked; "checked" means by this lane. By the evidence rules every statement
of mine is a **CLAIM** until a referee has read it, also where a complete proof is written out; the table says which
ones have a complete written proof. For a referee the items most worth reading are Theorems B′, B″ (§3.1),
B‴ (§3.2) and R (§3.3), all written after 16:00, B‴ and R after 16:35, and Theorem D (§5.1).

| # | Statement | Class | Versions | Scope | Evidence | Where |
|---|---|---|---|---|---|---|
| A | A torus is angular QS in *some* filling iff its base curve is a "candidate"; any finite nested set of candidates is realised by one filling | one-turn closed-line fields with constant pressure (force-free, vacuum) | (I) and (C) | exact, global, torus | CLAIM, complete proof §1; reproduces X144 §5 by hand | §1 |
| B | Two nested resonant QS tori force the azimuthal field | vacuum fields of the harmonic-morphism (Baird–Wood, C7) class | (I) and (C), resonant pairs only | exact, global, torus | CLAIM, complete proof §3; uses C7's strength formula (checked there to $10^{-40}$; its referee grade not looked up) and fact edee85c6 (ACCEPTED) | §3 |
| B′ | (a) No torus has $\lvert B\rvert$ a nonconstant function of the potential: no QS torus with $M=0$. (b) Two nested QS tori that are resonant or have $M\ne0$ have the same Fourier spectrum of $\lvert B\rvert^{-2}$ in the potential. (c) So no pair of one resonant and one non-resonant torus; in a nonsymmetric field a QS pair consists of two non-resonant tori with $M_1M_2\ne0$ and equal spectra | same class | (I) and (C); (a) is a single-torus statement | exact, global, torus | CLAIM, complete proof §3.1; algebra checked exactly (sympy); uses C7's formula and C7's closed-line statement | §3.1 |
| B″ | Two nested QS tori on which $\lvert B\rvert^{-2}$ is a trigonometric polynomial of the symmetry angle force the azimuthal field. So in a nonsymmetric field both profiles $b_s^{-2}$ have infinitely many harmonics | same class | (I) and (C) | exact, global, torus | CLAIM, complete proof §3.1; uses C7 §3 and fact c88d7cfc (ACCEPTED); top-coefficient identity checked exactly for degree $\le3$ | §3.1 |
| B‴ | Two nested non-resonant QS tori ($M_1M_2\ne0$) whose profiles $\lvert B\rvert^{-2}$ are meromorphic in the complex potential near the real axis, with at least one pole, do not exist. With B, B′, B″: **no two QS tori with $\lvert B\rvert^2$ rational in $e^{i\eta}$ in a nonsymmetric field of the class** | same class | (I) and (C) | exact, global, torus | CLAIM, complete proof §3.2 (nine steps; written last, most in need of a referee); algebra of five steps checked exactly (sympy) | §3.2 |
| R | Two nested QS tori of one filling force the azimuthal field, with **no hypothesis on the profiles** | harmonic-morphism fields with rational data: $\zeta$ and $g$ rational in $z=e^{2\pi F/T_0}$ (instances of the rational case of fed719ab) | (I) and (C) | exact, global, torus | CLAIM, complete proof §3.3 by reduction to B″ and B‴; by hand; written last. Would also follow from the X145 referee's unaccepted single-torus proposal | §3.3 |
| C | Winding of the time-harmonics of $\lvert B\rvert^2$ on line space; reflection-closed fields have no transverse candidates with $M\ne0$; `first_test.md` §4 holds with one added hypothesis | as in A | — | exact | CLAIM, short complete proofs | §2 |
| D | First-order two-torus problem at the rapid-spin seed = constant modulus of a harmonic function on two circles. For rational data: the order $d$ of the boundary function at the origin is nonzero, the winding $w$ has the sign of $d$, both circles carry the same $w$, $k=r^{\lvert w\rvert}$; the X144 waveform has no second circle; monomials are locally rigid; a moment identity forces modes of $N$ above $w$ | X144 chart, first order in $\nu$, force-free closed-line | first order only; (C) forced for rational data | first order, local in the family, torus | reduction: CLAIM, formal first order, from X144 (9)–(10); Theorem D, Lemmas E, F: CLAIM, complete proofs §5; algebra internally checked at 40 digits | §4–5 |
| — | Whether a non-monomial two-circle solution exists (rational $d=\pm1$, or non-rational) | — | — | — | **open**; float64 searches in the real rational class found none (exploration, proves nothing) | §5.5 |
| — | Harmonic-morphism fields with non-rational data: two non-resonant tori with $M_1M_2\ne0$ whose profiles are transcendental (entire but not trigonometric polynomials, or with non-polar singularities) | — | — | — | **open** | §3.3 |

Conventions: fact [5a3f3149] / X145 [caa0259d]. On a flux torus, $B^\flat\rvert_S=G\,d\varphi_B+I\,d\vartheta_B$ and
$B=\nabla\psi\times\nabla(\vartheta_B-\iota\varphi_B)$. Angular QS with helicity $(M,N)$, coprime:
$\lvert B\rvert=b_s(M\vartheta_B-N\varphi_B)$ with $b_s$ nonconstant; $M\iota=N$ is the resonant case.

---

## 1. Closed-line constant-pressure fields: 2.b is a question about the field alone

**Class $\mathcal K$.** $B$ smooth and nonvanishing on a solid torus, $\operatorname{div}B=0$,
$\operatorname{curl}B=\lambda B$ (so $p$ is constant; $\lambda\equiv0$ is vacuum), with a *line-time chart*
$X:D\times\mathbb R/T_0\mathbb Z\to$ solid torus, $D$ a disk, $X_\tau=B/\lvert B\rvert^2$. So all lines are
closed and homotopic to the core. This is the chart of X144 and of X140's closed-line vacuum fields. In it
$$B=F\,\partial_\tau,\quad F=\lvert B\rvert^2,\qquad B^\flat=d\tau+\beta,\qquad \iota_B d\mathrm{Vol}=\omega,
\qquad d\beta=\lambda\,\omega ,$$
with $\beta$ a 1-form and $\omega$ an area form on $D$, both independent of $\tau$, and $\lambda=\lambda(y)$.
(Proof: $\iota_Bd\mathrm{Vol}$ is closed and annihilated by $\partial_\tau$, hence basic.
$d B^\flat=\lambda\,\iota_Bd\mathrm{Vol}$ has no $d\tau$ component, so $\partial_\tau\beta=0$. The period
$T_0=\oint B\cdot dl$ is common to all lines because the flux of $\lambda B$ through a ribbon of lines vanishes.)
Let $\iota\in\mathbb Z$ be the linking number of two distinct lines. Any function $\psi$ on $D$ with one nondegenerate
minimum $y_0$ and closed regular level curves is a flux label, with axis $X(y_0,\cdot)$ and transform $\iota$ in the
zero-linking marking. **The filling is not determined by the field.** So in $\mathcal K$ the question 2.b reads: is
there one filling with two QS levels.

For a closed curve $C\subset D$ around $y_0$, positively parametrised by $\sigma\in\mathbb R/2\pi\mathbb Z$, put
$S_C=X(C\times S^1)$, $I_C=\frac1{2\pi}\oint_C\beta$, $G_C=\frac{T_0}{2\pi}-\iota I_C$, $\beta_\sigma=\beta(\partial_\sigma)$.
For a filling $\psi$ with level $C$ let $\alpha:C\to\mathbb R/2\pi\mathbb Z$ be its normalised spacing angle,
$$\alpha'(\sigma)=\frac{w(\sigma)}{\frac1{2\pi}\oint w},\qquad w=\frac{\omega(n,\partial_\sigma)}{d\psi(n)}\quad(n\text{ any vector transverse to }C).$$

**Proposition A.**
1. (Boozer angles.) $\varphi_B=\frac{2\pi}{T_0}\bigl(\tau+f(\sigma)\bigr)$ with $f'=\beta_\sigma-I_C\alpha'$, and
   $\vartheta_B=\iota\varphi_B+\alpha(\sigma)$, are the Boozer angles of the filling on $S_C$, with constants $(G_C,I_C)$.
2. (Criterion in a given filling.) $S_C$ is angular QS with helicity $(M,N)$ iff one of
   - **R-type** ($M\iota=N$): $F\rvert_{S_C}$ does not depend on $\tau$ and is not constant;
   - **T-type** ($\nu:=M\iota-N\neq0$): $F\rvert_{S_C}(\sigma,\tau)=\tilde b(\tau+k(\sigma))$, $\tilde b$ nonconstant of
     period $T_0/\lvert\nu\rvert$, and
     $$k'=\beta_\sigma+\frac{MG_C+NI_C}{M\iota-N}\,\alpha' .\tag{1.1}$$
3. (Selection.) Every smooth $\alpha$ with $\alpha'>0$ is the spacing angle of some filling. Given finitely many
   disjoint nested curves $C_1,\dots,C_n$ around $y_0$ and such $\alpha_i$, one smooth filling has all $C_i$ as levels
   with spacing angles $\alpha_i$.
4. (Field-only form.) Call $C$ a **candidate** if either (R) $F\rvert_{S_C}$ is $\tau$-independent and nonconstant,
   or (T) $F\rvert_{S_C}=\tilde b(\tau+k(\sigma))$ with $\tilde b$ nonconstant of minimal period $T_0/n$, and, with
   $j:=\frac n{T_0}\oint_Cdk\in\mathbb Z$, $g=\gcd(j,n)$,
   $$(M,N)=\Bigl(\frac jg,\frac{j\iota-n}g\Bigr),\qquad \nu=\frac ng ,$$
   the function $\nu(k'-\beta_\sigma)/(MG_C+NI_C)$ is positive on $C$ if $MG_C+NI_C\ne0$, and $k'=\beta_\sigma$ if
   $MG_C+NI_C=0$. Then: *$S_C$ is angular QS in some filling iff $C$ is a candidate; the helicity is $(1,\iota)$ for
   (R) and the pair above for (T). Two tori $S_{C_1},S_{C_2}$ are angular QS in one common filling iff $C_1,C_2$ are
   disjoint nested candidates.*

In vacuum take $\tau=\Phi$ (the potential), so $\beta=0$, $I=0$, $G=T_0/2\pi$: T-type with $M\ne0$ needs $k$ strictly
monotone on $C$ with the sign of $M/\nu$; T-type with $M=0$ needs $k'=0$, i.e. $\lvert B\rvert$ a function of the
potential on the torus.

**Proof.** 1. On $S_C$ the tangential covector is $d\tau+\beta_\sigma d\sigma$ and
$\iota_Bd\mathrm{Vol}/d\psi=w\,d\sigma=\psi'\,d\alpha$. Boozer angles are characterised by
$B^\flat\rvert_S=G\,d\varphi+I\,d\vartheta$ and $\iota_Bd\mathrm{Vol}/d\psi=\psi'\,d(\vartheta-\iota\varphi)$, so
$\vartheta=\iota\varphi+\alpha$ and $(G+\iota I)\,d\varphi=d\tau+(\beta_\sigma-I\alpha')\,d\sigma$. Periodicity of $f$
gives $I=I_C$; $\varphi$ gaining $2\pi$ along a line gives $G+\iota I=T_0/2\pi$. The meridian $C\times\{\tau\}$ bounds a
disk and carries $\Delta\vartheta=2\pi$, $\Delta\varphi=0$; a line carries $\Delta\varphi=2\pi$,
$\Delta\vartheta=2\pi\iota$, so this is the zero-linking marking. $(\sigma,\tau)\mapsto(\vartheta,\varphi)$ is a
diffeomorphism because $\alpha'>0$.

2. $M\vartheta-N\varphi=\nu\frac{2\pi}{T_0}(\tau+f)+M\alpha$. If $\nu=0$ then $M=\pm1$ and the phase is $\pm\alpha$,
a coordinate on $C$. If $\nu\ne0$ the phase is $\frac{2\pi\nu}{T_0}\bigl(\tau+f+\frac{MT_0}{2\pi\nu}\alpha\bigr)$ and
$f'+\frac{M(G+\iota I)}{\nu}\alpha'=\beta_\sigma+\frac{MG+NI}{\nu}\alpha'$.

3. By the smooth Schoenflies theorem there is a diffeomorphism $\Psi$ of $D$ onto a round disk taking $y_0$ to $0$
and the $C_i$ to circles; $\psi_0=\lvert\Psi\rvert^2$ is a filling with levels $C_i$. Near $C_i$ use coordinates
$(t,\sigma)$, $t=\psi_0-\psi_0(C_i)$, and replace $t$ by $h_i(t,\sigma)=t\,[1+(a_i(\sigma)-1)\eta(t)]$, where $\eta$ is
a cutoff equal to 1 near 0, supported in $\lvert t\rvert<\delta$, with $\sup\lvert t\eta'\rvert$ so small that
$\partial_th_i>0$. The new function has no new critical points, closed levels, the level $C_i$, and normal
derivative multiplied by $a_i(\sigma)>0$ on $C_i$. Choose $a_i=w_{0,i}/(c_i\alpha_i')$.

4. If $S_C$ is QS in a filling, 2 gives (R) or (T) with $\alpha'>0$ determined by (1.1) when $MG+NI\ne0$; and
$\tilde b(\tau+k)$ determines $k$ modulo the minimal period, hence $j$; the period condition and
$\oint dk=MT_0/\nu$ (integrate (1.1), using $\oint\beta=2\pi I$) give $M/\nu=j/n$. Conversely for a candidate define
$\alpha'$ by (1.1) (any positive density if $MG+NI=0$ or in case (R)); its integral is $2\pi$ by the same
computation; apply 3 to both curves at once. $\square$

**Check against an independent file.** X144 §5: $T_0=2\pi$, $\iota=m$, $\beta=m\epsilon^2b$, $(M,N)=(1,2m)$,
$k=-\chi/m$. Then $G=1-mI$, $MG+NI=1+mI$, $\nu=-m$, and (1.1) gives $\alpha'=(\chi'+\kappa b_s)/(1+mI)$,
$f'=m\epsilon^2b_s-I\alpha'$: X144's formulas exactly (hand check).

**What is new.** X140 has the selection statement for vacuum closed-line fields and X144 uses it once on one torus.
Here it is stated for force-free fields, for several tori at once, with the helicity read off from the field and the
sign condition explicit. The consequence for 2.b: in $\mathcal K$ there is no "repeat the construction at a second
radius" problem with the filling at all. The whole difficulty is that $F$, one function on $D\times S^1$, must be a
travelling profile (or time-independent) on two curves.

## 2. Three elementary consequences

Let $\hat F_n(y)=\frac1{T_0}\int F(y,\tau)e^{-2\pi i n\tau/T_0}d\tau$. A change of section multiplies $\hat F_n$ by a
single-valued phase, so its zeros and its winding on closed curves are intrinsic.

**Lemma C1 (index).** On a T-type candidate with data $(M,N,\nu)$, $\hat F_n=0$ on $C$ unless $\nu\mid n$, and for
$n=l\nu$ with nonzero $l$-th coefficient of $\tilde b$, $\hat F_{l\nu}$ is nowhere zero on $C$ with winding $lM$.
On an R-type candidate $\hat F_n=0$ on $C$ for all $n\ne0$. Consequences: inside a T-type candidate with $M\ne0$ some
$\hat F_n$ has zeros of total index $lM\neq0$; between two nested T-type candidates a common harmonic has zeros of
total index $l_2M_2-l_1M_1$; a harmonic present on one candidate and with $\nu_2\nmid n$ vanishes identically on the
other curve. (Proof: $\hat F_{l\nu}=\tilde b_l\,e^{2\pi i l\nu k/T_0}$ and $\oint dk=MT_0/\nu$.)

**Lemma C2 (reflection).** Suppose there is a continuous $\tau_0$ on $D$ with
$F(y,\tau_0(y)+t)=F(y,\tau_0(y)-t)$. This holds when a plane reflection $\sigma$ has $\sigma_*B=-B$ and every line
crosses the plane (the mechanism that closes all lines in X141 and X72 §5, `first_test.md` §3). Then every T-type
candidate has $M=0$. (Proof: $e^{2\pi in\tau_0/T_0}\hat F_n$ is real and nowhere zero on $C$, so its winding $lM$ is
$0$.) So in these fields a QS torus is resonant, helicity $(1,\iota)$, or has $\lvert B\rvert$ a function of
$\varphi_B$ alone.

**`first_test.md` §4 (helicity locking near a non-isodynamic axisymmetric reference): verified, with one added
hypothesis.** The argument compares homology classes on $S_\epsilon$ and on $S_0$. Hausdorff convergence does not
give that comparison. It is valid if for small $\epsilon$ the torus $S_\epsilon$ lies in a tubular neighbourhood $U$
of $S_0$ and $S_\epsilon\hookrightarrow U$ induces the marking-preserving isomorphism on $H_1$ (true for $C^1$
convergence). Then: pick a regular value $v$ of $\lvert B_0\rvert$ as a function of the poloidal angle on $S_0$; the
level curves of $\lvert B_\epsilon\rvert$ on $S_\epsilon$ at values near $v$ lie in thin rotation-invariant bands, so
their class is a nonzero multiple of the rotation circle, which has zero linking with the axis. Hence $N=0$, $M=\pm1$.
(CLAIM under that hypothesis; elementary.) It does not apply at the rapid-spin seed of §4, where $\lvert B_0\rvert$ is constant
on each reference torus; there every winding occurs at first order.

**Count (heuristic; confirms `first_test.md` §2 and sharpens it).** In $\mathcal K$ two T-type candidates impose that
one function of three variables restricted to two 2-tori is in each case a function of one variable composed with a
phase; the two phases and the two profiles are free functions of one variable. At a seed whose $F_0$ is constant on
the reference tori the first-order problem is *formally balanced* (§5: one real function against one real function),
but the linearised map is smoothing of infinite order, so the count gives no existence. Because the seed is rotation
invariant, the count is balanced only when the second radius is itself counted as an unknown (§5.5).

## 3. The harmonic-morphism vacuum class: no two QS tori with rational profiles or rational data

**Class (C7, `swarm/C7/harmonic_morphism_class.md`).** On a connected open $W\subset\mathbb R^3$ let $\zeta$ be defined
by $N(\zeta)\cdot x=g(\zeta)$, $N=(1-\zeta^2,i(1+\zeta^2),2\zeta)$, $g$ holomorphic, and $B=\nabla\operatorname{Im}F(\zeta)\ne0$
with $F'$ holomorphic. Two free holomorphic functions; contains López's fields and the knotted-axis examples. The
fibres of $\zeta$ are straight segments $x=x_0(\zeta)+t\,n(\zeta)$, and $(\zeta,t)$ is a global chart of $W$. C7's
formula (their §1, checked there to $10^{-40}$ by `hm_class.py`): with $u+i\chi=F(\zeta)$,
$$\lvert B\rvert^{-2}=a\,(\beta+A/2)^2+a\,c^2/4 ,\tag{3.1}$$
where $a(u,\chi)>0$ is the conformal factor of the round metric, $A,c$ are functions of $(u,\chi)$, and $\beta$ is
constant along each field line. Field lines lie over level curves $\Gamma$ of $u$; lines in a compact invariant set are
closed, over closed level curves. So **along the lines over one level curve, $\lvert B\rvert^{-2}$ is a quadratic
polynomial in the line label $\beta$ with coefficients depending on the potential time $\chi$.** I rederived (3.1) in
the form $1/F=m[(\sigma+A)^2+b^2]$, $\partial_\tau A=-\partial_cb$, lines closed iff the $\tau$-mean of the twist $b$ on
level curves is independent of $c$ (hand derivation, agrees with C7 under $g=2h$, $E=2q$).

Known: no member is QS on an open set of tori (C7); for $F=\log\zeta$ and covers not even one torus (X145
[c88d7cfc]); one torus for general $F$ is open [fed719ab].

**Theorem B.** Let $B$ be in this class on $W$. Let $T_2\subset W$ be a compact solid torus with $B$ tangent to
$S_2=\partial T_2$, and $S_1\subset\operatorname{int}T_2$ an embedded torus tangent to $B$ bounding a solid torus
$T_1\subset T_2$. If $\lvert B\rvert$ is constant along every field line of $S_1$ and of $S_2$, then $B=a\nabla\phi$
for the azimuth $\phi$ of some axis. In particular a nonsymmetric field of this class has no filling in which two
levels are resonant angular-QS tori (helicities $(1,\iota)$; versions (I) and (C) coincide here since both are
resonant).

**Proof.** *Step 1: $u$ is not constant on $S_1$.* $du$ is a closed 1-form on $W$ with $du(B)=0$ and $du(n)=0$. If
$du\rvert_{S_1}=0$, the compact $S_1$ is a leaf of $\ker du=\operatorname{span}(B,n)$ and contains the whole fibre through
each of its points. A fibre is an open straight segment, relatively closed in $W$; it cannot lie in a compact subset
of $W$. Contradiction.

*Step 2: three lines over one level curve.* By Step 1 the set $U_1\subset S_1$ where $du\rvert_{S_1}\ne0$ is open
and nonempty. Let $x\in U_1$. The fibre direction $n$ is orthogonal to $B$ and $du(n)=0$; if $n\in T_xS_1$ then
$T_xS_1=\operatorname{span}(B,n)\subset\ker du$, contradicting $x\in U_1$. So the fibre crosses $S_1$ transversally
at $x$. One side of it enters $T_1$ and, $T_1$ being compact in $W$, leaves it
at a second point $x'\in S_1$. The other side enters $T_2\setminus T_1$ and leaves it at a third point $x''$ on
$S_1$ or on $S_2$. The fibre stays in $W$ throughout because $T_2\subset W$. The three points have the same $\zeta$
and distinct $t$. Their field lines $\ell,\ell',\ell''$ lie in compact invariant sets, so they are closed and lie
over closed level curves (C7 §1); having a common value of $\zeta$, they lie over the same closed level curve
$\Gamma$, with three distinct labels $\beta_1,\beta_2,\beta_3$.

*Step 3: Vandermonde.* On each of the three lines $\lvert B\rvert^{-2}$ is constant: for all $\chi$ on $\Gamma$,
$a\beta_i^2+aA\beta_i+a(A^2+c^2)/4=\kappa_i$, $i=1,2,3$. The matrix $(\beta_i^2,\beta_i,1)$ is invertible, so
$a$, $aA$, $a(A^2+c^2)$ are constant on $\Gamma$. By (3.1), $\lvert B\rvert$ is then constant along **every** field
line over $\Gamma$, i.e. $B\cdot\nabla\lvert B\rvert=0$ on $\zeta^{-1}(\Gamma)$.

*Step 4.* Moving $x$ in $U_1$ across the level curves of $u\rvert_{S_1}$ moves $\Gamma$ through an open set of
level curves, so
$B\cdot\nabla\lvert B\rvert=0$ on a nonempty open subset of $W$, hence on $W$ by analyticity. Fact [edee85c6]
(ACCEPTED) gives $\Phi=ax_3+b$ or $a(\phi+\lambda x_3)+b$. A compact invariant torus bounding $T$ has
$\int_TB_3=\oint_{\partial T}x_3\,B\cdot n=0$, which excludes the translation field and $\lambda\ne0$. $\square$

**Remarks.** (i) The proof needs only three points of $S_1\cup S_2$ on one fibre, for an open set of fibres. One
torus gives two. *A single resonant torus is excluded as soon as an open set of fibres meets it three times inside
$W$* (a line through the hole of the torus does, if $W$ contains that chord). (ii) The López subclass was already
closed by X145 for one torus; Theorem B is for general $(F,g)$.

### 3.1 Pairs that are not both resonant (Theorems B′, B″)

**Types.** Let $V\subset W$ be a compact solid torus with $B$ tangent to $\partial V$. All lines in $V$ are closed,
each projects once onto a closed level curve, and the potential $\chi=\operatorname{Im}F(\zeta)$ gains the same $T_0$
along each (C7 §1). So the flow of $B/\lvert B\rvert^2$ is a free circle action on $V$. The quotient of a solid torus
by a free circle action is a disk (it is a compact surface with boundary whose fundamental group is a quotient of
$\mathbb Z$, and the total space of a circle bundle over an annulus or a Möbius band has a non-cyclic fundamental
group). Hence $V$ is
in class $\mathcal K$ of §1 with $\tau=\chi$ mod $T_0$, $\beta=0$, $I=0$, and a line generates $\pi_1(V)$. For an
invariant torus $S\subset V$ with base curve $C$ and line coordinate $\sigma$, Proposition A.2 says that if $S$ is an
angular-QS level of a filling, then it is

- **R-type** ($M\iota=N$): $\lvert B\rvert$ is constant on each line of $S$ and not constant on $S$; or
- **T-type** ($\nu=M\iota-N\ne0$): $\lvert B\rvert^{-2}=\hat\beta(\chi+k(\sigma))$ on $S$ with $\hat\beta$ nonconstant
  and $k'=\frac{MT_0}{2\pi\nu}\alpha'$, $\alpha'>0$. So $k'$ is nowhere zero if $M\ne0$, and $k$ is constant if $M=0$.

The **spectrum** of a T-type torus is the set of $m\in\mathbb Z\setminus\{0\}$ for which the coefficient
$\hat\beta_m$ of $e^{2\pi im\chi/T_0}$ in $\hat\beta$ is nonzero. For $\lvert B\rvert=b_s(M\vartheta_B-N\varphi_B)$ it
is $\nu$ times the set of nonzero Fourier frequencies of $b_s^{-2}$. An R-type torus has empty spectrum.

**Lemma B1 (regular fibres).** Let $S_1\subset\operatorname{int}T_2$, $S_2=\partial T_2$ be as in Theorem B. There is a
nonempty open set $\Omega$ of values of $\zeta$ such that for $\zeta\in\Omega$ the fibre contains a segment
$I_\zeta\subset T_2$ which (i) crosses $S_1$ and $S_2$ transversally, (ii) has its endpoints $z^\mp$ on $S_2$, and
(iii) contains two crossing points $y^\mp$ of $S_1$ between which it lies in $T_1$. The four points depend smoothly
on $\zeta$. They have the same $\zeta$ and the same potential mod $T_0$ (because $B\perp n$, and a line generates
$\pi_1$). Their lines are closed over the same closed level curve $\Gamma_u$, $u=\operatorname{Re}F(\zeta)$, with four
distinct labels that depend only on $u$. On each of the two tori the derivative $u_\sigma$ of $u$ along the base curve
has **opposite signs** at its two lines. For a single invariant torus $S=\partial V$, $V\subset W$ compact, the same
holds with the two points of (iii) alone.

**Proof.** With $U_1$ from Steps 1–2, $\zeta\rvert_{U_1}$ is a local diffeomorphism, so $\zeta(U_1)$ is open. By
Sard's theorem it contains a common regular value $\zeta_0$ of $\zeta\rvert_{S_1}$ and $\zeta\rvert_{S_2}$. Regularity
means that the fibre is transversal to the torus at each of its finitely many intersection points, and this persists
near $\zeta_0$. A fibre is an open segment, relatively closed in $W$, so it leaves the compact $T_2$ in both
directions. Let $I$ be the component of (fibre $\cap\,T_2$) through a point of $S_1$; its endpoints are on $S_2$.
$I\cap T_1$ is a finite union of nondegenerate segments; take one, with endpoints $y^\mp$. Distinct points of one
fibre have distinct $t$, hence distinct labels $\beta=t+\kappa$; moving $\zeta$ along $\Gamma_u$ moves each crossing
point along its line. Signs: the fibre enters the solid torus at $y^-$ and leaves it at $y^+$, so
$n\cdot\nu_{\rm out}$ has opposite signs. The 2-form $\frac i2d\zeta\wedge d\bar\zeta$ has kernel $n$, so it equals
$\lambda\,\iota_nd\mathrm{Vol}$ with $\lambda\neq0$, and on an oriented basis of the tangent plane of the torus its
value is $\lambda\,(n\cdot\nu_{\rm out})\,d\mathrm{Vol}(\nu_{\rm out},\cdot,\cdot)$. So the Jacobian of
$\zeta\rvert_S$ changes sign between $y^-$ and $y^+$. In the coordinates $(\sigma,\chi)$ of the torus the map to
$F(\zeta)=u+i\chi$ is $(\sigma,\chi)\mapsto(u(\sigma),\chi)$, with Jacobian $u_\sigma$, and $F$ is conformal.
$\square$

**Theorem B′.** Let $B$ be in the class on $W$.

- **(a) One torus, $M=0$.** Let $S=\partial V$ with $V\subset W$ a compact solid torus and $B$ tangent to $S$. Then
  $\lvert B\rvert$ restricted to $S$ is not a nonconstant function of the potential $\chi$. So $S$ is not angular QS
  with $M=0$ (helicity $(0,1)$, $\lvert B\rvert=b_s(\varphi_B)$) in any filling.
- **(b) Four lines.** Let $S_1,S_2$ be as in Theorem B, each of them R-type or T-type with $M\ne0$. Then their spectra
  coincide.
- **(c) Consequences.** A nested pair of one R-type and one T-type torus does not exist in any field of the class.
  If a field of the class is not $a\nabla\phi$ and one filling has two angular-QS levels, then both are T-type with
  $M_1M_2\neq0$ and equal spectra; in particular the two profiles have the same minimal period in the potential,
  $g_1\lvert M_1\iota-N_1\rvert=g_2\lvert M_2\iota-N_2\rvert$ with $g_i$ the gcd of the frequencies of $b_{s,i}^{-2}$.

**Proof of (a).** By Lemma B1 there are two lines of $S$ over $\Gamma_u$ for $u$ in an interval $J$, with labels
$\beta^\pm(u)$. Since $k$ is constant and the two points on a fibre have the same potential, on both lines
$\lvert B\rvert^{-2}=\hat\beta(\chi)$ after a shift of $\chi$. By (3.1), $(\beta^++A/2)^2=(\beta^-+A/2)^2$, so
$A=-(\beta^++\beta^-)$ does not depend on $\chi$. The functions $A,c$ of (3.1) satisfy
$$\partial_\chi A=-\partial_uc .\tag{3.3}$$
(With C7's $A=\operatorname{Re}E-2\kappa$, $c=\operatorname{Im}E$,
$\partial_{\bar\zeta}E=-2g/(1+\lvert\zeta\rvert^2)^2$, $d\kappa=\operatorname{Re}(\partial_{\bar\zeta}E\,d\bar\zeta)$
along $\Gamma_u$, and $\zeta_\chi=i\zeta_u$:
$\partial_\chi A=\operatorname{Re}(E_\zeta\zeta_\chi-E_{\bar\zeta}\bar\zeta_\chi)=\operatorname{Re}(i\,\partial_uE)$.
This is the relation $\partial_\tau A=-\partial_cb$ of my rederivation above.) So $c=c(\chi)$ on
$J\times\mathbb R/T_0\mathbb Z$, and (3.1) gives
$$a(u,\chi)=\frac{\hat\beta(\chi)}{D(u)+y(\chi)},\qquad D=\tfrac14(\beta^+-\beta^-)^2>0,\quad y=\tfrac14c^2\ge0 .$$
$a$ is the conformal factor of the round sphere in the coordinate $u+i\chi$, so $\Delta\log a=-2a$. With
$\Lambda=(\log\hat\beta)''$ this reads
$$\Lambda\,(D+y)^2+(2\hat\beta-D''-\ddot y)(D+y)+D'^2+\dot y^2=0 .\tag{3.4}$$
Three cases. *$y$ constant:* $a=\hat\beta(\chi)\,m(u)$ and $\Lambda(\chi)+(\log m)''(u)=-2\hat\beta(\chi)m(u)$; since
$\hat\beta$ is not constant, $m$ is constant, and then $(\log\hat\beta)''=-2m\hat\beta<0$ on the whole circle,
impossible for a periodic function. *$D$ constant:* $a=a(\chi)$ and $(\log a)''=-2a<0$, impossible likewise.
*Neither constant:* subtracting (3.4) at two values of $\chi$ with different $y$ gives
$D''=\gamma_2D^2+\gamma_1D+\gamma_0$ with constants $\gamma_i$, hence
$D'^2=\frac23\gamma_2D^3+\gamma_1D^2+2\gamma_0D+C_0$, and (3.4) becomes a cubic polynomial in $D$ with coefficients
depending on $\chi$ that vanishes on the interval of values of $D$. Its $D^3$ and $D^2$ coefficients are
$-\gamma_2/3$ and $\Lambda-\gamma_2y$. So $\Lambda\equiv0$: $\log\hat\beta$ is affine and periodic, so $\hat\beta$ is
constant. Contradiction in all three cases. $\square$

*Second proof of the third case.* $E$ satisfies $(1+\lvert\zeta\rvert^2)^2\partial_\zeta\partial_{\bar\zeta}E=-2E$,
i.e. $(\Delta_{S^2}+2)E=0$, so $c=\operatorname{Im}E$ solves $\Delta c=-2ac$ in the coordinate $u+i\chi$. With
$c=c(\chi)\not\equiv0$ this is $a=-\ddot c/2c$ where $c\ne0$: $a$ does not depend on $u$ there, so $D$ is
constant, which is the second case. ($c\equiv0$ is the first case.)

**Proof of (b).** For $\zeta\in\Omega$ the four lines of Lemma B1 have labels $\beta_i(u)$, $i\in\{1\pm,2\pm\}$.
(3.1) is quadratic in the label, so its third divided difference vanishes:
$$\sum_{i}\lambda_i(u)\,\lvert B\rvert^{-2}\bigl(u,\beta_i(u),\chi\bigr)=0\quad\text{for all }\chi,\qquad
\lambda_i=\prod_{l\ne i}(\beta_i-\beta_l)^{-1}\neq0.\tag{3.2}$$
On an R-type torus the two terms are constant in $\chi$. On a T-type torus $S_j$ they are
$\hat\beta_j(\chi+k_j^\pm(u))$ with $k_j^\pm(u)=k_j(\sigma^\pm(u))$. Suppose $m\neq0$ is in the spectrum of $S_j$ and
not of the other torus. The $m$-th Fourier coefficient of (3.2) is
$\hat\beta_{j,m}\,[\lambda_j^+e^{i\omega k_j^+}+\lambda_j^-e^{i\omega k_j^-}]=0$ with $\omega=2\pi m/T_0$. The
$\lambda$ are real, so $\omega(k_j^+-k_j^-)\in\pi\mathbb Z$ for all $u\in J$, and $k_j^+-k_j^-$ is constant on $J$.
But
$$\frac{d}{du}\bigl(k_j^+-k_j^-\bigr)=\frac{k_j'(\sigma^+)}{u_\sigma(\sigma^+)}-\frac{k_j'(\sigma^-)}{u_\sigma(\sigma^-)}\neq0 ,$$
because $k_j'$ has one sign ($M_j\neq0$) and $u_\sigma$ has opposite signs at $\sigma^\pm$ (Lemma B1). $\square$

**Proof of (c).** R with T, $M\neq0$: the spectra are empty and nonempty, against (b). R with T, $M=0$, and any pair
containing a T-type torus with $M=0$: against (a). R with R: Theorem B. $\square$

**Evidence.** CLAIM, complete proofs above. The algebra ((3.3) through $\partial_{\bar\zeta}E$, the reduction to
$a=\hat\beta/(D+y)$, (3.4) and its coefficients, (3.2), the equation for $E$) is checked exactly with sympy:
`checks/mixed_case_check.py` → `mixed_case_check.txt`, PASS. Part (10) of that file checks (3.3) once more against
C7's closed formula for $\kappa$ in the subclass $F=\log\zeta$ with symbolic $g$. A second consistency test of
(3.3) by hand: integrated over a level curve it says $\oint d\kappa=\frac12\partial_u\oint c\,d\chi$, and for
$F=\log\zeta$, $g=c_1\zeta$ this vanishes iff $c_1$ is real, which is C7's closed-line condition. All this checks
identities, not the geometric steps (Lemma B1), which are by hand. The proofs use C7's formula (3.1) and C7's statement that lines in a compact invariant
set are closed over closed level curves.

**Scope.** (a) is a statement about a single torus and closes the $M=0$ type of the open question [fed719ab]; one
R-type torus and one T-type torus with $M\neq0$ remain open there. (b), (c) are exact and global, for any $(F,g)$,
versions (I) and (C).

**Theorem B″ (finite spectra).** Let $S_1,S_2$ be as in Theorem B, both angular-QS levels of one filling, and
suppose that on each T-type one of them $\lvert B\rvert^{-2}$ is a trigonometric polynomial in the symmetry angle
$M\vartheta_B-N\varphi_B$ (for instance one harmonic; no condition on an R-type torus, where
$\lvert B\rvert^{-2}$ is constant in the potential on each line). Then $B=a\nabla\phi$. So in a field of the class that is not $a\nabla\phi$, two angular-QS levels of one filling are
T-type with $M_1M_2\ne0$, have equal spectra, and both profiles $b_s^{-2}$ have **infinitely many harmonics**.

**Lemma B2.** Let $a>0$ solve $\Delta\log a=-2a$ on $J\times\mathbb R/T_0\mathbb Z$ and be a trigonometric polynomial
in $\chi$ of degree $\le N$ for every $u\in J$. Then $a$ does not depend on $\chi$.

**Proof.** The equation is $a\Delta a-\lvert\nabla a\rvert^2+2a^3=0$. Write
$a=\sum_{\lvert m\rvert\le N}a_m(u)e^{2\pi im\chi/T_0}$ and let $N'$ be the largest $m$ with $a_m\not\equiv0$ on
$J$. The first two terms have degree $\le2N'$ in $\chi$, and the coefficient of $e^{2\pi i\,3N'\chi/T_0}$ in $2a^3$
is $2a_{N'}^3$. If $N'\ge1$ this gives $a_{N'}\equiv0$, a contradiction. So $N'=0$. $\square$

**Proof of Theorem B″.** Take the four lines of Lemma B1 over $\Gamma_u$, $u\in J$. By (3.1), $\lvert B\rvert^{-2}$
is a quadratic polynomial in the label with leading coefficient $a(u,\chi)$, so by Lagrange interpolation through
three of the lines
$$a(u,\chi)=\sum_{i=1}^3\frac{\lvert B\rvert^{-2}(u,\beta_i(u),\chi)}{\prod_{l\ne i}(\beta_i(u)-\beta_l(u))} .$$
On each line $\lvert B\rvert^{-2}$ is a translate $\hat\beta_j(\chi+k_i(u))$ of the profile of its torus (a constant
for an R-type torus), a trigonometric polynomial in $\chi$. So $a(u,\cdot)$ is a trigonometric polynomial for each
$u\in J$, and by Lemma B2 $a=a(u)$. Then $\partial_\chi$ is a Killing field of the round metric
$a(du^2+d\chi^2)$; a local Killing field of the round sphere is a rotation field, the level curves of $u$ are
latitude circles about its axis, and after rotating that axis to the vertical $F=k^{-1}\log\zeta+\text{const}$ with
$k$ real (C7 §3; the class is rotation invariant), first for $u\in J$ and then on $\zeta(W)$ by the identity
theorem for $F'$. So $B$ is a constant multiple of $\nabla\arg\zeta$, and $\zeta(\operatorname{int}T_2)$ is an open
connected union of latitude circles, i.e. an annulus $r_-<\lvert\zeta\rvert<r_+$ on which $g$ is holomorphic and
which contains $\zeta(S_1)$. This is the setting of fact [c88d7cfc] (X145, proved, ACCEPTED) with $d=1$: if
$d_SF\wedge d_S(B\cdot\nabla F)=0$ on an invariant torus, $F=\lvert B\rvert^2$, then
$g=c_0+c_1\zeta-\bar c_0\zeta^2$ and the field is the translated azimuthal vacuum. An angular-QS torus satisfies
the rank condition: on a T-type torus $F$ and $B\cdot\nabla F=F\partial_\tau F$ are functions of the one phase
$\tau+k(\sigma)$, and on an R-type torus $B\cdot\nabla F=0$. $\square$

**Evidence.** CLAIM, complete proof above; it uses Lemma B1, C7 §1 and §3, and the accepted fact [c88d7cfc]. The
top-coefficient statement of Lemma B2 is checked exactly for $N=1,2,3$ (`checks/mixed_case_check.txt`, part (11));
the Lagrange formula is part (3). **Scope.** Exact, global, any $(F,g)$, versions (I) and (C). The hypothesis is on
$\lvert B\rvert^{-2}$, not on $\lvert B\rvert$: a profile such as $\lvert B\rvert=B_0(1+\epsilon\cos\eta)$ has
infinitely many harmonics in $\lvert B\rvert^{-2}$ and is **not** covered.

### 3.2 Profiles with a pole (Theorem B‴)

**Theorem B‴ (meromorphic profiles).** Let $S_1,S_2$ be as in Theorem B, both T-type with $M_1M_2\ne0$, with
profiles $f=\hat\beta_1$, $h=\hat\beta_2$ ($\lvert B\rvert^{-2}$ as functions of the potential). Suppose $f$ and $h$
extend to meromorphic functions on a strip $\lvert\operatorname{Im}\chi\rvert<s$ and at least one of them has a pole
there. Then such a pair does not exist.

**Corollary (rational profiles).** Let $B$ be in the class and not $a\nabla\phi$. Then no filling has two angular-QS
levels (nested as in Theorem B) on each of which $\lvert B\rvert^2$ is a rational function of $e^{i\eta}$,
$\eta=M\vartheta_B-N\varphi_B$. In
particular there are no two QS levels on which $\lvert B\rvert$ (or $\lvert B\rvert^2$, or $\lvert B\rvert^{-2}$) is
a trigonometric polynomial of the symmetry angle. (Proof: pairs with an R-type torus or with $M=0$: Theorems B, B′.
Otherwise $\hat\beta_j$ is rational in $e^{i\omega\chi}$, hence meromorphic on $\mathbb C$; if one has a pole, B‴; if
none has, both are Laurent polynomials in $e^{i\omega\chi}$, B″.)

**Proof of Theorem B‴.** Suppose the pair exists. If only $h$ had a pole, Step 1 below, applied to that pole with
the roles of the tori exchanged, would produce a pole of $f$. So $f$ has a pole $\chi_*$ (not real).

*Step 0: four lines at every regular value.* Call $u_0$ a common regular value if it is a regular value of
$u\rvert_{C_1}$ and of $u\rvert_{C_2}$. Let $u_0$ be one, and $x$ a point of a line $\sigma_0$ of $S_1$ with
$u(\sigma_0)=u_0$. Since $u_\sigma(\sigma_0)\ne0$ the fibre through $x$ crosses $S_1$ transversally (Step 2 of
Theorem B). The component of (fibre $\cap\,T_1$) through $x$ is a nondegenerate segment whose other endpoint lies on
a line of $S_1$ with the same $u$, and the component of (fibre $\cap\,T_2$) containing it ends on two lines of $S_2$
with the same $u$; all four crossings are transversal because $u_0$ is a regular value. So the conclusions of
Lemma B1 hold for $u$ in a neighbourhood $J$ of $u_0$, with $\sigma_0$ one of the two lines of $S_1$. Notation: labels
$\beta_2^-<\beta_1^-<\beta_1^+<\beta_2^+$ (the points of $S_2$ are the ends of the segment), $x=\beta-\frac12(\beta_1^++\beta_1^-)$,
so the lines are at $x=-X_-,-\delta,\delta,X_+$ with $X_\pm>\delta>0$; phases $k_j^\pm(u)$;
$\Delta_j=k_j^+-k_j^-$, strictly monotone with $\Delta_j'\neq0$ (proof of B′(b)). Below, $J$ is shrunk finitely often.

*Step 1: poles match across the tori.* (3.2) holds for all complex $\chi$ in the strip, as an identity of meromorphic
functions, for each $u\in J$. The term $f(\chi+k_1^+(u))$ has a pole at $\chi_0(u)=\chi_*-k_1^+(u)$. The term
$f(\chi+k_1^-(u))$ has a pole there only if $\chi_*-\Delta_1(u)$ is a pole of $f$, which happens for a discrete set
of $u$. So for all other $u$ one of $\chi_*-k_1^++k_2^\pm$ is a pole of $h$. The two sets
$W_\pm=\{u\in J:\chi_*-k_1^+(u)+k_2^\pm(u)\in\mathrm{Poles}(h)\}$ are closed and their union is dense, hence all of
$J$, so one of them contains an interval; on it the continuous function $\chi_*-k_1^++k_2^s$ takes values in a
discrete set and is constant. So, on a smaller $J$, $k_2^s=k_1^++e_+$ for one sign $s$. The same argument for the pole
of $f(\chi+k_1^-)$ gives $k_2^{s'}=k_1^-+e_-$, and $s'=-s$ because $\Delta_1$ is not constant.

*Step 2: constant ratios.* For all $u\in J$ outside a discrete set, exactly the two terms $1^+$ and $2^s$ of (3.2)
are singular at $\chi_0(u)$ (the term $2^{-s}$ would need $\chi_*+e_+\mp\Delta_2(u)\in\mathrm{Poles}(h)$). Their
principal parts cancel, so the poles have the same order and $\lambda_1^+/\lambda_2^s$ is a constant; likewise
$\lambda_1^-/\lambda_2^{-s}$.

*Step 3: the four labels are rigid.* With the labels above,
$$\frac{\lambda_1^+}{\lambda_2^+}=-\frac{(X_++X_-)(X_++\delta)}{2\delta(X_-+\delta)},\quad
\frac{\lambda_1^-}{\lambda_2^-}=-\frac{(X_++X_-)(X_-+\delta)}{2\delta(X_++\delta)},\quad
\frac{\lambda_1^+}{\lambda_2^-}=\frac{(X_++X_-)(X_--\delta)}{2\delta(X_+-\delta)},\quad
\frac{\lambda_1^-}{\lambda_2^+}=\frac{(X_++X_-)(X_+-\delta)}{2\delta(X_--\delta)} .$$
In either case ($s=+$: the first two are constant; $s=-$: the last two) the product and the quotient of the two
constants give $X_++X_-=2R_0\delta$ and a linear relation between $X_\pm\pm\delta$, so $X_\pm/\delta$ are constants
and all ratios $\lambda_i/\lambda_l$ are constant on $J$.

*Step 4: the profiles are affinely related and the labels are concentric.* Group (3.2) as
$\lambda_1^+\Phi_+(\chi+k_1^+)+\lambda_1^-\Phi_-(\chi+k_1^-)=0$ with
$\Phi_+(\xi)=f(\xi)+\frac{\lambda_2^s}{\lambda_1^+}h(\xi+e_+)$, $\Phi_-(\xi)=f(\xi)+\frac{\lambda_2^{-s}}{\lambda_1^-}h(\xi+e_-)$,
functions of one variable with constant coefficients. Then $\Phi_-(\xi)=\mu\,\Phi_+(\xi+\Delta_1(u))$ with the constant
$\mu=-\lambda_1^+/\lambda_1^->0$, for all $u\in J$; so $\Phi_+$ has an interval of periods and is constant. Hence
$h(\xi+e_+)=c_+(f(\xi)-\varphi_+)$ and $h(\xi+e_-)=c_-(f(\xi)-\varphi_-)$ with the constants
$c_+=-\lambda_1^+/\lambda_2^s$, $c_-=-\lambda_1^-/\lambda_2^{-s}$ of Step 2, which have the same sign (both positive
for $s=+$, both negative for $s=-$, by Step 3). Comparing, $f(\eta-e_+)=\frac{c_-}{c_+}f(\eta-e_-)+\text{const}$ with $c_-/c_+>0$; a
nonconstant periodic function allows this only for $c_-=c_+$. By the formulas of Step 3 this is $X_+=X_-=:R_0\delta$,
$R_0>1$, and then $\mu=1$:
$$h(\xi+e)=\epsilon R_0\,f(\xi)+\text{const},\qquad \epsilon=+1\ (s=+),\ \ \epsilon=-1\ (s=-).$$

*Step 5: the conformal factor.* The quadratic (3.1) takes the values $v^\pm=f(\chi+k_1^\pm)$ at $x=\pm\delta$ and, by
Step 4, $\epsilon R_0v^{\pm}+\text{const}$ at $x=\pm R_0\delta$ (for $\epsilon=-1$ with the two values exchanged). Its
leading coefficient is the difference of the two half-sums divided by $(R_0^2-1)\delta^2$:
$$a(u,\chi)=\mu(u)\,\bigl[A(\chi+k_1^+(u))+A(\chi+k_1^-(u))\bigr],\qquad \mu=\frac{1}{(R_0+\epsilon)\,\delta(u)^2},\qquad
A=\tfrac\epsilon2f+\text{const}.$$

*Step 6: the Liouville equation at a pole.* For fixed real $u$ the equation
$a\Delta a-\lvert\nabla a\rvert^2+2a^3=0$ holds for complex $\chi$. Near the pole of $A(\chi+k_1^+(u))$, with
$t=\chi+k_1^+(u)-\chi_*$ and $a=\mu c\,t^{-p}+\dots$: the first two terms give
$\mu^2c^2p\,(1+k_1^{+\prime2})\,t^{-2p-2}$ and the third $2\mu^3c^3t^{-3p}$. So $p=2$ and
$\mu c=-(1+k_1^{+\prime}(u)^2)$. The pole of $A(\chi+k_1^-(u))$ has the same $c$, so $k_1^{+\prime2}=k_1^{-\prime2}$,
and since $\Delta_1'\ne0$: $k_1^\pm=\bar k\pm K(u)$ with $\bar k$ constant, $K'\neq0$, and
$\mu(u)=(1+K'(u)^2)/\Lambda_0$, $\Lambda_0=-c>0$.

*Step 7: residues.* Write $A=-\Lambda_0t^{-2}+r\,t^{-1}+\dots$ at the pole. With
$\Sigma=A(\chi+K)+A(\chi-K)$ the equation is
$(\log\mu)''\Sigma^2+\Sigma\Delta\Sigma-\lvert\nabla\Sigma\rvert^2+2\mu\Sigma^3=0$. At the pole of $A(\chi+K)$ its
$t^{-6}$ coefficient vanishes and its $t^{-5}$ coefficient is $2(1+K'^2)\Lambda_0r-2K''\Lambda_0^2$; at the pole of
$A(\chi-K)$ it is $2(1+K'^2)\Lambda_0r+2K''\Lambda_0^2$. Both vanish, so $K''=0$: $K=\kappa u+K_0$, and $\mu$ is constant.

*Step 8: $\kappa^2=1$.* Now $a=\bar A(\xi)+\bar A(\eta)$ with $\bar A=\mu A$, $\xi=\chi+\kappa u$, $\eta=\chi-\kappa u$,
and the equation reads
$(1+\kappa^2)(\bar A_\xi+\bar A_\eta)(\bar A''_\xi+\bar A''_\eta)-(1+\kappa^2)(\bar A_\xi'^2+\bar A_\eta'^2)
-2(1-\kappa^2)\bar A'_\xi\bar A'_\eta+2(\bar A_\xi+\bar A_\eta)^3=0$
(subscripts: the argument). Apply $\partial_\xi\partial_\eta$, divide by $\bar A'_\xi\bar A'_\eta$, apply
$\partial_\xi\partial_\eta$ again: $(1-\kappa^2)\,(\bar A''/\bar A')'(\xi)\,(\bar A''/\bar A')'(\eta)=0$. If
$\kappa^2\ne1$ then $\bar A'$ is an exponential, impossible for a nonconstant real periodic function. So $\kappa=\pm1$.

*Step 9: contradiction at a turning point.* Steps 1–8 give, on some subinterval of every neighbourhood $J$ of every
common regular value $u_0$ and for the branch of $C_1$ through any line $\sigma_0$ over $u_0$:
$dk_1/du=\pm1$, i.e. $k_{1,\sigma}^2=u_\sigma^2$. By continuity this holds at $\sigma_0$. Critical values have
measure zero (Sard), so such $\sigma_0$ are dense in the open set $\{u_\sigma\ne0\}\subset C_1$, and
$k_{1,\sigma}^2=u_\sigma^2$ on its closure. That set is not empty (Step 1 of Theorem B) and not all of $C_1$ ($u$ has
a maximum on $C_1$), so it has a boundary point, where $u_\sigma=0$ and therefore $k_{1,\sigma}=0$. But $k_1'$ is
nowhere zero because $M_1\neq0$. $\square$

**Evidence.** CLAIM, complete proof above (written in the last hour of the lane; it needs a referee more than
anything else here). The algebra of Steps 3, 5, 6, 7, 8 is checked exactly with sympy:
`checks/pole_check.py` → `pole_check.txt`, six parts, PASS. Steps 0–2, 4 and 9 are by hand. **Scope.** Exact, global,
any $(F,g)$, versions (I) and (C); both profiles must be meromorphic near the real axis with at least one pole.
**Remark.** Steps 5–8 single out one local structure: $a=\bar A(\chi+u)+\bar A(\chi-u)$ with
$\bar A'^2=-2\bar A^3+2c_2\bar A$ (a lemniscatic $\wp$-function; that this solves the Liouville equation is the
polynomial identity in `checks/rational_data_check.txt`, part (3)), so the round
metric has Liouville form $(\bar A(\xi)+\bar A(\eta))(d\xi^2+d\eta^2)/2$ in $\xi,\eta=\chi\pm u$ (I believe these are
sphero-conical coordinates of the sphere of directions; not verified). The Liouville equation alone allows it; it is
the turning points of the base curve that exclude it. I did not check whether $A,c$ can be completed for that $a$; the proof does not need it.

### 3.3 Rational data: no hypothesis on the profiles (Theorem R)

On $T_2$ the function $z=e^{c_0F(\zeta)}$, $c_0=2\pi/T_0$, is single-valued ($u$ is single-valued and $\chi$ is
defined mod $T_0$). **Rational data** means: on $T_2$, $\zeta=Z(z)$ and $g(\zeta)=\tilde g(z)$ with rational
functions $Z,\tilde g$. Such fields are instances of the rational case of the open fact [fed719ab]
($N(h(z))\cdot x=\tilde g(z)$, $B\propto\nabla\arg z$, with $h=Z$); $Z(z)=z$ is X145's class [c88d7cfc] with $d=1$.
*Caveat on the class:* as defined above, $g$ is a single-valued function of $\zeta$ and $(\zeta,t)$ is a global
chart. X145's covers $N(z^d)\cdot x=g(z)$, $d\ge2$, with $g$ not a function of $z^d$, and the corresponding part of
[fed719ab], are outside the class as defined. The proofs of this section use one fibre segment at a time and I expect
them to hold for such many-sheeted data, but I did not check that.

**Relation to existing work (read this first).** For this class the X145 referee proposes a **stronger,
single-torus** statement: the rank condition on one invariant torus already forces the azimuthal field
(`swarm/X145/review/rational.md`, a moving-pole argument on one torus; recorded under [fed719ab] as CLAIM, "needs a
fresh check", not accepted). If that proposal is accepted, Theorem R follows from it and adds nothing. Theorem R
is a proof of the two-torus consequence by a different route (four lines on two tori, reduction to B″ and B‴); it
does not use that file, and I read that file only after the proof below was written. The two arguments share
observation (β).

**Theorem R.** Let $B$ be in the harmonic-morphism class with rational data, and let one filling have two
angular-QS levels $S_1,S_2$ nested as in Theorem B. Then $B=a\nabla\phi$.

**Proof.** By Theorems B and B′ only two T-type tori with $M_1M_2\ne0$ are left; let $f,h$ be their profiles. Write
$\rho=e^{c_0u}$ and $t=e^{ic_0\chi}$, so that $z=\rho t$ and $\bar z=\rho/t$ for real $(u,\chi)$; $R^*$ is the
rational function $R$ with conjugated coefficients.

*(α) The conformal factor is rational in $t$.* $a=4\lvert\zeta_w\rvert^2/(1+\lvert\zeta\rvert^2)^2$, $w=u+i\chi$, and
$\zeta=Z(e^{c_0w})$ give, for real $u$,
$$a(u,\chi)=\frac{4c_0^2\rho^2\,Z'(\rho t)\,Z^{*\prime}(\rho/t)}{\bigl(1+Z(\rho t)Z^*(\rho/t)\bigr)^2}.$$
So for each real $u$, $a(u,\cdot)$ is a rational function of $e^{ic_0\chi}$ of degree bounded independently of $u$;
in particular it is meromorphic in $\chi\in\mathbb C$.

*(β) The profiles have isolated singular points.* On the line $(u,\beta)$, $\lvert B\rvert^{-2}$ is given by (3.1)
with $E=g'-2\bar\zeta g/(1+\lvert\zeta\rvert^2)$ and
$\partial_\chi\kappa=-2\operatorname{Re}(g\,\partial_\chi\bar\zeta)/(1+\lvert\zeta\rvert^2)^2$. For fixed real $u$,
$\operatorname{Re}E$, $\operatorname{Im}E$ and $\partial_\chi\kappa$ are rational in $t$, so $\kappa$ is a rational
function of $t$ plus finitely many logarithms, and $\chi\mapsto\lvert B\rvert^{-2}(u,\beta,\chi)$ continues
analytically along every path in $\mathbb C$ minus a discrete set (possibly with monodromy). Hence a profile is
either entire, or analytic in a maximal strip $\lvert\operatorname{Im}\chi\rvert<s$, $s<\infty$, and the set
$\Sigma$ of points of the line $\operatorname{Im}\chi=s$ across which it does not extend analytically is nonempty
(compactness modulo the period), closed and **discrete**. Call these the singular points.

*Case I: both profiles entire.* By the Lagrange formula in the proof of B″, $a(u,\cdot)$ is entire for $u\in J$. A
rational function of $t$ without poles in $\mathbb C\setminus\{0\}$ is a Laurent polynomial, so by (α) $a(u,\cdot)$
is a trigonometric polynomial of degree $\le N$ for all $u\in J$. Lemma B2 gives $a=a(u)$, and the rest of the proof
of B″ (which uses only $a=a(u)$ and the rank condition on $S_1$) gives $B=a\nabla\phi$.

*Case II: not both entire.* Let $s_f,s_h\le\infty$ be the widths of the maximal strips.

(i) *Steps 0–2 of B‴ hold with "singular point" in place of "pole".* Step 0 is unchanged. Say $s_f\le s_h$ and
$\chi_*\in\Sigma_f$. (3.2) holds in the strip $\lvert\operatorname{Im}\chi\rvert<s_f$. The term $f(\chi+k_1^+(u))$
does not extend across $\chi_0(u)=\chi_*-k_1^+(u)$. The term $f(\chi+k_1^-(u))$ does, unless
$\chi_*-\Delta_1(u)\in\Sigma_f$, which happens for a discrete set of $u$ ($\Delta_1$ is strictly monotone). For the
other $u$, if both terms with $h$ extended across $\chi_0(u)$, so would $f(\chi+k_1^+)$ (the weights are nonzero).
So $s_h=s_f=:s$ and one of $\chi_*-k_1^++k_2^\pm$ lies in $\Sigma_h$. (If $s_h\le s_f$ the same argument with the
names exchanged gives $s_f=s_h$; so in Case II always $s_f=s_h<\infty$ and $\Sigma_f\neq\emptyset$.) The closed-set
argument of Step 1 gives $k_2^s=k_1^++e_+$, $k_2^{-s}=k_1^-+e_-$ on a smaller $J$. Step 2: for $u$ outside a
discrete set the terms $1^-$ and $2^{-s}$ extend across $\chi_0(u)$, so
$\Psi_u(\xi)=f(\xi)+\rho(u)\,h(\xi+e_+)$, $\rho=\lambda_2^s/\lambda_1^+$, extends analytically across $\chi_*$. If
$\rho(u_1)\ne\rho(u_2)$, then $h(\xi+e_+)=(\Psi_{u_1}-\Psi_{u_2})/(\rho(u_1)-\rho(u_2))$ and then $f$ would extend
across $\chi_*$. So $\rho$ is constant on a dense set and, being continuous, on $J$; likewise
$\lambda_2^{-s}/\lambda_1^-$.

(ii) *Steps 3–5 of B‴ are unchanged*: they use the two constant ratios and real arguments only. So on $J$
$$h(\xi+e)=\epsilon R_0f(\xi)+\text{const},\qquad
a(u,\chi)=\mu(u)\bigl[A(\chi+k_1^+(u))+A(\chi+k_1^-(u))\bigr],\qquad A=\tfrac\epsilon2f+\text{const}.$$

(iii) *$\chi_*$ is a pole of $f$.* Fix $u\in J$ with $\chi_*-\Delta_1(u)\notin\Sigma_f$. The representation of $a$
holds for real $\chi$, hence in the strip. On the part of a small disc about $\chi_0(u)$ inside the strip,
$A(\chi+k_1^+(u))=a(u,\chi)/\mu(u)-A(\chi+k_1^-(u))$, and the right side is meromorphic on the whole disc by (α).
So $f$ extends meromorphically across $\chi_*$, and since it does not extend analytically, $\chi_*$ is a pole.

(iv) $\chi_*\in\Sigma_f$ was arbitrary, so $f$ is meromorphic near the closed strip
$\lvert\operatorname{Im}\chi\rvert\le s$ (the lower line by $f(\bar\chi)=\overline{f(\chi)}$), with a pole; by
$h(\xi+e)=\epsilon R_0f(\xi)+\text{const}$ so is $h$. Both are periodic, so they are meromorphic on a strip
$\lvert\operatorname{Im}\chi\rvert<s+\varepsilon$ with at least one pole, and Theorem B‴ applies: the pair does not
exist. $\square$

**Evidence.** CLAIM, complete proof by reduction to B″ and B‴; written in the last hour, by hand. The only machine
check that is new here: the expression in (α) agrees with the definition of $a$ and satisfies the Liouville equation
for one sample rational $Z$ at sample points, real and complex $\chi$, to 40 digits
(`checks/rational_data_check.txt`, parts (1), (2)); this checks the formula, not the argument. **Scope.** Exact, global, versions (I) and (C), no assumption on
$\lvert B\rvert$; rational data only. It uses (3.1), C7 §1 and §3, the accepted fact [c88d7cfc] (in Case I), and
Theorems B, B′, B″, B‴ of this file. It does not decide the single-torus question [fed719ab]; the X145 referee's
proposal would.

**Remark (data meromorphic on $\mathbb C\setminus\{0\}$).** Rationality is used twice: in (α), (β) only through
"$Z,\tilde g$ are meromorphic on $\mathbb C\setminus\{0\}$", and in Case I through the bounded degree. So Case II
holds verbatim for all data $(Z,\tilde g)$ meromorphic on the punctured plane: **for such data, the profiles of two
nested QS tori of one filling in a field that is not $a\nabla\phi$ would have to be entire functions of the
potential** (and, by B″, not trigonometric polynomials). In Case I the conformal factor is then holomorphic in
$t\in\mathbb C\setminus\{0\}$ but need not be a Laurent polynomial, and Lemma B2 does not apply. CLAIM, same proof,
same evidence. *Not written out and not checked:* if $Z,\tilde g$ are only meromorphic on an annulus
$\rho_-<\lvert z\rvert<\rho_+$, the same argument should show that the profiles of such a pair are analytic in the
strip $\lvert\operatorname{Im}\chi\rvert<c_0^{-1}\min(\log(\rho_+/\rho),\log(\rho/\rho_-))$, $\rho=e^{c_0u}$ at the
common regular values $u$: singular points of the profiles in the complex potential can only come from the
singularities of the data.

**Where this route stops.** Outside rational data (and, for data meromorphic on $\mathbb C\setminus\{0\}$, only
with entire profiles): two T-type tori with $M_1M_2\ne0$ whose profiles have infinitely many harmonics and are not
both meromorphic with a pole: entire profiles that are not trigonometric polynomials (for instance
$\lvert B\rvert^{-2}=e^{\cos\eta}$), and profiles with branch points or essential singularities. For every $m$ in the common spectrum and every $u\in J$,
(3.2) gives
$$\hat\beta_{1,m}\bigl[\lambda_1^+e^{i\omega k_1^+}+\lambda_1^-e^{i\omega k_1^-}\bigr]
+\hat\beta_{2,m}\bigl[\lambda_2^+e^{i\omega k_2^+}+\lambda_2^-e^{i\omega k_2^-}\bigr]=0 ,$$
and by Lagrange interpolation in the label the conformal factor is a combination of three translates of the profiles,
$$a=\frac{\hat\beta_1(\chi+k_1^+)}{2\delta(\delta-x_2)}+\frac{\hat\beta_1(\chi+k_1^-)}{2\delta(\delta+x_2)}
+\frac{\hat\beta_2(\chi+k_2^+)}{x_2^2-\delta^2}$$
($\pm\delta$, $x_2$: labels of the two lines of $S_1$ and of one line of $S_2$ measured from the midpoint of the first
two), which must solve $\Delta\log a=-2a$ together with (3.3). The mean over $\chi$ of (3.2) adds one alternative:
since $\sum\lambda_i=0$ and $\lambda_1^++\lambda_1^-$ vanishes exactly when the two pairs of labels have the same
midpoint, either the two profiles $\hat\beta_1,\hat\beta_2$ have the same mean, or
$\beta_1^++\beta_1^-=\beta_2^++\beta_2^-$ for all $u\in J$. (3.2) alone is never contradictory: the concentric
configuration with affinely related profiles of B‴, Step 4, solves it for every profile. It has to be combined with
the Liouville equation, and for transcendental profiles I have no substitute for the degree count of Lemma B2 or the
pole expansion of B‴. This case is **not decided**.

## 4. The rapid-spin seed (X144 chart): first-order reduction

X144's chart (`swarm/X144/transverse.md` §1–3): labels $y=re^{is}$ in the unit disk, time $t=m\tau$, parameters
$\sigma$ (bending) and $\kappa$, $\nu=\sigma+\kappa$, scaled strength $F=\log h/2\kappa$. The seed has
$F_0=\lvert y\rvert^2/2$, constant on every line. At $\sigma=0$ the seed is exact for every $\kappa$, so the bulk
error is $O(\kappa\sigma)$ and to first order in $\nu$ the zero-mean part of any solution of the bulk equations is a
homogeneous solution of X144 (9): $\tilde\eta=\nabla\phi$, $\phi$ harmonic in $y$ for each time frequency. With X144
(7), (10) and the seed error $\sigma r\cos(s+t)$, the time-dependent part of $F$ on the label circle $r=\rho$ is
$$\nu\sum_{n\ne0}\mathfrak F_n(\rho e^{is})\,e^{int}+o(\nu),\qquad
\mathfrak F_n(\rho e^{is})=\sum_j\bigl(\lvert j\rvert+n(n-2\operatorname{sign}j)\bigr)\rho^{\lvert j\rvert}\hat\phi_{j,n}e^{ijs}
\;+\;\delta_{n,\pm1}\tfrac{\sigma}{2\nu}\rho e^{\pm is}.$$
The multiplier vanishes only at $(j,n)=\pm(1,1)$. So each $\mathfrak F_n$ is a complex harmonic function on the disk,
free except that
$$\mathfrak F_1=P(z)+\overline{N(z)},\qquad P'(0)=\frac{\sigma}{2\nu}\neq0,\qquad N(0)=0 ,\tag{4.1}$$
$P,N$ holomorphic. (The $j=0$ mode is free in the limiting system and constrained at higher order; all statements
below hold for every $P(0)$.)

**First-order conditions (formal, CLAIM).** Let $S_C$ be QS tori of the perturbed fields with $C\to C_0$.
- R-type would need $\mathfrak F_1=0$ on $C_0$, hence $\mathfrak F_1\equiv0$: impossible when $\sigma\ne0$.
- T-type needs $F_0=\lvert y\rvert^2/2$ constant on $C_0$, so $C_0$ is a circle $\lvert y\rvert=\rho$; the mean
  displacement of $C$ absorbs the time mean; and $\mathfrak F_n(\rho e^{is})=\beta_ne^{inK(s)}$ for all $n$.
  In particular **$\lvert\mathfrak F_1\rvert$ is a nonzero constant on $\lvert z\rvert=\rho$**.
- The winding $w$ of $\mathfrak F_1$ on the circle gives the helicity $(M,N)=(w,m(w-1))/\gcd(w,m)$ (§1 with
  $T_0=2\pi$, $n=m$, $j=w$): $w=1$ is $(1,0)$, $w=-1$ is X144's $(1,2m)$, $w=0$ is $(0,1)$.

X144's torus is the case $\mathfrak F_1\rvert_{\lvert z\rvert=1}\propto E=z(1+az^2)/(z^2+a)$, $w=-1$.

So two QS tori at first order need: **a complex harmonic function $\mathfrak F=P+\bar N$ on the closed unit disk with
constant modulus on two circles**, say $\lvert\mathfrak F\rvert=1$ on $\lvert z\rvert=1$ and $=k$ on
$\lvert z\rvert=r<1$, with $P'(0)\ne0$. This is necessary, not sufficient (the other harmonics must lock to
$e^{inK}$, and higher orders are untouched). Monomials $cz^n$, $c\bar z^n$ are solutions on all circles; with
$P'(0)\ne0$ only $cz$, the pure bending term, which is the helically symmetric first-order field.

## 5. The two-circle problem

Notation: $\tilde n(z)=\overline{N(1/\bar z)}$, holomorphic outside the disk, zero at $\infty$.
$A=P+\tilde n$ equals $\mathfrak F$ on $\lvert z\rvert=1$ and $C=P+\tilde n(z/r^2)$ equals $\mathfrak F$ on
$\lvert z\rvert=r$. $k<1$ unless $\mathfrak F$ is constant ($\lvert\mathfrak F\rvert^2$ is subharmonic).

### 5.1 Rational data

Let $P,N$ be rational. Then $A$ is rational and unimodular on the circle:
$$A=c\,z^d\prod_{i=1}^a\frac{z-\alpha_i}{1-\bar\alpha_iz}\prod_{j=1}^e\frac{1-\bar\beta_jz}{z-\beta_j},\qquad
0<\lvert\alpha_i\rvert,\lvert\beta_j\rvert<1,\quad d\in\mathbb Z,\quad w=d+a-e ,$$
$w$ the winding of $\mathfrak F$ on $\lvert z\rvert=1$. $d>0$ iff $P$ has a pole at $\infty$ (then
$P(0)+\overline{N(\infty)}=0$); $d<0$ iff $N$ has a pole at $\infty$.

**Theorem D.** Let $\mathfrak F=P+\bar N$ be nonconstant with rational $P,N$ and constant modulus $1$ on
$\lvert z\rvert=1$ and $k$ on $\lvert z\rvert=r$, $0<r<1$. Then
1. $d\ne0$;
2. $w\neq0$, $\operatorname{sign}w=\operatorname{sign}d$, $k=r^{\lvert w\rvert}$, and $\mathfrak F$ has the same
   winding $w$ on $\lvert z\rvert=r$;
3. if $d\ge2$ then $P(z)-P(0)=O(z^d)$, in particular $P'(0)=0$; if $d\le-2$ then $N(z)=O(z^{\lvert d\rvert})$;
4. if $d\ge1$ then either $\mathfrak F=cz^d$ or $e\ge d+1$ (and $e\ge d+2$ if $a=e$); mirror statement for $d\le-1$;
5. if $N=0$ or $P$ is constant, $\mathfrak F$ is a monomial (no rationality assumption needed).

**Proof.** $C$ has exactly the poles: $1/\bar\alpha_i$ (from $P$), $r^2\beta_j$ (from $\tilde n(z/r^2)$), $\infty$ of
order $d$ if $d>0$, $0$ of order $\lvert d\rvert$ if $d<0$. $\lvert C\rvert=k\ne0$ on $\lvert z\rvert=r$ means
$C(z)\overline{C(r^2/\bar z)}=k^2$, so the zeros of $C$ are the reflections of its poles in that circle:
$$C=c'\,z^d\prod_i\frac{z-r^2\alpha_i}{1-\bar\alpha_iz}\prod_j\frac{1-\bar\beta_jz}{z-r^2\beta_j}=:c'B_r,\qquad
\lvert B_r\rvert=r^{w}\text{ on }\lvert z\rvert=r .$$
With $g=\prod_j(1-\bar\beta_jz)/\prod_i(1-\bar\alpha_iz)$ and $\hat g(z)=1/\overline{g(1/\bar z)}$ this is
$A=c\,z^wg(z)\hat g(z)$, $C=c'z^wg(z)\hat g(z/r^2)$; $g$ has no zeros or poles in the closed disk, $\hat g(z/r^2)$ none
in $\lvert z\rvert\ge r^2$, so $C$ has winding $w$ on $\lvert z\rvert=r$.

*$d=0$.* $C(\infty)=P(\infty)=A(\infty)$ gives $c'=c$. $\tilde n$ is holomorphic at $0$, so
$C(0)=P(0)+\tilde n(0)=A(0)\ne0$, which gives $c'r^{2(a-e)}=c$. Hence $a=e$, $w=0$, $k=1$, and $\mathfrak F$ is
constant. This proves 1.

*$d\ge1$.* $C-A=\tilde n(z/r^2)-\tilde n(z)\to0$ at $\infty$, and both have leading term $z^d$ there with
coefficients $c'\kappa,c\kappa$: $c'=c$, $k=r^w$, so $w\ge1$. *$d\le-1$:* apply this to $\bar{\mathfrak F}$, whose
boundary function is $1/A$. This proves 2.

*3.* For $d\ge2$: $A-C=c\,z^d(B-B_r)=O(z^d)$ at $0$, and $A-C=\tilde n(z)-\tilde n(z/r^2)=\sum_l\tilde n_l(1-r^{-2l})z^l$,
so $\tilde n_l=0$ for $1\le l\le d-1$; $A=O(z^d)$ then gives $p_l=0$ for $1\le l\le d-1$.

*4.* $A-C=c\,z^wg(z)\hat\Psi(z)$ with $\hat\Psi=\hat g(z)-\hat g(z/r^2)$, and $A-C$ has poles only at
$\beta_j,r^2\beta_j$ and vanishes at $\infty$. So $\hat\Psi$ vanishes at the $a$ poles of $g$ and to order $d+1$ at
$\infty$. Its poles are at $\beta_j$, $r^2\beta_j$ and, if $a>e$, at $0$ with order $a-e$; if $a=e$ it has a zero at
$0$. Unless $\hat\Psi\equiv0$ (then $\hat g$ is constant and $A=cz^d$), zeros $\le$ poles gives $e\ge d+1$, resp.
$e\ge d+2$.

*5.* $P$ holomorphic on the closed disk and unimodular on the circle is a finite Blaschke product, so rational with
$e=0$, $d\ge0$; apply 1 and 4. $\square$

**Corollaries for §4.** (a) With $P'(0)\ne0$: $d=1$ and $w\ge1$, or $d\le-1$ and $w\le-1$. (b) Both circles carry
the same winding, so the same helicity: **for rational first-order data only version (C) can occur**. (c) The X144
waveform has $d=1$, $a=0$, $e=2$, $w=-1$: **no second first-order QS circle**, at any radius. The same holds for
every rational QH-type ($w<0$) waveform whose antiholomorphic part $N$ is bounded at $\infty$, and for every
rational waveform with $A(0)\ne0,\infty$. (d) A QA-type ($w=1$) pair with rational data needs $d=1$, hence $a=e\ge3$: at
least three poles of $N$ and three zeros of $A$ in the punctured disk.

**The remaining system ($d=1$, simple nonzero $\alpha_i,\beta_j$).** The second circle is equivalent to
$$\Lambda(\alpha_i)=1\ (i\le a),\qquad\Lambda(\beta_j)=r^{-2w}\ (j\le e),\qquad\Lambda(z)=\frac{g(r^2z)}{g(z)} ,\tag{5.1}$$
(residues of $C$ and $cB_r$ agree at every pole; the difference is then a constant, which vanishes at $0$ because
$A(0)=C(0)=0$). (5.1) implies $s_1:=\sum\alpha_i-\sum\beta_j=0$. For $d=0$ the same residue conditions are
inconsistent (Theorem D.1).

**The smallest case is empty (hand proof).** By D.4 the smallest size with $a>e$ is $(a,e)=(3,2)$, $w=2$. Put
$q=r^2$, $\bar p(z)=\prod_i(1-\bar\alpha_iz)$, $\bar b(z)=\prod_j(1-\bar\beta_jz)$, and let $e_k,f_k$ be the elementary
symmetric functions of the $\alpha_i$ and the $\beta_j$. Then $\Lambda-1=N_1/(\bar p(qz)\bar b(z))$ with
$N_1=\bar p(z)\bar b(qz)-\bar p(qz)\bar b(z)$ of degree $\le5$. By (5.1) and $s_1=0$, $N_1$ vanishes to second order
at $0$ and at the three $\alpha_i$, so $N_1=\kappa z^2(z^3-e_1z^2+e_2z-e_3)$. Comparing coefficients:
$z^5$: $\kappa=-\bar e_3\bar f_2q^2(1-q)$; $z^4$: $(1+q)\bar f_1=q\bar f_2e_1$, and $e_1=f_1$, so $f_1=0$ or
$\lvert f_2\rvert=(1+q)/q>1$, hence $e_1=f_1=0$; $z^3$: then $1+q+q^2=q^2\bar f_2e_2$, so
$\lvert e_2\rvert\lvert f_2\rvert=(1+q+q^2)/q^2>3$, impossible for points in the unit disk
($\lvert e_2\rvert<3$, $\lvert f_2\rvert<1$). So there is no solution with $d=1$, $(a,e)=(3,2)$, real or complex,
for any $r$. (The coefficient formulas for $z^5,z^4,z^3$ are checked exactly with sympy:
`checks/lemma_checks.py` → `lemma_checks.txt`, part (1), PASS.) The cancellation of one term at $z^4$ is special to $a=3$; for $a\ge4$ the same comparison involves
$\sum1/\alpha_i$, which is not bounded, and I found no general argument.

**Checks.** `checks/rational_reduction_check.py` → `rational_reduction_check.txt`: on 12 random rational data, 40
digits: the two residue-ratio formulas behind (5.1) to $10^{-29}$ or better; $C(0)=A(0)$ and
$B_r(0)=r^{2(a-e)}A(0)/c$ for $d=0$ to $10^{-39}$; $\lvert B_r\rvert=r^w$ on $\lvert z\rvert=r$ to $10^{-40}$; $C$
against a direct Fourier evaluation of the Poisson extension to $3\cdot10^{-9}$ (truncation at 60 modes); the
$1/z$ coefficient identities to $3\cdot10^{-13}$ (finite evaluation point). PASS. These are identity checks of the
algebra, not of the theorem.

### 5.2 Local rigidity of monomials (any analytic data)

**Lemma E.** Fix $w\in\mathbb Z\setminus\{0\}$ and $0<r<1$. There is $\varepsilon(w,r)>0$ such that if
$\mathfrak F\rvert_{\lvert z\rvert=1}=e^{i(ws+\theta_0+\tilde\theta(s))}$ with $\tilde\theta$ real of mean zero and
$\sum_m\lvert\hat{\tilde\theta}_m\rvert<\varepsilon$, and $\lvert\mathfrak F\rvert$ is constant on
$\lvert z\rvert=r$, then $\tilde\theta=0$.

**Proof.** Let $X_a$ be the real mean-zero functions with $\sum\lvert\hat\theta_m\rvert e^{a\lvert m\rvert}<\infty$,
$t_1=\log(1/r)$, and $\mathcal G(\tilde\theta)$ the non-constant part of
$\lvert e^{-t_1\lvert D\rvert}e^{i(ws+\tilde\theta)}\rvert^2$. Since $\lvert j+m\rvert+\lvert j\rvert\ge\lvert m\rvert$,
$\mathcal G$ is an analytic map $X_0\to X_{t_1}$. Its derivative at $0$ is the Fourier multiplier
$i\,e^{-\lvert w\rvert t_1}\bigl(e^{-\lvert w+m\rvert t_1}-e^{-\lvert w-m\rvert t_1}\bigr)$, which is nonzero for
$m\ne0$ and comparable to $e^{-\lvert m\rvert t_1}$, hence an isomorphism $X_0\to X_{t_1}$. The inverse function
theorem gives local injectivity. $\square$

So a first-order field whose $\mathfrak F_1$ is close to the bending term $cz$ in this norm has no second QS
circle. The neighbourhood is not quantified. Check of the multiplier formula by finite differences for five pairs
$(w,r)$: relative error $\le2.3\cdot10^{-9}$, and $\min_{1\le\lvert m\rvert\le40}\lvert\text{multiplier}\rvert
e^{\lvert m\rvert t_1}>0$ (`checks/lemma_checks.txt`, part (3); float64, a check of the formula, not of the lemma).

### 5.2b Two moment identities (any data)

Write $\mathfrak F(\rho e^{is})=\sum_ju_j\rho^{\lvert j\rvert}e^{ijs}$ and $\pi_j=\lvert u_j\rvert^2$. On a circle
where $\mathfrak F=\kappa e^{i\Theta(s)}$, the mean of $\lvert\mathfrak F\rvert^2$ is $\kappa^2$ and the mean of
$\operatorname{Im}(\bar{\mathfrak F}\partial_s\mathfrak F)$ is $\kappa^2$ times the winding.

**Lemma F.** Let $\mathfrak F$ have constant modulus on $\lvert z\rvert=1$ and on $\lvert z\rvert=r$, with windings
$w$ and $w_r$. Then $\sum_j(j-w)\pi_j=0$ and $\sum_j(j-w_r)r^{2\lvert j\rvert}\pi_j=0$. If $w_r=w\ge1$, then
$$\sum_j(j-w)\bigl(r^{2\lvert j\rvert}-r^{2w}\bigr)\pi_j=0 ,$$
and every term is $\le0$ except those with $j<-w$, with equality only for $j=\pm w$. So if in addition $u_j=0$ for
all $j<-w$ (i.e. $N$ is a polynomial of degree $\le w$), then $\mathfrak F=cz^w$. Mirror statement for
$w_r=w\le-1$: a non-monomial solution needs $u_j\ne0$ for some $j>\lvert w\rvert$.

**Proof.** The four means give $\sum\pi_j=1$, $\sum j\pi_j=w$, $\sum r^{2\lvert j\rvert}\pi_j=k^2$,
$\sum jr^{2\lvert j\rvert}\pi_j=k^2w_r$. Expand the product. If all terms are $\le0$ then $\pi$ is carried by
$j=\pm w$, and a unimodular $u_wz^w+u_{-w}\bar z^w$ has $u_wu_{-w}=0$. $\square$

Check: for the X144 waveform on the unit circle, $\sum\pi_j=1$ and $\sum j\pi_j=-1$ to $10^{-15}$
(`checks/lemma_checks.txt`, part (2)).

Consequence for §4, without rationality: if the holomorphic part is the bending term alone, $P=P(0)+bz$, then no
pair of circles carries winding $-1$ on both (the QH-type winding of X144), whatever $N$ is. For rational data
the hypothesis $w_r=w$ always holds (Theorem D.2), so a rational QA-type pair needs modes of $N$ of order $\ge2$.

### 5.3 Exact reformulation (for a future proof)

Every analytic unimodular $A$ of winding $w$ is $c\,z^wg/\bar g$ on the circle with $g$ holomorphic and zero-free on
the closed disk, $g(0)=1$ (Wiener–Hopf). If, on $\lvert z\rvert=1$,
$$z^w\,\frac{g(z)-r^{2w}g(r^2z)}{\overline{g(z)}}\in H_{+,0},\qquad
z^{-w}\,\overline{g(z)}\,\frac{g(r^2z)-g(z)}{g(z)g(r^2z)}\in H_{+,0}\tag{5.2}$$
($H_{+,0}$: boundary values of holomorphic functions in the disk vanishing at $0$), then the harmonic extension has
modulus $r^w$ on $\lvert z\rvert=r$, and the two expressions are $(P(z)-P(r^2z))/c$ and
$(N(z)-N(r^2z))/\bar c$. For rational data (5.2) is also necessary (this is the proof of Theorem D). For
non-rational data necessity is not shown: the winding on the inner circle could differ by zeros of $\mathfrak F$
between the circles. In the limit $r\to1$ (5.2) becomes, with $\ell=zg'/g$: $\lvert\ell\rvert^2=w\sum_jP_{\beta_j}$ and
$\lvert\ell+w\rvert^2=w\,(d+\sum_iP_{\alpha_i})$ on the circle for rational data ($P_\gamma$ Poisson kernels), a
Serrin-type overdetermined problem ($\lvert\mathfrak F\rvert$ and its normal derivative both constant on one circle). For $(d,a,e)=(0,2,1)$ this limit gives $\lvert\beta\rvert^2=2/(1+\lvert\alpha_1\alpha_2\rvert^2)>1$
by hand, consistent with Theorem D.1. Evidence: derived by hand, not checked by machine.

### 5.4 Numerical exploration (float64; no root found proves nothing)

All through `swarm/sw run`, all finished. Each search solves the square real system at fixed $r$ by `scipy` hybrid
Newton from random starts and keeps roots with residual $<10^{-11}$ whose points are distinct, nonzero and inside the
disk by $10^{-4}$.

| file | class | cases | result |
|---|---|---|---|
| `checks/two_circle_real.py` → `.txt` | $d=0$, real $\alpha,\beta$ | 10 pairs $(a,e)$, $a\le6$; $r\in\{0.3,0.5,0.7,0.9\}$; 300 starts | 0 admissible roots in all 40 cases (as Theorem D.1 requires) |
| `checks/two_circle_d1_fixed_r.py` → `.txt` | $d=1$, real $\alpha,\beta$, system (5.1) | 12 pairs $(a,e)$, $a\le6$; $r\in\{0.3,0.5,0.7,0.9,0.97\}$; 300 starts | 0 admissible roots in all 60 cases |
| `checks/two_circle_odd.py` → `.txt` | $d=1$, $A=zR(z^2)$, real zeros and poles of $R$ (X144's symmetry class) | 10 pairs $(a',e')$, $a'\le5$; five radii; 300 starts | 0 admissible roots in all 50 cases; sanity line: X144 waveform has spread of $\lvert\mathfrak F\rvert$ $2\cdot10^{-15}$ at $\rho=1$ and $0.152$ at $\rho=0.8$ |

In every case most runs converge, always to degenerate configurations (a zero cancelling a pole, or a point at the
origin), i.e. to monomials. The searches cover only real configurations with at most 11 points and are not exhaustive
in any sense.

### 5.5 What is open here

**Conjecture (two-circle).** A complex harmonic function on the closed disk with constant modulus on two concentric
circles is a monomial $cz^n$ or $c\bar z^n$.

Status (all CLAIM, with complete proofs above): true for holomorphic or antiholomorphic $\mathfrak F$; for
rational data with $d=0$; for rational data with $d=1$, $(a,e)=(3,2)$; near monomials (Lemma E); when the
windings agree, $w_r=w\ge1$, and $N$ is a polynomial of degree $\le w$ (Lemma F). Open: rational $d=\pm1$ (system (5.1)) and non-rational data. Dimension count for (5.1): in the complex
class $2(a+e)$ real equations for $2(a+e)$ unknowns after removing the rotation and counting $r$, so isolated radii
are not excluded; in the real class $a+e$ equations for $a+e+1$ unknowns, so curves of solutions are not excluded
by counting. The searches saw none. If the conjecture holds, then at the rapid-spin seed two first-order QS tori
force $\mathfrak F_1=cz$ and then all harmonics $\mathfrak F_n=\beta_nz^n$: the first-order field is helically
symmetric on every torus. That would be first-order rigidity in a regime where, unlike near
$\nabla\phi$ (X142), the reference tori carry constant $\lvert B\rvert$ and the helicity is not locked.

## 6. What this says about the structure of the problem

1. In closed-line constant-pressure fields the filling is free and costs nothing (Prop. A). Every earlier difficulty
   attributed to "the second radius" is a difficulty about $\lvert B\rvert^2$ on line space: two curves on which one
   function on $D\times S^1$ degenerates to one variable.
2. Resonant pairs and transverse pairs are different problems. Resonant: $F$ is time-independent on two curves; in
   the harmonic-morphism class this is rigid because $1/F$ is quadratic in the label along a level curve and two
   tori give three or four labels (Theorem B). Transverse: a travelling profile on two curves; the index lemma shows
   the harmonics must wind, and reflection-closed fields, the only cheap source of closed lines, allow no winding.
   In the harmonic-morphism class the same quadratic structure gives more (Theorem B′): a straight fibre enters and
   leaves each torus, the phase difference between the entering and the leaving line is strictly monotone across
   level curves when $M\ne0$, and this is incompatible with any Fourier frequency that the other torus does not
   share. So a resonant torus cannot coexist with a non-resonant one, and what is left in that class is a
   same-spectrum pair of non-resonant tori. Two tori also determine the conformal factor $a$ of the direction
   sphere as a combination of three translates of the profiles; the Liouville equation is cubic in $a$, so
   profiles with finitely many harmonics are impossible (Theorem B″), and what is left has infinite spectra.
   For profiles with a pole in the complex potential the same equation is decisive in another way (Theorem B‴):
   poles of the four translates must cancel across the two tori, which makes the four labels concentric and the
   two profiles affinely related; the Liouville equation at the poles then forces the phases to move at unit speed
   in the conjugate potential $u$ ($dk/du=\pm1$, sphero-conical coordinates on the sphere of directions), and
   that is incompatible with the turning points of a closed base curve, where $dk/du$ must blow up. So the
   obstruction in this class is not a count but the geometry of a closed curve in line space. The winding of the phase ($M\ne0$) is what the argument uses; when
   there is no winding ($M=0$) the Liouville equation excludes even one torus. When the data are rational in
   $z=e^{2\pi F/T_0}$, the conformal factor is itself rational in $e^{2\pi i\chi/T_0}$; two tori express it through
   their profiles, so every singular point of a profile in the complex potential is a pole and no hypothesis on the
   profiles is needed (Theorem R). What survives all of this needs non-rational data: a pair of non-resonant tori
   with $M_1M_2\ne0$ and transcendental profiles that are entire, or whose singular points are not poles.
3. At a seed with constant $\lvert B\rvert$ on its tori the first-order problem is clean: constant modulus of a
   harmonic function on two circles. The bending term fixes the holomorphic derivative at the axis. The only known
   QS torus in that regime (X144) sits on a branch ($d=1$, $w=-1$) on which a second circle is impossible for
   rational data, and both circles must carry the same helicity. So in this regime version (I) is excluded at first
   order for rational data, and version (C) is reduced to system (5.1).
4. X167's accepted filled interval (INBOX 15:03) is a same-helicity family with shear, not two isolated tori. Nothing
   here uses it. In class $\mathcal K$ there is no shear and no flat gluing, so the two questions do not meet.

## 7. What failed, and why (exact scope)

- **Discrete symmetry carrying one torus to a nested one**: an isometry cannot map a solid torus onto a proper
  sub-torus (volume), nor can a homothety (shortest length of the core class); Möbius maps do not preserve the
  equations. Hand arguments only.
- **Congruent sections in the line-time chart**: forces a one-parameter group, i.e. symmetry.
- **Homogeneous degree-0 potentials** (Baird–Wood with $g=0$), and the **Kerr congruence** ($g\propto i a\zeta$) with
  azimuthal potential about a perpendicular axis: lines close,
  $1/F=\sin^2\!\alpha\,[\sigma^2+a^2\sin^2\!\alpha+2a\sigma\sin\alpha\cos\alpha\cos\tau-a^2\sin^4\!\alpha\cos^2\!\tau]$,
  no candidates (hand computation, not machine checked).
- **Sign or maximum-principle arguments on line space**: cannot work in general, since X142's first-order two-trace
  solutions exist.
- **Weak QS at constant pressure** (would give QS tori by choice of filling): needs invariance of $F$ under a field
  $a(y)\partial_\tau+v(y)$, a function of three variables; more overdetermined than 2.b itself.
- **Planar-poloidal fields with axisymmetric total pressure**: an axisymmetric leaf would be QA automatically, but
  unique continuation is expected to force symmetry (heuristic; not pursued).
- **Near $\nabla\phi$ inside the Baird–Wood class**: first-order resonant condition forces trivial data (hand).
- **Proof of the two-circle conjecture**: residue and counting arguments settle $d=0$ only; for $d=1$ every such
  identity I tried is consistent (it yields $s_1=0$ instead of a contradiction). Positivity in the reproducing-kernel
  form $\sum_n\frac{1-r^{2n}}n\lvert s_n\rvert^2=2we\log\frac1r$ gives only $e\ge1$, $w\ge1$.
- **Two non-resonant tori with $M_1M_2\ne0$ in the harmonic-morphism class, transcendental profiles**: (3.2)
  gives equality of the spectra (Theorem B′(b)), the Liouville equation excludes finite spectra (Theorem B″) and
  profiles with a pole (Theorem B‴). For entire profiles that are not trigonometric polynomials the degree count of
  Lemma B2 has no analogue (a growth argument of Wiman–Valiron type looks plausible but the $u$-derivatives are not
  controlled by the maximum modulus in $\chi$), and for branch points or essential singularities the cancellation
  of Step 2 of B‴ is not available in that form. Not decided. For rational data $(Z,\tilde g)$ the hypothesis
  on the profiles is not needed (Theorem R, §3.3): there the singular points are isolated and the conformal factor
  is rational, which turns every singular point into a pole.
- **Searches**: a truncated-Fourier Levenberg–Marquardt search and two bounded least-squares searches in the complex
  rational class were badly posed (see §8 and NOTES); they are not evidence and their scripts were removed.

## 8. Unfinished runs and cluster requests

- One run was stopped by the 900 s limit with no output: the first truncated-Fourier search (`two_circle.py 0.6`,
  in commit bbb4f71, since removed). **Unfinished, not a result.**
- Two bounded least-squares searches (`two_circle_rational.py 300`, `two_circle_pole_inf.py 200`, same commit)
  finished but were uninformative: no minimiser passed the admissibility filter, and the one "root" reported was a
  near-monomial with merging zeros (spread $4.9\cdot10^{-6}$). Superseded by §5.4.
- No cluster requests. No process is running.

## 9. Not pursued; what to try next

1. **Two-circle conjecture, $d=1$.** Either a proof for system (5.1) (the real class is balanced at fixed $r$, so an
   inequality is needed; the $r\to1$ form in §5.3 is the cleanest), or an exact search: (5.1) is polynomial, so for
   $(a,e)=(3,2)$ and $(3,3)$ a Gröbner or resultant computation would list all real solutions. Then non-rational
   data: show that zeros of $\mathfrak F$ between the circles cannot change the winding.
2. **Second order at the rapid-spin seed.** Even a first-order pair would meet the forced $n=2$ time harmonic, the
   same place where X142's branches stop.
3. **Harmonic-morphism class, one resonant torus for general $(F,g)$** [fed719ab]: by Remark (i) it is enough to
   find a third intersection of the fibres with the torus; otherwise the two-label problem
   $a(\beta_\pm+A/2)^2+ac^2/4=\kappa_\pm$ on each level curve, which gives
   $\lvert B\rvert^{-2}=K_2(u)+2K_1(u)x+a(u,\chi)(x^2-\delta(u)^2)$, $A/2+\beta_{\rm mid}=K_1/a$,
   $c^2/4=K_2/a-\delta^2-K_1^2/a^2$, to be combined with (3.3) and the Liouville equation. If $K_1\equiv0$ this
   gives $a=K_2(u)/(\delta(u)^2+c(\chi)^2/4)$, and the Liouville equation then forces $K_2=0$, which is impossible,
   or $a$ independent of $\chi$, which is the subclass $F=k^{-1}\log\zeta$ of C7 §3 treated by X145 (hand; algebra
   in `checks/mixed_case_check.txt`, part (7)). The case $K_1\not\equiv0$ is open. One T-type torus with $M\ne0$ is
   also open.
4. **Two non-resonant tori with $M_1M_2\ne0$ and transcendental profiles in that class**: the system at the end
   of §3.2. For profiles with a pole the matching described below as a heuristic is carried out rigorously in
   Theorem B‴; what is missing is the same for entire profiles and for other singularities.
   *Sketch for other isolated singularities, not written out and not checked:* let $f$ be analytic in
   $\lvert\operatorname{Im}\chi\rvert<s_f$ with a discrete set of singular points on the boundary line, and likewise
   $h$. Steps 1–5 of B‴ should go through with "singular point" in place of "pole" (Step 2: if the ratio
   $\lambda_2^s/\lambda_1^+$ took two values, $h$ and then $f$ would extend analytically across the point). Then
   $a=\mu[A(\chi+k^+)+A(\chi+k^-)]$ is singular at $\chi_*-k^+(u)$, a point that moves horizontally with $u$. In
   the general solution $a=4\zeta'(w_1)\bar\zeta'(w_2)/(1+\zeta(w_1)\bar\zeta(w_2))^2$, $w_{1,2}=u\pm i\chi$, the
   singularities at fixed real $u$ are double poles (antipodal pairs) or come from singular points of $\zeta$, and
   the latter sit at $\chi=\chi'+i(u-u')$, moving vertically with $u$. So unless $\zeta$ has a whole curve of
   singular points, the singularity is a pole and B‴ applies. (For rational data this sketch is carried out in
   Theorem R, §3.3, where the meromorphy of $a$ in $\chi$ is immediate.) If this is right in general, what remains open in the class is:
   entire transcendental profiles, and profiles or maps $\zeta$ with non-isolated singularities. A natural first step:
   $a=4\lvert\zeta'\rvert^2/(1+\lvert\zeta\rvert^2)^2$ with $\zeta$ holomorphic and periodic in $u+i\chi$, so
   the question is whether the spherical derivative of a periodic holomorphic map can be a sum of three travelling
   profiles with the phase differences of Lemma B1. A normal form of the whole class in the coordinate
   $w=u+i\chi$ that should help (hand derivation; agrees with C7 §4 for $F=\log\zeta$, including the closed-line
   condition): the data are $\varphi=\log a$ solving $\Delta\varphi=-2e^\varphi$ and a holomorphic $G=gF'$, both
   $T_0$-periodic in $\chi$, with $\oint a\operatorname{Im}G\,d\chi=0$ on level curves; then
   $E=G'+G\,\partial_w\varphi$, $\partial_\chi\kappa=-\frac a2\operatorname{Im}G$, and
   $\lvert B\rvert^{-2}=\frac a4\lvert2\beta-2\kappa+E\rvert^2$ on the line $(u,\beta)$. A T-type torus is a
   pair of line families $\beta^\pm(u)$ on which this is $\hat\beta(\chi+k^\pm(u))$ with $k^+-k^-$ strictly
   monotone.
   *A heuristic lead, not proved:* taking moduli in the Fourier form of (3.2) gives, for every common frequency $m$,
   $p_1+q_1\cos(\omega_m\Delta_1(u))=r_m^2\,[p_2+q_2\cos(\omega_m\Delta_2(u))]$ with
   $\Delta_j=k_j^+-k_j^-$, $p_j=(\lambda_j^+)^2+(\lambda_j^-)^2$, $q_j=2\lambda_j^+\lambda_j^-$,
   $r_m=\lvert\hat\beta_{2,m}/\hat\beta_{1,m}\rvert$. If the common spectrum is infinite, letting $m\to\infty$
   (two sinusoids of different frequencies cannot agree on a long interval) suggests
   $\Delta_2=\pm\Delta_1+\text{const}$, then $\lvert\lambda_1^\pm\rvert=r_\infty\lvert\lambda_2^\pm\rvert$,
   and with $\sum\lambda_i=0$ and the order of the four labels along the fibre this leaves only the concentric
   configuration $x_2^\pm=\pm r_\infty\delta$ with constant $r_\infty>1$, and profiles related by
   $\hat\beta_2=\text{const}+r_\infty\hat\beta_1(\cdot+\text{shift})$. Then
   $a=\bigl[C'+\tfrac12(\hat\beta_1(\chi+k_1^+)+\hat\beta_1(\chi+k_1^-))\bigr]/((r_\infty+1)\delta^2)$ is explicit
   in one profile, and the Liouville equation for it is the next test. I did not make the limit rigorous and did
   not carry out that test. The same matching can be seen in the complex $\chi$-plane: singularities of the four
   translates in (3.2) must cancel in pairs, and a pair on the same torus cannot cancel because $\Delta_j$ is not
   constant. One more equation is available: $E=g'-2\bar\zeta g/(1+\lvert\zeta\rvert^2)$ satisfies
   $(1+\lvert\zeta\rvert^2)^2\partial_\zeta\partial_{\bar\zeta}E=-2E$, i.e. $(\Delta_{S^2}+2)E=0$, so the twist
   $c=\operatorname{Im}E$ solves the linearised Liouville equation $\Delta c=-2ac$ in the coordinate $u+i\chi$
   (two-line computation; `checks/mixed_case_check.txt`, part (9)). I did not use it.
5. **X148's two-radii question** in the pressure construction was not looked at.
6. A force-free (non-vacuum) closed-line class with an explicit $F$ on line space, to test Prop. A.4 for transverse
   pairs away from perturbation theory. None is known to me.

## Files

- `result.md` (this file), `NOTES.md`.
- `checks/mixed_case_check.py`, `.txt`: exact sympy checks of the algebra of Theorems B′ and B″ (§3.1), eleven
  parts, PASS.
- `checks/pole_check.py`, `.txt`: exact sympy checks of the expansions in Theorem B‴ (§3.2), six parts, PASS.
- `checks/rational_data_check.py`, `.txt`: the conformal factor for rational data (Theorem R, step (α)) at sample
  points to 40 digits, and the special solution of the Remark in §3.2 as a polynomial identity; PASS.
- `checks/lemma_checks.py`, `.txt`: exact check of the $(3,2)$ coefficients; Lemma F on the X144 waveform; Lemma E
  multiplier by finite differences. PASS.
- `checks/rational_reduction_check.py`, `.txt`: identity checks for Theorem D, 40 digits, PASS.
- `checks/two_circle_real.py`, `checks/two_circle_d1_fixed_r.py`, `checks/two_circle_odd.py` with `.txt` outputs:
  float64 searches of §5.4.
- Rule issues: none found.
