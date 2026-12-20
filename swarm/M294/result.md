# M294 result: zero transform forces a circle, for jets

Lane M294, 20 Dec 2026. Every computation is exact over $\mathbb Q$ and **internally checked** (CLAIM until a
referee re-derives it). Conventions: [X162 disk.md §1](../X162/disk.md) (`b29712d1`): $q=r^2=2\psi$, $l=g\varphi_B$,
$D=\partial_l$, $R=\partial_\theta$, $\omega=n+j_2q+\dots$, $n=w_0/g$, $b=1+u+\dots$, $X_1=(u/k,\ k(\sigma u+v),\ 0)$
in the Frenet frame $(N,L,T)$.

## Most important first

1. **Task 1 is proved at the jet level, and it needs only the literal third-order jet (P4).** At $n=0$ the
   shape-degree-2 and -3 terminal rows *are* X156's energy equation and two moment equations, exactly, with
   explicit constants. These identities are checked twice: on X156's chart (`theorem1`, sympy), and without a
   chart by ideal membership (`cert1`, flint). So X156's ACCEPTED periodic rigidity (`68049543`) applies to the jet:
   - **Theorem A.** A literal P4 QS jet with $w_0=0$ about a closed axis (with $k>0$) has a circular axis, $I_2=0$
     and constant tilt $\sigma$.
   - Neither (R4), (R5$_0$) nor any P5 row is used. With M278 §3.2 (literal P5 suffices there), **every P5 jet at
     $w_0=0$ on a closed axis, literal or strict, is axisymmetric through order four.** The $w_0=0$ line of M278
     Theorem 1's stratum table therefore holds for jets, and holds in both conventions.
   - What is read: $X$ through degree 3, $b$ through degree 3 independent of $l$, $\beta$ through degree 2, the
     radial equation through degree 2, the degree-1 pairing, and four of the five rows of terminal degrees 2 and 3
     ($c_{20},c_{21},c_{31},c_{32}$). This is the jet form of $E=o(r^3)$.
2. **Task 2: M278 §3.2 is confirmed in three ways.** These cover the induction and the constants.
   - (a) An $n$-free rewrite of X162's recurrence, written from scratch, sharing no code with `circle0.py`. Exact; it
     covers both the induction and the constants. With symbolic $n$ this rewrite reproduces X162's ACCEPTED
     `cartesian.py` exactly on every terminal coefficient over a *free* axis.
   - (b) An ambient check in $\mathbb R^3$ of M278's own map, using the primary equations only (no covector, no
     pairings, no rows). It covers the constants through shape degree 3.
   - (c) Grad–Shafranov for actual axisymmetric equilibria with $\iota(0)=0$.
   All agree with M278's claims.
3. **New: the strict notion at $n=0$ is smaller than M278 Theorem 1(a) states.** At $n=0$, (R4) reads
   $j_2R\beta_2=\mathrm{pp2}(S_2-\langle S_2\rangle)$. On the circle fibre this is $j_2\beta_2=0$, and M278's solved
   $\beta_2$ then forces, **if $j_2\ne0$, a round cross-section: $k=1$, $\sigma=0$.** (R5$_0$) then adds $f_2=0$,
   $b_{11}=0$, $3b_{20}-b_{02}=2$ and fixes $p_{\psi}$'s $q^2$ coefficient.
   - So "$k,\sigma$ free" in Theorem 1(a) at $w_0=0$ holds for literal jets only.
   - Grad–Shafranov confirms every one of these relations for actual fields, independently. With $\iota(0)=0\ne\iota'(0)$
     the leading flux surfaces are round, and the Shafranov shift $C$ is the one free parameter:
     $b_{20}=1-C$, $b_{11}=0$, $b_{02}=1-3C$, $f_2=0$, $\mathrm{pp4}=j_2^2(1+16C)/2$.

## 1. The strict notion at $n=0$

The radial force equation ([X162 disk (1)](../X162/disk.md)) is
$(D+\omega R)\beta=G_\psi+\omega I_\psi+p_\psi S=p_\psi(S-\langle S\rangle)$, with the two-angle mean. At $n=0$,
$\omega=j_2q+j_4q^2+\dots$, so at degree $d$ it reads $D\beta_d=F_d$, where $F_d$ collects
$-\sum_{i\ge1}j_{2i}q^iR\beta_{d-2i}$ and $[p_\psi(S-\langle S\rangle)]_d$. A periodic $\beta_d$ exists iff the
$l$-mean of $F_d$ vanishes. With $p_\psi=\mathrm{pp}+\mathrm{pp2}\,q+\mathrm{pp4}\,q^2$, the degrees are
([radial0.py](radial0.py) → [radial0.txt](radial0.txt), own code; the mean identity is checked through degree 5):

| $d$ | equation at $n=0$ | consequence |
|---|---|---|
| 1 | $D\beta_1=-2\,\mathrm{pp}\,u$ | $\mathrm{pp}=0$, $\beta_1$ constant |
| 2 | $D\beta_2=0$ (at pp $=0$) | $\beta_2$ constant |
| 3 | $D\beta_3=-q\,(j_2R\beta_1+2\,\mathrm{pp2}\,u)$ | $\beta_3$ constant, $j_2R\beta_1=-2\,\mathrm{pp2}\,u$ |
| 4 | $D\beta_4=q\,[\mathrm{pp2}(S_2-\langle S_2\rangle)-j_2R\beta_2]$ | **(R4)$_0$**: $j_2R\beta_2=\mathrm{pp2}(S_2-\langle S_2\rangle)$ |
| 5 | $D\beta_5=q\,[\mathrm{pp2}\,S_3-2\,\mathrm{pp4}\,qu-j_2R\beta_3-j_4qR\beta_1]$ | **(R5$_0$)$_0$**: $\exists\,\mathrm{pp4},j_4$ with $\mathrm{pp2}\,S_3-j_2R\beta_3=q(j_4R\beta_1+2\,\mathrm{pp4}\,u)$ |

Rows 1–3 are inside P5. Once they hold, every $F_d$ is $l$-independent, because $b$ through degree 4 and
$\beta_1,\beta_2,\beta_3$ are. So "the $l$-mean vanishes" means "$F_d=0$".

**Definition.** A *strict fourth-order jet at $w_0=0$* is P5 + (R4)$_0$ + (R5$_0$)$_0$. (R5$_0$)$_0$ always applies,
since pp $=0$ is forced at $n=0$.
- (R4)$_0$ reads $b_2$, $\beta_2$, $j_2$, pp2. These are P5 data.
- (R5$_0$)$_0$ reads $b_3$ (through $S_3$), $\beta_1$, $\beta_3$, $j_2$, pp2. These are P5 data, with an existential
  over the two next-order constants pp4, $j_4$. Equivalently: $\mathrm{pp2}\,S_3-j_2R\beta_3\in q\cdot\mathrm{span}\{u,R\beta_1\}$.

So both are conditions on P5 data alone. Both hold for the truncation of every smooth equilibrium. Neither is used in
Theorem A.

## 2. Theorem A (Task 1)

**Theorem A.** Take a literal third-order QS jet at $n=0$ about a closed axis with curvature $k>0$. That is: the map
$X$ through degree 3, $b$ through degree 3 independent of $l$, $\beta$ through degree 2, the radial equation through
degree 2, and the shape equations through degree 3 (the degree-1 pairing and the terminal polynomials of degrees 2
and 3). Then:
- $k$ is constant and $\tau=I_2$;
- the axis is a circle, $\tau=I_2=0$ and $\sigma$ is constant.

Any choice of the gauges is allowed: $c_{03}$ and the mean of $\beta_2$ are kept free.

**Proof.** Write $x=(\log k)'$, $y=\tau-I_2$, $w=k^2$, $m=-\sigma$, $r=x^2+y^2$ and $E=r+w/4$. The engine is
[free0.py](free0.py) → [free0.txt](free0.txt) and `free0_rows.json` (sha256 `b96643af…`). It is my own code, from
X162 disk §§1, 3, with no division by $n$. The axis $k,\tau,\sigma$ is free, with the rates $Dk=kx$, $D\tau$ free and
$D\sigma$ from the pairing. The identities are checked in [theorem1.py](theorem1.py) → [theorem1.txt](theorem1.txt).

1. *Degree 1.* The terminal polynomial of degree 1 is $\tfrac12(2\tau+k^2D\sigma-2I_2)$. This is checked with $D\sigma$
   free. So $m'=-D\sigma=2y/w$: this is X156's $m'=2\nu y$ with $\lambda=2I_2$.
2. *Radial equation* (§1, rows 1–2): pp $=0$, and $\beta_1,\beta_2$ are constant.
3. *Energy.* $c_{21}=\tfrac43E'-\tfrac13\beta_{1,u}$, an identity in the free jet. $E$ is periodic, so
   $\beta_{1,u}=0$ and $E'=0$.
4. *The free binormal term.* $c_{20}=\tfrac{2k}3(f_2'-xf_2)+\dots$ solves $f_2'$ with pivot $2k/3$. After this
   substitution $c_{31}$ and $c_{32}$ contain no $f_2$. They never contain $f_3$, so $c_{30}$ is not needed.
5. *The moments.* Where $E'=0$, exactly,
   ```math
   c_{32}=-\Big(S''-w\{p_1+2p_2m+p_3(m^2+w^{-2})\}+\alpha\Big),\qquad
   c_{31}=-2\Big(\mathcal T'-w\{p_0+2p_1m+p_2(m^2+w^{-2})\}+\beta\Big).
   ```
   Here $S,G,\mathcal T$ are those of `68049543`: $S=xy'-yx'+(E+r)y$,
   $G=g+w^2/16-(x'-2y^2)^2-(y'+2xy)^2-\lambda S$, $\mathcal T=G/w-Cy-mS'$. The constants are
   ```math
   \lambda=2I_2,\quad C=2I_2+\tfrac12\beta_{1,v},\quad g=2E^2-\tfrac{\lambda^2E}2,\quad
   (p_0,p_1,p_2,p_3)=\big(0,\tfrac{j_2}4,0,\tfrac{3j_2}4\big),
   ```
   ```math
   \alpha=\tfrac14\big(\beta_{1,v}b_{02}+2\beta_{2d}+4I_4\big),\qquad
   \beta=\tfrac1{24}\big(3\beta_{1,v}b_{11}-8\beta_{1,u}+12\beta_{2c}\big),
   ```
   with $\beta_2=\beta_{2c}(u^2-v^2)+2\beta_{2d}uv+\beta_{2m}q$, $\beta_1=\beta_{1,u}u+\beta_{1,v}v$. All are
   constants by step 2. The check runs on X156's chart: on $\{r\ne0\}$, $E'=0$ holds iff
   $x'=(2y-h)y-w/4$, $y'=(h-2y)x$ for a smooth $h$, and there the two identities are polynomial identities in
   $(x,y,k,\sigma,h,h',h'')$. On the interior of $\{r=0\}$ they are checked directly. By continuity they hold
   everywhere. A second check without the chart is [cert1.py](cert1.py) → [cert1.txt](cert1.txt) (flint only).
   With $F_1=c_{32}+M_1$ (19 terms) and $F_2=c_{31}+2M_2$ (58 terms), pseudo-division by $E''',E'',E'$ in
   $(x''',x'',x')$ leaves remainder 0, and so does pseudo-division in $(y''',y'',y')$. So
   $(2x)^aF_i$ and $(2y)^bF_i$ lie in the ideal $(E',E'',E''')$ ($a=3,4$ and $b=3,4$). Hence $F_i=0$ wherever $E'\equiv0$
   and $r\ne0$, and on $\{x=y=0\}$ the certificate checks $F_i=0$ directly.
6. *Rigidity.* These are equations (1) of `68049543` (ACCEPTED), with periodic $w,x,y,m$ and constant $E>0$. Its
   periodic clause ("for any coefficients if the data including $m$ are periodic") gives $x=y=0$: $k$ is constant
   and $\tau=I_2$.
7. *Closure* (X166 §1). The Darboux vector $\tau T+kL$ is constant and $(c\cdot(\tau T+kL))'=\tau$, so $\tau=0$.
   Hence $I_2=0$ and $D\sigma=2(I_2-\tau)/k^2=0$. $\square$

**Agreement with X156's field data (the brief's check).** In the disk, $\Psi-\Psi_0=g\,j_2q^2/4+O(q^3)$ and
$A_0=g$. With $m=-\sigma$, X156's coordinates $(u,v)=(ka_1,b_1/k+mu)$ *are* the disk coordinates. So
$Q=\tfrac{gj_2}4(u^2+v^2)^2$, and $p_i=\tfrac3{A_0}(b_4,c_4,d_4,e_4)=(0,\tfrac{j_2}4,0,\tfrac{3j_2}4)$. This is what
the rows give. Likewise $g=2E^2-\lambda^2E/2$ and $C=\lambda-\gamma/2$ hold with $\gamma=-\beta_{1,v}$, and
$\alpha,\beta$ are the core values of $V^2\lambda/8$, $ZV\lambda/8$ written in jet data.

**Orders read** (`free0.txt`, `free0_b3fun.txt`):
- $c_{21}$ reads the axis through $k'',\tau'$ and $\beta_{1,u}$.
- $c_{20}$ reads $f_2,f_2'$, the axis, $b_{20}$, $I_2$, $\beta_{1,v}$.
- $c_{31},c_{32}$ read the axis through $(\log k)^{(5)},\tau^{(4)}$, $f_2$ through $f_2'''$, $b_2$, $I_2,I_4,j_2$,
  $\beta_1,\beta_2$. After eliminating $f_2$ they read $(\log k)^{(4)},\tau'''$ and $\sigma$. They do not read
  $b_3$ when $b_3$ is constant. If the cubic of $b$ is allowed to depend on $l$, $c_{31},c_{32}$
  read $Db_3$: QS through degree 3 is used.
- The P5 rows (shape degree 4), $\beta_3$, (R4) and (R5$_0$) are not used.

**Validation of the engine** (the rows above are my code, so this matters):
- [freen.py](freen.py) → [freen.txt](freen.txt) is the same engine with symbolic $n$ ($\omega=n+j_2q$) and pp free.
  It is polynomial in $n$.
- [xcheck_x162.py](xcheck_x162.py) → [xcheck_x162.txt](xcheck_x162.txt) maps it into X162's ring:
  $\sigma\to-x/n$, $(\log k)'\to p-x$, $\tau\to Y+I_2-n/K$, $\beta\to$ X162's particular $\beta$, $f_m\to$ X162's
  solved $f_m$. All nine terminal coefficients $c_i^{(m)}$, $m=2,3,4$, then **equal** those of X162's ACCEPTED
  `cartesian.py` (`b29712d1`), replayed from its own functions, with the axis free. That includes $c_1^{(m)}=0$.
- [n0_restrict.py](n0_restrict.py) → [n0_restrict.txt](n0_restrict.txt): the $n=0$ rows used above are exactly the
  $n=0$, pp $=0$ specialization.
- [vs_circle0.py](vs_circle0.py) → [vs_circle0.txt](vs_circle0.txt): on the circle they equal `circle0.py`'s for all
  nine coefficients.

Evidence level: **exact identities, and a proof that cites the ACCEPTED theorem `68049543`**. Internally checked;
CLAIM until a referee reads it.

## 3. Task 2: the circle fibre at $w_0=0$ in second engines

The claims of M278 §3.2 and how each is covered:

| claim | (a) own $n$-free engine | (b) ambient $\mathbb R^3$ | (c) Grad–Shafranov |
|---|---|---|---|
| induction: everything constant in the Frenet frame | **yes**, $m=2,3,4$, with $\beta$ and $f$ functions of $l$ | no (it assumes the axisymmetric form) | no |
| $I_2=0$, pp $=0$ | yes (pairing; radial degree 1) | yes (sufficiency) | yes, $\mathrm{pp}=0$ forced; $I=O(q^2)$ |
| pp2 $=0$, $\beta_1=0$ | yes | $\beta_1=0$ yes | pp2 $=0$ forced |
| $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$ | yes | yes ($B\cdot X_\theta=I_4q^2$ through degree 4) | at the round point: $I_4=j_2$ |
| $\beta_2$ solved | yes: $\beta_{2c}=-j_2k^2\sigma$, $\beta_{2d}=j_2(k^4\sigma^2-k^4+1)/(2k^2)$ | yes, same values | — |
| $\beta_3$ solved | yes (pivot matrix, det $9/625$) | no (needs $B_4$) | — |
| $f_2,f_3,f_4$ free constants | yes | yes (free in the test) | under the strict notion $f_2=0$ |

(a) [circle_fibre.py](circle_fibre.py) → [circle_fibre.txt](circle_fibre.txt). It uses my engine with $\beta_1,\beta_2,\beta_3$
and $f_2,f_3,f_4$ as functions of $l$, on $k$ constant and $\tau=0$; then $D\sigma=2I_2/k^2$ and periodicity give
$I_2=0$. The radial equation ([radial0.txt](radial0.txt)) makes $\beta$ constant and pp $=0$. Then:
- for each $m$, $c_0^{(m)}=\tfrac{mk}{m+1}Df_m+(\text{a constant})$, and $c_i^{(m)}$, $i\ge1$, contain neither $f_m$ nor
  $Df_m$. So $Df_m=0$ by induction;
- the nine constant equations then give exactly M278's values. Free: $k,\sigma,j_2$, $b$ through degree 4, and
  $f_2,f_3,f_4$.
This engine shares no code with `circle0.py` and is validated against X162 (§2). It agrees with `circle0.py` term by
term. Both parts are covered.

(b) [amb0.py](amb0.py) → [amb0.txt](amb0.txt). It takes **M278's own map** $X_1,\dots,X_4$ from `circle0.py`, with
M278's constants, and builds $B=(X_l+\omega X_\theta)/\det DX$ in $\mathbb R^3$ (a push-forward, so
divergence-free). It then tests the primary equations with Cartesian derivatives through $(DX)^{-1}$. Nothing of the
covector formalism, the pairings or the rows is used. Results:
- $\det DX=S$ and $|B|=b$ through degree 3;
- $B\cdot X_l=G$ through degree 3, and $B\cdot X_\theta=I=I_4q^2$ through degree 4;
- $\beta=B\cdot(uX_u+vX_v)/q$ gives $\beta_1=0$ and M278's $\beta_2$, with zero mean;
- $\operatorname{div}B=0$ and $(\operatorname{curl}B)\times B=\nabla p$ ($=O(5)$) through degree 2.
This is independent of the equations used by `circle0.py`. It checks sufficiency of the constants through shape
degree 3, for all $k,\sigma,j_2,b,f_m$. It does not reach $\beta_3$ or the degree-4 rows, which need $B_4$, i.e.
$X_5$.

(c) [gs0.py](gs0.py) → [gs0.txt](gs0.txt). This is for actual axisymmetric equilibria with $\iota(0)=0$, in the
toroidal-flux form $\iota^2\Delta^*\psi+\iota\iota'|\nabla\psi|^2=-(R^2p_\psi+FF_\psi)$, about $R_0=1$.
- Degrees 0–3 give pp $=$ pp2 $=0$ and $FF_\psi=O(q^2)$.
- Degree 4 is $\iota_1^2\psi_2(|\nabla\psi_2|^2-\mu\psi_2)=0$. With $\iota_1\ne0$ this forces $4M^2=\mu M$ for the
  Hessian $M$, so $\psi_2$ is **round**.
- Degree 5 gives $\psi_3=C\rho^2a$ with $C=\mathrm{pp4}/(2\iota_1^2)-1/16$: a Shafranov shift and no triangularity.
- The Boozer disk to second order is solved polynomially from $|z_d|^2=2\psi$ and
  $\det\partial(u_d,v_d)/\partial(a,c)=B_\varphi$. It gives $k=1$, $\sigma=0$, $b_{20}=1-C$, $b_{11}=0$,
  $b_{02}=1-3C$, $f_2=0$, and $I=j_2q^2$ ($\iota_1=2j_2$).
This confirms M278's constants at the round point, from physics alone. It also confirms the strict-fibre relations of
§4 below, including the value of pp4. It does not test the literal fibre off the round point, because actual fields
are strict.

**Verdict on M278 §3.2.** Every claim is reproduced. The induction is covered by (a). The constants are covered by
(a), and by (b) through shape degree 3 (all but $\beta_3$); (c) covers them at the round point. Evidence: exact. One
addition (§4): under the strict notion with $j_2\ne0$ the fibre is smaller.

## 4. The strict circle fibre at $w_0=0$ (new)

On the circle fibre (pp $=$ pp2 $=0$, $\beta_1=0$), [circle_fibre.txt](circle_fibre.txt) gives:
- **(R4)$_0$** is $j_2R\beta_2=0$. With M278's $\beta_{2c}=-j_2k^2\sigma$ and
  $\beta_{2d}=j_2(k^4\sigma^2-k^4+1)/(2k^2)$: if $j_2\ne0$, then $\sigma=0$ and $k^4=1$, so **$k=1$**.
- **(R5$_0$)$_0$** is $j_2R\beta_3=-2\,\mathrm{pp4}\,qu$. With the solved $\beta_3$ at $k=1$, $\sigma=0$ it gives
  $f_2=0$, $b_{11}=0$, $3b_{20}-b_{02}=2$, and $\mathrm{pp4}=-\tfrac{j_2}2\,c$ with $c=j_2(2b_{02}+10b_{20}-13)$.
- If $j_2=0$, both conditions hold automatically (take pp4 $=0$).

So, for strict jets at $w_0=0$: **$j_2=0$, or the leading cross-section is round ($k=1$, $\sigma=0$), with
$f_2=b_{11}=0$ and $3b_{20}-b_{02}=2$.** M278 Theorem 1(a) lists $k,\sigma$ as free at $w_0=0$. That is right for
literal jets and too large for strict ones. The jet is axisymmetric either way, so Theorem 1's classification is
unchanged.

GS (§3 (c)) gives the same relations for actual fields, with the Shafranov shift $C$ as the parameter:
$b_{20}=1-C$, $b_{02}=1-3C$, hence $3b_{20}-b_{02}=2$. Also $\mathrm{pp4}=j_2^2(1+16C)/2$, which equals the
strict-fibre value. In units with $b=1+u+\dots$ (so the linear strength gradient equals the curvature), "round" means
$k=1$. The physical statement: at zero axis transform with $\iota'(0)\ne0$, force balance at fourth order makes the
current density's leading part a flux function. That forces $\Delta(\psi_2^2)\propto\psi_2$, i.e. circular leading
flux surfaces.

## 5. What this says about the structure

- **X156's field-line moment calculus is the disk row hierarchy at $n=0$** (exact, §2). The energy equation is the
  degree-2 row $c_{21}$. The two moments are the degree-3 rows $c_{32}$ and $c_{31}$, once the free binormal term
  $f_2$ is eliminated by $c_{20}$. X156's mean subtractions $\alpha,\beta$, the constant $\gamma=W\lambda$ and the
  quartic $Q$ of $\Psi$ become explicit jet data: $\beta_1$, $\beta_2$, $b_2$, $I_4$ and $j_2$. So "the field proof
  uses finite-order inputs" is literally true, at third order.
- **At $n=0$ the rows separate by role.**
  - At $n\ne0$, $c_1^{(m)}$ solves $f_m$ (pivot $\propto n$), and $c_0^{(m)}$ and $c_{i\ge2}^{(m)}$ are the rows.
  - At $n=0$ the $f_m$ pivot moves to $c_0^{(m)}$ (it becomes $Df_m$), and $c_1^{(m)}$ becomes a genuine
    equation.
  - At $m=2$ that freed equation is the energy equation; at $m=3$ the freed $c_{31}$ is the second moment.
  This is the jet-level reason why zero transform is *more* rigid than generic transform at low order: P4 already
  decides, while $n\ne0$ needs P5 or P6 (X166 table).
- **Strict and literal differ at $n=0$ only inside axisymmetry.** (R4)$_0$, (R5$_0$)$_0$ do not touch Theorem A. On
  the circle fibre they impose roundness when $j_2\ne0$, as Grad–Shafranov does for actual fields. This is the same
  bookkeeping as M278 §5: a constant $\beta_2$ and $j_2$ meet in the radial equation at degree 4. At $n=0$ every
  $\beta_j$ is "transported", so the pair/shear coupling becomes a condition on the circle data.
- Heuristic: at $n=0$, (R4)$_0$ is the only obstruction that literal P5 misses on the circle fibre. GS shows that
  actual equilibria fill the strict fibre's $b_2$-slice (the parameter $C$). Whether every strict jet at $n=0$
  extends to a level-6 jet (M278 review, open question 3) is not tested.

## 6. What failed, scope, and caveats

- Nothing failed. The first match of $c_{31}$ against X156's second moment failed only because I had taken $g$ to
  be a polynomial constant. X156's $g=2E^2-\lambda^2E/2$ depends on $E$, which is constant only on solutions. With
  that, the identity is exact.
- **Scope of Theorem A.**
  - It is about jets in X162's disk conventions: unit axial strength, $b=1+u+O(2)$ (nonzero strength gradient),
    $k>0$ everywhere (a Frenet frame), and a closed axis of length $2\pi g$ with periodic data.
  - Embeddedness is not used.
  - QS of $b$ through degree 3 is used: with an $l$-dependent cubic, $c_{31},c_{32}$ change by $Db_3$ terms
    (`free0_b3fun.txt`).
  - The gauges $c_{03}$ and $\beta_{2m}$ are free and do not enter.
- **The X156 chart.** The identities in step 5 are verified on $\{r\ne0\}$ through X156's $h$-parametrization of
  $E'=0$, and directly on the interior of $\{r=0\}$. The extension to all of the circle is by continuity. A pure
  ideal-membership certificate ($c_{32}+M_1\in(E',E'',E''')$ without the chart) was not computed.
- **Independence.**
  - Engine (a) shares the *equations* with `circle0.py` and X162 (disk §§1, 3). It shares *no code* with
    `circle0.py`, and it is validated against X162's ACCEPTED code with the axis free.
  - Engines (b) and (c) are independent of the equations from the start. (b) checks sufficiency through shape
    degree 3; (c) is about actual fields only.
  - A referee should re-derive the X156 identification (§2, step 5). It is the decisive new step.
- The GS check (c) uses the leading Boozer angle: $B_\varphi=(\nabla\psi\times\nabla\theta_B)\cdot e_\varphi$
  up to the $\iota$-part, which is $O(\rho^3)$, and $F=1+O(\rho^6)$. These orders are argued in the script's
  docstring, not computed from a full Boozer transformation.

## 7. Unfinished runs, cluster

None. Every run finished. No cluster request was made: everything runs in seconds to five minutes on the
workstation.

## 8. Not pursued; what I would try next

1. **Referee item.** Re-derive §2 step 5 in a second engine: X156's moments from X87's recurrence, or from
   `cartesian.py` with symbolic $n$ and $n\to0$ after clearing denominators. Rerun `68049543`'s hypotheses check.
   About an hour.
2. **The graph.** Fact `365e972e` (item 5) can gain a jet form: "literal P4 at $w_0=0$ on a closed axis forces a
   circle". M278 Theorem 1's $w_0=0$ row then cites this. The note "w0=0 ⇒ circle stated for fields only" (M278 §6,
   review verdict 14, open question 2) is answered.
3. **Strict notion one order up** (M278 review, next step 5). At $n=0$, P6 adds $j_4$, (R6)$_0$ and (R7$_0$)$_0$. The
   same computation as §4 should give the next roundness/shift conditions, and GS predicts them (the $\psi_4$ shape).
4. **An ideal-membership certificate** for step 5, to remove the chart and continuity argument. It needs pseudo-division
   by $x$ and by $y$. Small.
5. **$n=0$ without QS of $b_3$.** If $b_3$ may depend on $l$, the rows gain $Db_3$ terms. This is the jet analogue of
   asking whether $E=o(r^2)$ suffices at $w_0=0$. Not needed for the problem; easy with `free0.py b3fun`.

## 9. Files

| file | what | level |
|---|---|---|
| [free0.py](free0.py) → [free0.txt](free0.txt), [free0_b3fun.txt](free0_b3fun.txt), [free0_betafun.txt](free0_betafun.txt) | $n=0$ free-axis rows $m=1..4$ (tables in `scratch/M294/`, sha256 below) | exact |
| [freen.py](freen.py) → [freen.txt](freen.txt) | the same with symbolic $n$, pp | exact |
| [xcheck_x162.py](xcheck_x162.py) → [xcheck_x162.txt](xcheck_x162.txt) | = X162 `cartesian.py` on all nine coefficients, free axis | exact |
| [n0_restrict.py](n0_restrict.py) → [n0_restrict.txt](n0_restrict.txt) | $n=0$ rows = specialization | exact |
| [theorem1.py](theorem1.py) → [theorem1.txt](theorem1.txt) | energy and two moments = rows (Theorem A) | exact identities + ACCEPTED `68049543` |
| [cert1.py](cert1.py) → [cert1.txt](cert1.txt) | the same two moment identities, without the chart (ideal membership) | exact |
| [vs_circle0.py](vs_circle0.py) → [vs_circle0.txt](vs_circle0.txt) | = `circle0.py` on the circle | exact |
| [radial0.py](radial0.py) → [radial0.txt](radial0.txt) | radial equation at $n=0$, degrees 1–5 | exact |
| [circle_fibre.py](circle_fibre.py) → [circle_fibre.txt](circle_fibre.txt) | Task 2 (a); strict fibre | exact |
| [amb0.py](amb0.py) → [amb0.txt](amb0.txt) | Task 2 (b), ambient $\mathbb R^3$ | exact (sympy) |
| [gs0.py](gs0.py) → [gs0.txt](gs0.txt) | Task 2 (c), Grad–Shafranov | exact (sympy), leading-order Boozer angle |
| [run_all.sh](run_all.sh) | reproduces all of the above (about 8 min) | |

Reproduce from the repository root: `bash swarm/M294/run_all.sh`. Row tables (regenerable, not in git), sha256:
`free0_rows.json` `b96643afa22c9b1103a792fab554d93f467439db0dbbc222bdc9447cf4bbb0a7`,
`free0_rows_b3fun.json` `1989a723e80f3361fabb1c4142c029416ba4592e28b89e49718b4a5ec3a37642`,
`free0_rows_betafun.json` `f19bda663a5747f86a3611d2eef743f0de57c1cd88d3d9109e97a881fa7136ca`,
`free0_rows_n.json` `69b17c969c1f78b2549a70b0b48bd9a8d43acdc7830046711ebaa12b6913474c`.
At 11:21–11:27 a full rerun of `run_all.sh` rewrote all four tables and all transcripts and exited with 0. It gave the
same four hashes, and every transcript was identical to the earlier one. `cert1` ran separately afterwards and is now in `run_all.sh`.

## 10. On the rules

- `rules/COMMON.md` asks for PID-based waiting. As M278 noted, commands moved to the background by the harness run
  in another process namespace. One of my runs (an early slow version of `gs0.py`) could only end at its time limit.
- `rules/LANE.md` says "write only in `swarm/<ID>/`", and `rules/COMMON.md` says regenerable data goes into `scratch/`.
  I put the regenerable row tables in `scratch/M294/` (not committed).
