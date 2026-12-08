# What g and k are (for X89-a)

M162, 7 Dec 2026. Checker: `meaning/check.py` (transcript `meaning/check.txt`, ALL OK, about 1 min). Evidence is
given per statement: **proved** (hand proof below, nothing refereed yet, so formally CLAIM until a referee reads it),
**exact** (exact computation, internally checked), **reading** (an interpretation, no claim).

**Notation.** The profile is $H=h(F,G)$, $W=w(F,G)=w_0e^{L}$ with (D) $h_G=G\,L_F+h\,L_G$ (M145 §1). Taylor
coefficients are taken at the axis point $(F,G)=(1,0)$; $h(1,0)=0$. Throughout
$$g:=\omega_F-4,\qquad k:=2\ell_{FG}+\omega_F\omega_G .$$
$\hat w:=w/w_0=e^L$, so $\hat w_G=\omega_G$, $\hat w_{GG}=\ell_{GG}+\omega_G^2$, $\hat w_{GGG}=m_{GGG}+3\omega_G\ell_{GG}+\omega_G^3$.

## 1. g and k are the profile on the axis level, measured from 2G²

**Proposition 1 (proved).** $h_G=0$, $h_{GG}=\omega_F$, $h_{GGG}=k$. Hence
$$h(1,G)-2G^2=\tfrac g2\,G^2+\tfrac k6\,G^3+O(G^4).$$
*Proof.* On $F=1$, (D) reads $h_G=G\,L_F+h\,L_G$ as functions of $G$. At $G=0$: $h_G=0$ since $h(1,0)=0$. Differentiate
once: $h_{GG}=L_F+G L_{FG}+h_GL_G+hL_{GG}$, so $h_{GG}=\omega_F$ at $G=0$. Twice:
$h_{GGG}=2L_{FG}+GL_{FGG}+h_{GG}L_G+2h_GL_{GG}+hL_{GGG}$, so $h_{GGG}=2\ell_{FG}+\omega_F\omega_G$. $\square$
Also $h_{GGGG}=3(m_{FGG}+\omega_F\ell_{GG})+\omega_Gk=3b+\omega_Gk$, with X89's $b$ (exact; `check.txt` (1) solves (D)
with undetermined coefficients, without recursion (3)).

So X89's three cases $k\ne0$ | $k=0\ne g$ | $g=k=0$ are read off the first two coefficients of the profile on the
axis level $|B|=B_0$, measured from $2G^2$.

## 2. The model h = 2G²/F: free fall of 1/|B|² along field lines

**Proposition 2 (proved).**
(a) Given (D), $h=2G^2/F$ holds iff $(F\partial_F+2G\partial_G)L=4$, iff $w=F^4\psi(G/F^2)$ with $\psi$ arbitrary.
(b) Along every field line, with $d/ds=B\cdot\nabla$ and Boozer time $d\tau=|B|^2ds$, $\beta=\log|B|$:
$$\Big(\frac1F\Big)''=\frac{2G^2-FH}{F^3},\qquad \beta_\tau=\frac G{2F^2},\qquad \beta_{\tau\tau}=\frac{FH-2G^2}{2F^4}.$$
So $H=2G^2/F$ iff $1/|B|^2$ is affine in $s$ on every line, iff $\log|B|$ is affine in $\tau$.
(c) For every profile, at points with $|B|=B_0$:
$$\beta_{\tau\tau}=g\,\beta_\tau^2+\tfrac{2k}3\,\beta_\tau^3+O(\beta_\tau^4).$$
*Proof.* (a) With $h=2G^2/F$, (D) reads $4G/F=GL_F+(2G^2/F)L_G$, i.e. $(G/F)[(F\partial_F+2G\partial_G)L-4]=0$. The
characteristics of $F\partial_F+2G\partial_G$ are $G/F^2=$ const, and $L=4\log F$ is one solution. (b) $F'=G$,
$G'=H$, $d/d\tau=F^{-1}d/ds$, $\beta=\tfrac12\log F$; differentiate. (c) Put $F=1$ in (b):
$\beta_{\tau\tau}=(h(1,G)-2G^2)/2$ with $G=2\beta_\tau$, and use Proposition 1. $\square$ (`check.txt` (1).)

**Reading (invariant measure).** (D) is $\partial_F(G/w)+\partial_G(h/w)=0$: the field-line dynamics of $|B|^2$,
$F''=h(F,F')$, preserves the measure $dF\,dG/w$ in the $(F,G)$-plane. For the model, $X=1/F$ moves freely, $X''=0$,
and $dF\,dG/F^4=dX\,dX'$ is its Liouville measure; $\psi$ is a free function of the first integral $X'$. So $g$ and
$k$ are the first two terms of the force on $\log|B|$, in Boozer time, at the axis level.

**Not a scaling class (proved).** Under $\tilde B(x)=\mu B(\lambda x)$, $\mu=e^m,\lambda=e^l$, the invariants scale as
$F:2m$, $G:3m+l$, $H:4m+2l$, $W:6m+3l$. Every $h=cG^2/F$ is invariant; (D) then forces $w=F^{2c}\psi(G/F^c)$;
with $\psi$ analytic and $\psi(0)\ne0$, invariance forces $\psi$ constant unless $c=3/2$, and $w\propto F^{2c}$ is
invariant iff $l=(4c-6)m/3$ [corrected after review (c)]. So every $\omega_F=2c$ is a scaling value; the model is $c=2$ and is singled out by (b),
not by scaling.

## 3. Boozer form; k = 0 for stellarator symmetry

- $\omega_F=3+(B_{20}+3B_{2c})/\bar\eta^2$ (M151 Result A [4c382de0]); with $\log|B|=\bar\eta X+r^2(\beta_{20}+\beta_{2c}\cos2v\vartheta+\dots)$,
  $\beta_{20}=B_{20}-\bar\eta^2/4$, $\beta_{2c}=B_{2c}-\bar\eta^2/4$: $g=(\beta_{20}+3\beta_{2c})/\bar\eta^2$ (algebra from Result A).
- $k=-3\big(B_{2s}(B_{20}-9B_{2c})+4\bar\eta B_{33s}\big)/(\bar\eta^4\lambda)$, independent of the shear of $\iota$
  (brief writer's third-order Boozer fit, `brief/meaning.py`; exact, internally checked; **not recomputed here**).

**Proposition 3 (proved).** For a stellarator-symmetric field, $h$ and $w$ are even in $G$. In particular
$k=\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=h_{FG}=0$; $g$ is unconstrained.
*Proof.* Stellarator symmetry is an orientation-preserving isometry $I$ (rotation by $\pi$) with $B(Ix)=-dI\,B(x)$.
Then $F\circ I=F$, and $(B\cdot\nabla f)\circ I=-B\cdot\nabla(f\circ I)$, so $G\circ I=-G$, $H\circ I=H$. Also
$\nabla F(Ix)=dI\nabla F(x)$, $\nabla G(Ix)=-dI\nabla G(x)$, and for the third function $\chi$ of the 3-form
$dF\wedge dG\wedge d\chi$ that defines $W$, $\nabla\chi(Ix)=-dI\nabla\chi(x)$; the two signs cancel and $\det dI=1$, so
$W\circ I=W$ [sign factor added after review (d)]. Hence
$h(F,-G)=h(F,G)$ and $w(F,-G)=w(F,G)$ on the image of a neighbourhood of the axis, which contains a neighbourhood
of $(1,0)$ (M145 §1) and is $G\mapsto-G$ symmetric. $\square$

So X89's case $k=0$ contains every stellarator-symmetric profile (the brief writer's Boozer formula gives the same:
$B_{2s}=B_{33s}=0$).

## 4. Where the 4 comes from: C3 at Q = 0

**Proposition 4 (proved by hand; exact check in M145's engine).** At $Q=Q_j=0$,
$$[Z\bar Z]H_2=4|g|^2+\tfrac{13}2h_F|K|^2,\qquad
\mathrm{C3}=K\bar K\big[(4-\omega_F)|g|^2-h_F\omega_G(K\bar g+\bar Kg)+(5h_F-h_{FF})|K|^2\big].$$
*Proof* (M145 §2 notation). At $Q=0$, (11) gives $K'=g$, $g'=h_FK$, so $\dot P=G_1/2$, $\ddot P=h_FP$; $q_2=0$,
$F_1=2P$, $F_2=3P^2$, $\alpha_1=2P$. Laplace (8) at $m=1$: $\Delta_vq_3=-\dot P$, so
$P_3=-(gZ\bar Z^2+\bar gZ^2\bar Z)/16$. By (9),
$G_2=10P\dot P+\langle d_vq_3,d_vF_1\rangle$ and
$$H_2=10\dot P^2+14h_FP^2+\partial_s\langle d_vq_3,d_vF_1\rangle+\langle d_vq_3,d_vG_1\rangle .$$
The harmonic part of $q_3$ gives only $Z^2,\bar Z^2$ terms here (Lemma M; at $Q=0$, $\partial_s$ keeps them pure).
Coefficients of $Z\bar Z$: $10\dot P^2\to5|g|^2$; $14h_FP^2\to7h_F|K|^2$;
$\langle d_vP_3,d_vF_1\rangle\to-(K\bar g+\bar Kg)/4$, whose $\partial_s$ is $-(|g|^2+h_F|K|^2)/2$;
$\langle d_vP_3,d_vG_1\rangle\to-|g|^2/2$. Sum: $4|g|^2+\frac{13}2h_F|K|^2$. The profile side is
$h(F,G)_2=h_FF_2+\tfrac12h_{FF}F_1^2+h_{FG}F_1G_1+\tfrac12h_{GG}G_1^2$ with $h_{FG}=h_F\omega_G$, $h_{GG}=\omega_F$;
its $Z\bar Z$ coefficient is $\frac32h_F|K|^2+h_{FF}|K|^2+h_F\omega_G(K\bar g+\bar Kg)+\omega_F|g|^2$. Subtract and
multiply by $K\bar K$ ((13)). $\square$

`check.txt` (4) builds $H_2$ in M145's engine (its definitions and multipole loop, executed unchanged) and confirms:
both $Z\bar Z$ coefficients at $Q=0$; the free octupole does not enter at $Q=0$; and, for all $Q_j$ with $c_3^*$,
$K\bar K[Z\bar Z](H_2-h(F,G)_2)$ equals the file C3 exactly.

**Reading.** The $|g|^2$ part of the geometric $H_2$ is $5-\frac12-\frac12=4$: the kinematics of $F_1=2P$ along the
line, less the Laplace correction $P_3$. It equals the $|g|^2$ part of $2G_1^2$, the model's $H_2$. Equivalently,
at $Q=0$ the $Z\bar Z$ part of $(1/F)''$ at degree 2 has no $|g|^2$ term. So C3's coefficient
$(4-\omega_F)|g|^2=\big(\partial_G^2(2G^2)-h_{GG}\big)|g|^2$ measures the profile against the model.

## 5. The velocity layers (V), and the profile part of (K3)

Velocity grading: $a,u,v$ degree 1, $\eta$ degree 2 (raw: `g0` 1, `Qj` $j$, the rest 0, with $K\bar g-\bar Kg=\delta$).

**(V) (exact, two exports).**
- Velocity top: profile-free in every row except C3, whose top carries only $(4-\omega_F)|g|^2$. In the chart, every
  $\omega_F^j$ at the top carries $a^{2j}$.
- Next layer: after $\ell_{FG}=(k-\omega_F\omega_G)/2$, only $\omega_F,k,\omega_G,\ell_{GG}$ and $h_F\omega_G=h_{FG}$
  (the last from C3).
Raw rows: brief writer's `brief/raw_top2.txt`. Chart rows (`swarm/M146/attach/rows/`, an independent export from
X88's `raw.py`): `check.txt` (5), all seven field components and the eight rows. In the chart, $k$ reaches the
next layer only in $R_0=\Xi_4-h_{FFF}$; $R_1,\dots,R_7$ have no $k$ there.

**Proposition 5 (profile part of X88's (K3); proved given (V)).** The velocity top of every chart row is a
polynomial over $\mathbb Q$ in the positions$^{\pm1}$, $a,u,v,\eta$ and $G=(\omega_F-4)/(16tcd)$; no other profile
constant occurs.
*Proof.* A chart row is a raw L4/L5 row with the jets $r_j,s_j$ substituted, $r_{j+1}=(D+u)r_j$, and its charged
derivatives $D+m(a-2c)$. $D$ raises the velocity degree by at most one, so the top of a jet or derivative uses only
the degree-raising part $D_v$ (X88 §3 (3)). The only constant in $D_v$ comes from $A=-\frac t{16cd}\mathrm{C3}|_{r_2=s_2=0}$,
whose top is $Ga^2$ plus profile-free terms, by (V) for C3 (in the chart $|g|^2\mapsto a(a+\delta t)/t$, top $a^2/t$).
The raw L4/L5 tops are profile-free by (V). $\square$
The other half of (K3), one position monomial $t^\nu cd$ per row, is not about the profile and is not addressed.

**Consequence.** Every statement made at X88's velocity boundary can depend on the profile only through $G$. So
each occurrence of $\omega_F=4$ there (X88's $G$, and the boundary-derived $Y$, $\kappa$ of M146/M148 and the R16
survivor, as listed in `rounds/R17/RESULTS.md` Sec. 3 item 2) is $G=0$, that is, the vanishing of C3's top
coefficient $(2\cdot2-h_{GG})|g|^2$. (Reading for the cited lanes: their derivations were not re-traced here.)

**(V) itself by hand?** Not done. It would need velocity-degree bounds for every field and multipole of M145 §2-3
(for instance $\deg F_m\le2m-3$, $\deg G_m\le2m-2$ for $m\ge2$, and the same for $c_n^*$), after which a profile term
$h_{ab}[(F-1)^aG^b]_m$ has degree $\le 2m-2-b$ for $m\ge3$, below the row top. Plausible; unchecked.

## 6. At the collision point q (summary of `q.md`)

At X89's point $q$ the profile enters the intrinsic scalars (the norms $N_i$ and minors $D_{1j}$) through the Taylor
coefficients of $h$ and $\hat w$, affinely in all of them except $h_{GG},h_{GGG}$ (exact through the computed
weights). The norms' faces see only $g$ resp. $k$. At $k=0$ the minors' faces see in addition exactly $h_{FGG}$ and
$\hat w_{GGG}$, and $D_*$ is the combination that removes this two-dimensional nuisance. This is a weight phenomenon,
not a coordinate change to a $(g,k)$-model profile. Details and evidence: `q.md`.

Layers and depth (M162-a, exact at every position, `q.md` §6): through radial depth 6 the first two $h$-layers of the
residuals at $q$ depend on the profile only through $g,k$ (first layer) and $g,k,h_{FGG},\hat w_{GGG}$ (second layer);
at $g=0$ the first-layer constants $\omega_G,h_{FG},\hat w_{GG}$ go into the base-point shift (a coordinate change),
at $g\ne0$ the first layer carries $g\,h_{FG}$ from depth 7 on. Stellarator symmetry makes $k=\hat w_{GGG}=0$ (Prop. 3
and $\hat w_{GGG}=m_{GGG}+3\omega_G\ell_{GG}+\omega_G^3$), so for such profiles the only nuisance at the $k=0$ face is
$h_{FGG}$ (the referee's observation). The base-point shift at $q$ is induced by a global weight-0 field
$h(\gamma_a\partial_a+\gamma_u\partial_u+\gamma_v\partial_v+\gamma_h\partial_h)$; at $p_u,p_v$ no global weight-0 field induces the
$\omega_G$ class (`q.md` §7), so the mechanism is not the same at the three points.
