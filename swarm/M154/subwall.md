# No D-regular prime with a sub-wall spin pole and varying centre, at every $h_F$

M154, 7 Dec 2026. **Evidence: ACCEPTED (exact)** by the lane's referee (`REVIEW.md` verdict 1, with an own
derivation from the statement's rows). When written it was CLAIM (exact over $\mathbb Q$, internally checked; the
three linear forms of Step 3 agree in two engines, see "Evidence"). Revised after the review: (P), the proof of
(F1), Remark 3.

## Statement

Notation of the brief: $\beta=-\delta/2\ne0$, $x=a+\delta t/2$, $\ell=-Dt/t=2(x-c-d)$, $z=2(c-d)-\beta t$, so that
$Dx=h_F-x^2+\beta tz$ (level two). Let $S\subset U$ be irreducible and $D$-invariant, of any dimension, with the rows
in $I(S)$, and let $\nu$ be a discrete valuation of a finite extension $F'$ of $\mathbb C(S)$, trivial on $\mathbb C$,
with ring $\mathcal O$, ideal $\mathfrak m$, residue field $\kappa$, such that

- (a) $\nu(t)>0$ and $\nu$ is $D$-regular: $D\mathcal O\subseteq\mathcal O$, $D\mathfrak m\subseteq\mathfrak m$
  (M152 Lemma 0(d): shift $\ge0$); $\partial$ is the residue derivation;
- (b) $x\in\mathcal O$ and its residue $X$ is transcendental over $\mathbb C$;
- (c) $\nu(z)<0<\nu(tz^2)$, i.e. $z$ has a pole of order $w\in(0,1)$ in units of $\sqrt{1/t}$.

**Theorem.** No such $\nu$ exists, at any value of the fourteen constants with $\delta\neq0$ ($h_F=0$ included).

This is the node "R, $h_F=0$, $0<w<1$" of X83 `tree.md` at varying $X$ (it was open), and at $h_F\ne0$ it replaces
the varying-centre half of X78 `logarithmic_unbounded.md`, "The sub-square-root interval" (Taylor flow and analytic
continuation to $X_*=\pm\sqrt{h_F}$). The nodes with constant residue $X$ (at $h_F=0$: $X=0$) are not covered: the
determinant below is $-2X^3/9$.

## The rows at such a prime

Adjoin $T=\sqrt t$ (M152 clause E: $\nu$ stays $D$-regular) and put $Z=Tz$, $B=Z^2=tz^2$, $P=Dz/z$. By (a),
$\ell$, $\ell_j:=D^j\ell$, $P$, $P_j:=D^jP$ lie in $\mathcal O$ ($\nu(Df)\ge\nu(f)$ for all $f$), and $DT=-\ell T/2$,
$DZ=Z(P-\ell/2)$. By (c), $0<\nu(B)<\nu(t)$.

The thirteen rows are $C_3$, $W_{11}$, $W_{30}=W_{12}+W_{21}$, $W_{31}=W_{21}-W_{12}$, $H_{3v}$ ($v=0..3$), $H_{4v}$
($v=0..4$) (polarized; raw rows of X64 and X73). The face engine (`swarm/X78/review/cont/wall/own_engine.py`, mode
`face`) rewrites each of them exactly, after division by a power of $T$, as
$$\rho=\sum_{a\ge0}T^a\rho_a,\qquad \rho_a\in\mathbb Q[\beta,h_F,\text{profiles}][x,\ell_j,Z_j],\quad Z_j=D^jZ,$$
with $Dx$ eliminated by level two. Three facts about the rows; Lemma 1 uses (P) and (F1) as hypotheses on them:

- **(P) polynomial layers.** The sum is finite and each $\rho_a$ is a polynomial in the $Z_j$, with no negative power
  of $Z$. Reason: a raw row is a polynomial in the Frenet variables, and these are Laurent polynomials in $T$ with
  coefficients polynomial in $x,\ell_j,Z_j$: $K=\bar K=1/T$, $u=\bar u=T$, $g,\bar g=(x\pm\beta T^2)/T$,
  $Q_0,\bar Q_0=\tfrac12(x-\ell/2)\pm\tfrac14(Z/T+\beta T^2)$, $Q_{j+1}=(D+2i\tau)Q_j$, $\bar Q_{j+1}=(D-2i\tau)\bar Q_j$,
  $i\tau=\tfrac12(\beta T^2-Z/T)$, with $DT=-\ell T/2$, $Dx=h_F-x^2+\beta TZ$, $D\ell_j=\ell_{j+1}$, $DZ_j=Z_{j+1}$.
- **(F1) parity.** In $\rho_a$ every monomial has $Z$-degree $\equiv a+\epsilon_\rho$ mod 2, at every layer $a$, with
  $\epsilon_\rho=0$ for the *even* rows $C_3,W_{31},H_{30},H_{32},H_{40},H_{42},H_{44}$ and $1$ for the *odd* rows.
  *Proof.* Every row is invariant up to a sign under $\iota:(T,Z_j)\mapsto(-T,-Z_j)$, which is $T\mapsto-T$ at fixed
  $x$, $\ell_j$ and $D^jz$ ($Z_j=D^j(Tz)$ is $T$ times a polynomial in the $\ell_i$ and $D^iz$). Indeed, in the
  dictionary of (P), $K,\bar K,u,\bar u,g,\bar g$ change sign under $\iota$, and $Q_j,\bar Q_j$ are invariant ($Q_0$,
  $i\tau$, $TZ$ are, and $D$ commutes with $\iota$). So a raw monomial is multiplied by $(-1)^e$, $e$ its degree in the
  six odd variables; and $e$ has one parity over all monomials of a raw row, the same for the raw rows that enter one
  polarized row (complete check over all monomials: `lane/parity_raw.py`, `lane/parity_raw.txt`). Applying $\iota$ to
  $\rho=\sum T^a\rho_a$ gives $\rho_a(-Z)=\pm(-1)^a\rho_a(Z)$ with one sign for the row. $\square$ Which rows are even
  is read from layer 0 (`lane/supports.txt`, $h_F=0$, and `lane/supports_h.txt`). The statement's chart rows have the
  same two properties: cleared of the denominators $c,d$ they are polynomials in $t=T^2$, $z=Z/T$ and the jets
  (`REVIEW.md` verdict 1; `lane/second/subwall_chart.txt`).
- **(F2) layer 0.** $Z_j=Z\cdot\Pi_j$ with $\Pi_j$ a polynomial in the $\ell_i$ and $P_i$. So for an even row
  $\rho_0=f_\rho(x,\ell_\bullet,P_\bullet,B)=f^0_\rho+Bf^1_\rho+B^2f^2_\rho+\dots$ (a polynomial in $B$), and for an odd row
  $\rho_0=Z\,g_\rho(x,\ell_\bullet,P_\bullet,B)$. The polynomials $f_\rho$, $g_\rho$ are the thirteen "wall faces" (for $H_{32},H_{42},H_{44}$,
  whose layer 0 has no spin-free part, the file holds $\rho_0/B$, $\rho_0/B$, $\rho_0/B^2$; they are not used below):
  `lane/faces_hsym.txt` ($h_F$ symbolic; at $h_F=0$ equal to `brief/faces_h0.txt`, at $h_F=1$ to X83's
  `brief/vwall_faces.txt`).

**Lemma 1 (precision).** Under (a)-(c):
- for an even row, $f_\rho(x,\ell_\bullet,P_\bullet,B)\equiv0$ modulo elements of valuation $>\nu(B)$; more precisely
  $\rho=f^0_\rho+Bf^1_\rho+r_\rho$ with $\nu(r_\rho)\ge\min(2\nu(B),\ \nu(t)+\nu(z))>\nu(B)$;
- for an odd row, $g_\rho(x,\ell_\bullet,P_\bullet,0)\in\mathfrak m$.

*Proof.* By (P) every $\rho_a$ is a polynomial in elements of $\mathcal O$ ($\nu(Z_j)\ge\nu(Z)>0$), and $\rho=0$.
Only layer 1 of the even rows needs (F1). Even row:
$T\rho_1$ has $Z$-degree $\ge1$ by (F1), so $\nu(T\rho_1)\ge\nu(T)+\nu(Z)=\nu(t)+\nu(z)>\nu(t)+2\nu(z)=\nu(B)$, because
$\nu(z)<0$; $\nu(T^a\rho_a)\ge\nu(t)>\nu(B)$ for $a\ge2$; the terms $B^kf^k_\rho$, $k\ge2$, have valuation $\ge2\nu(B)$.
Odd row: divide by $Z$. $T\rho_1/Z$ has valuation $\ge\nu(T)-\nu(Z)=-\nu(z)>0$, $T^a\rho_a/Z$ has valuation
$\ge2\nu(T)-\nu(Z)>0$ for $a\ge2$, and $g_\rho-g_\rho|_{B=0}\in B\mathcal O$. $\square$

## Step 1: the leading faces give $\bar\ell=2X$ and the trace

Write $L=\bar\ell$, $\bar P$ for the residue of $P$; the residues of $\ell_j$, $P_j$ are $\partial^jL$, $\partial^j\bar P$,
and $\partial X=h_F-X^2$ (level two; $\beta tz=\beta TZ\in\mathfrak m$). By Lemma 1 the residues satisfy
$g_\rho|_{B=0}=0$ (odd rows) and $f^0_\rho=0$ (even rows). From `lane/subwall_first_h.txt`:

- $g_{W_{30}}-\tfrac{35}4g_{W_{11}}$ at $B=0$ is $-(L-2X)(3L-4X)$ (the derivatives $\partial L,\partial\bar P$ cancel).
- At $L=4X/3$ the spin-free face of $W_{31}$ is $2X(3h_F-5X^2)/27\neq0$ ($X$ transcendental). So $L=2X$.
- At $L=2X$, $g_{W_{11}}|_{B=0}=0$ reads $\partial\bar P=\bar P(X-\bar P)$.

So $n:=\ell-2x\in\mathfrak m$ and $P_1-P(x-P)\in\mathfrak m$. Put $n_0=n$, $n_1=Dn\in\mathfrak m$.

## Step 2: the profile stratum

The spin-free faces $f^0_\rho(X,2X,2\partial X,\dots)$ of $C_3,H_{30},H_{40}$ are polynomials in $X$ with constant
coefficients, and vanish; $X$ is transcendental, so every coefficient vanishes:
$$\omega_F=4,\quad h_{FF}=5h_F,\quad \ell_{FG}=-2\omega_G,\quad h_F\omega_G=0,\quad
\ell_{FF}=-4-h_F\ell_{GG},\quad h_{FFF}=11h_F,$$
$$m_{FGG}=-4\ell_{GG},\quad m_{FFF}=8+3h_F\ell_{GG},\quad h_{FFFF}=6h_F,\quad
m_{FFG}=6\omega_G\ (h_F=0),\qquad m_{FFG}=m_{GGG}=0\ (h_F\ne0).$$
($\omega_G,\ell_{GG},m_{GGG}$ stay free at $h_F=0$; $\ell_{GG}$ at $h_F\ne0$.) On this stratum the polynomials
$f^0_\rho(x,2x,2(h_F-x^2))$, $\rho=C_3,H_{30},H_{40}$, are identically zero in $x$.

## Step 3: the first transverse order

For $\rho\in\{C_3,H_{30},H_{40}\}$ the face $f_\rho$ contains only $x,\ell,\ell_1,P,P_1,B$. Insert
$\ell=2x+n_0$, $\ell_1=D\ell=2(h_F-x^2)+n_1+2\beta tz$ and $P_1=P(x-P)+(\text{element of }\mathfrak m)$, and let
$\mu:=\min(\nu(n_0),\nu(n_1),\nu(B))$, so $0<\mu\le\nu(B)<\infty$. Modulo elements of valuation $>\mu$:
the zeroth-order part vanishes (Step 2); the term $2\beta tz$ has valuation $\nu(t)+\nu(z)>\nu(B)$; products of
two of $n_0,n_1,\beta tz$ have valuation $\ge2\mu$ or $>\nu(B)$; $B$ times an element of $\mathfrak m$, and the remainder of Lemma 1, have valuation $>\nu(B)\ge\mu$. What
is left is linear (`lane/subwall_first_h.txt`, both cases $h_F=0$ and $h_F\ne0$; $h=h_F$):
$$\begin{aligned}
C_3:&\quad \tfrac32x\,n_0+\tfrac12n_1+\tfrac14\,(h-4P^2-6Px)\,B\equiv0,\\
H_{30}:&\quad \tfrac{55}3x\,n_0+\tfrac{19}3n_1+\tfrac16\,(2x^2+23h-76P^2-98Px)\,B\equiv0,\\
H_{40}:&\quad \tfrac{785}{12}x\,n_0+\tfrac{93}4n_1+\tfrac1{24}\,(36x^2+383h-1116P^2-1258Px)\,B\equiv0.
\end{aligned}$$
The combination $\Lambda:=H_{40}-\tfrac{13}2H_{30}+\tfrac{215}6C_3$ is free of $n_0,n_1$, of $P$ and of $h_F$:
$$\Lambda\equiv-\tfrac23\,x^2B\pmod{\text{valuation}>\mu}.$$
The determinant of the three forms in $(n_0,n_1,B)$ is $-\tfrac29x^3$, a unit of $\mathcal O$, and all coefficients
lie in $\mathcal O$. By Cramer's rule $n_0,n_1,B$ all have valuation $>\mu$, against the definition of $\mu$.
(Directly: $\Lambda$ gives $\nu(B)>\mu$; then $C_3$ and $H_{30}$, whose $(n_0,n_1)$-block has determinant $x/3$, give
$\nu(n_0),\nu(n_1)>\mu$.) $\square$

## Remarks

1. **The same identity as the bounded-spin theorem.** With $Y=c-d$, $\Lambda$ is X78's
   $(H_{40}-\tfrac{93}2C_3)-\tfrac{13}2(H_{30}-\tfrac{38}3C_3)$, whose coefficient of $t$ is $-\tfrac83x^2Y^2$
   (`swarm/X78/regular_center.md`, "First transverse coefficient"; ACCEPTED as part of [a5f03b8f]). There $Y$ is
   bounded and the identity forces $\bar Y=0$. Here $Y\approx z/2$ has a pole, $tY^2\approx B/4$, and for $0<w<1$ the
   term $tY^2$ dominates every other term of the three rows, so the identity is a contradiction at once. The window
   is exactly $0<w<1$: at $w\le0$ the terms $\beta tz$ and $t\cdot(\text{profiles})$ are as large as $B$; at $w=1$,
   $B$ is a unit and $n$ is no longer small.
2. **What is used.** $D$-regularity (the residue derivation, $\ell_j,P_j\in\mathcal O$), $X$ transcendental (Steps 1,
   2), $\beta\ne0$ only to define $z$ (the three linear forms contain no $\beta$), $\nu(z)<0<\nu(tz^2)$ (Lemma 1).
   Not used: the dimension of $S$ or of $\kappa$, the ramification of $t$, $h_F\ne0$, the odd rows beyond their
   leading faces (so the $\beta$-terms of the odd rows, which sit at relative order $w$, never enter).
3. **Curves.** On a curve $X^2=h_F$ is constant and (b) fails. At $h_F\ne0$ the sub-wall orders are excluded already
   by the leading trace face: $\bar P=wL/2$ and $\partial=0$ give $\bar P(X-\bar P)=0$ with $L=2X$, and $X\ne0$, so
   $w\in\{0,1\}$ (M137 `a_proof.md`, family B). At $h_F=0$ a curve place of this kind has $X=L=0$, the trace face
   says nothing, and the place is closed by M137's separate $h_F=0$ branch (`b_proof.md`: $x,\ell\to0$).

## Evidence and reproduction

From the repository root (each under 1 min):

~~~sh
swarm/sw run M154 swarm/M154/lane/parity_raw.py        > swarm/M154/lane/parity_raw.txt   # (F1), all monomials
swarm/sw run M154 swarm/M154/lane/supports.py 6        > swarm/M154/lane/supports.txt     # layers 0-4 at h_F = 0
swarm/sw run M154 swarm/M154/lane/supports.py 6 h      > swarm/M154/lane/supports_h.txt   # layers 0-4, h_F terms
swarm/sw run M154 swarm/M154/lane/faces_hsym.py                                          # faces, h_F symbolic
swarm/sw run M154 swarm/M154/lane/subwall_first.py     > swarm/M154/lane/subwall_first.txt    # h_F = 0, engine 1
swarm/sw run M154 swarm/M154/lane/subwall_first_h.py   > swarm/M154/lane/subwall_first_h.txt  # every h_F, engine 1
swarm/sw run M154 swarm/M154/lane/subwall_engine2.py   > swarm/M154/lane/subwall_engine2.txt  # h_F = 0, engine 2
~~~

- **Engine 1:** the X78 continuation referee's `own_engine.py` (the engine of X83's ACCEPTED wall result and of the
  first test), faces with symbolic profiles; sympy for the expansion.
- **Engine 2:** X78's lane code `regular_transverse.py` (class `Normal`; raw rows through X75's `alt1_faces`), with
  $S=c+d=ts_0$ and the jets of $s$ free. It gives, at $h_F=0$,
  $C_3: -xs_0-s_1-6xYP-4P^2+\dots$, $H_{30}: -\tfrac{34}3xs_0-\tfrac{38}3s_1+\tfrac43x^2Y^2-\tfrac{196}3xYP-\tfrac{152}3P^2+\dots$
  (the dots are terms $Yb$), which are the forms above under $n=-2S$, $B=4tY^2$, $P_{\rm here}=P_{\rm there}/Y$; and the
  $Y^2$-part of the $t$-coefficient of $\Lambda$ is $-\tfrac83x^2Y^2$ at four values of $(\ell_{GG},m_{GGG})$ off X78's
  stratum (the extra terms are $x^kYb$, of valuation $\nu(t)+\nu(z)>\nu(B)$).
- Both engines share the raw rows (X64 `C3.txt`, X73 `res_L45.json`).
- **Engine 3, from the statement's chart rows** (`swarm/M146/attach/rows/`; `lane/second/chart_engine.py`,
  `lane/second/subwall_chart.py`, `.txt`; a fork of this lane): with $E_1=cd\,(r_2+s_2-2A)$ (the $A$-equation of the
  field), the row $R_0$ and $H_s=\sum_jT^{2j}R_{3+j}$, the forms $8E_1$, $\tfrac43R_0$, $H_s$ are the three linear
  forms of Step 3 at $h_F=0$, the stratum ideal is the same, and each single row $R_{3+j}$ gives
  $R_{3+j}+c_j(-13R_0+430E_1)\equiv-c_jX^2B$ with $c_j=\tfrac1{24},\tfrac16,\tfrac14,\tfrac16,\tfrac1{24}$. (F1) holds for
  these chart rows too. The chart rows and the raw rows are two reductions of the same source polynomials.
- Not done: a certificate in M152's format. Its congruence charts take one uniformizer with integer orders; this node
  has two independent small elements ($1/z$ and $tz^2$) with a real ratio of orders. A static (clause S) certificate
  does not express a rank statement modulo $\mu$.
