# M149 — result

**Status: (P) is not proved here by a new argument.** I did not find a proof that uses the periodicity.
What I have is

1. (§1, §2; exact) a reduction of the system (S): the four rows `R3_H04`, `R4_H13`, `R6_H31`, `R7_H40` are
   consequences of the other six and item 1, by four short polynomial identities (two syzygies and two
   Bianchi-type identities) that a script checks over $\mathbb Q$; and the exact way the level-5 constants enter
   the rows (components of the Taylor tensors of $\log w$ and $h$ in a moving null frame);
2. (§3; proved) elementary statements that show where periodicity, reality and $h_F<0$ enter: (K2) is the integral
   of a pointwise identity; $|q|$ and $\operatorname{Im}(\bar q_0q_1)$ are the speed and the curvature of a curve in
   the hyperbolic plane that stays bounded exactly because $h_F<0$ and the solution is periodic (Proposition 6b);
   and a rigidity statement for solutions that stay near a helix, conditional on a linear-algebra test at the helix
   (Proposition 8);
3. (§3, Proposition 9; exact elimination, roots and modes checked in floating point) a limit on what a proof can
   look like: there are six explicit real constant solutions with $h_F<0$ ($q=0$, reversible constants) at which the
   linearisation of the *full* system (S), item 1 and all ten rows, has a non-constant periodic solution; and
   (floating point) they lie on curves of such constant solutions with $q\ne0$, where the linear test of
   Proposition 8 fails. So (P) is not a first-order statement at the constant solutions: any proof must use the
   nonlinear terms there;
4. (§3, Proposition 10; proved) the second-order version of Proposition 8: near a helix with $q\ne0$ at which the
   linearisation has one periodic mode but the second-order equations are inconsistent, there is still no
   non-constant solution bounded on $\mathbb R$. Its hypotheses hold, in floating point and with margin, at three
   explicit helices A, B, C on the curves of item 3, and at 80 of 103 further points of these curves;
5. (§4; floating point, not proofs) observations on the linearisation at the helices, among them that at the six
   helices with $q=0$ the second-order equations are inconsistent as well.

None of this proves (P). What is proved about periodic solutions is local: Propositions 8 and 10 exclude
non-constant periodic (indeed bounded) solutions near a constant solution with $q\ne0$ under a first-order resp.
second-order algebraic test at that solution. The open step, and the first case I could not close with its exact
data, are stated in §6.

Check of everything exact below: `python3 check_identities.py` (from this directory, 5 s, exact `Fraction`
arithmetic, prints `all identity checks passed`).

Notation as in `BRIEF.md`: chart coordinates $(t,c,d,a,u,v,\eta)$, $b=a+\delta t$ ($=\bar a$ on real data),
$R_0,\dots,R_7$ the chart rows, $D$ the chart field.

---

## 1. Four exact identities on the chart (proved; script)

**Theorem 1.** In the Laurent polynomial ring of the chart, with all fourteen constants symbolic:

- (A1) $R_4-\dfrac4t R_3-t\,c\,R_1+\mu\,R_0=0$, with $\mu=cu-2cd-\tfrac16\delta\omega_G$.
- (A1′) $R_6-4t\,R_7+d\,R_2+\dfrac{\bar\mu}{t^{2}}R_0=0$, with $\bar\mu=dv-2cd+\tfrac16\delta\omega_G$.
- (A2) $D R_1+(a+4c)R_1+4tc\,R_2+\dfrac{24}{t^{2}}R_3-4R_5-\nu R_0=0$, with
  $\nu=\dfrac{10cu-2dv-16cd-2\delta\omega_G}{t}$.
- (A2′) $-t\,DR_2-(Dt)R_2-t(b+4d)R_2-4d\,R_1+24t^{2}R_7-4R_5-\bar\nu R_0=0$, with
  $\bar\nu=\dfrac{10dv-2cu-16cd+2\delta\omega_G}{t}$.

($R_1=$ `R1_W12`, $R_2=$ `R2_W21`, $R_3=$ `R3_H04`, $R_4=$ `R4_H13`, $R_5=$ `R5_H22`, $R_6=$ `R6_H31`, $R_7=$
`R7_H40`, $R_0=$ `R0_Xi`. (A1′), (A2′) are the images of (A1), (A2) under the involution $\iota$; the script checks
all four directly.)

*Proof.* Expansion of both sides, coefficient by coefficient over $\mathbb Q$: `check_identities.py`, items (A1),
(A1′), (A2), (A2′). $\square$

In the q-form, $q_1=cu$, so $\mu=q_1-2q_0\bar q_0-\tfrac16\delta\omega_G=q'-2q^2-\delta t\,q-\tfrac16\delta\omega_G$.

How I found them: in the q-form the top jets are `R1` $\sim-8t\bar q_0q_5$, `R3` $\sim\frac13t^3\bar q_0q_6$,
`R4` $\sim\frac43t^2\bar q_0q_6$, `R5` $\sim12t(\bar q_0^2q_5+q_0^2\bar q_5)$; matching top jets and the
coefficients of the five level-5 constants fixes the multipliers, and the remainder turned out to be a multiple of
$R_0$.

**Proposition 1b (how the level-5 constants enter; script, items (I2), (I7), (I8)).** Write $\ell_a=(1,a)$,
$\ell_b=(1,b)$, let $m$ be the symmetric trilinear form with $m(\ell_x,\ell_y,\ell_z)=
m_{FFF}+m_{FFG}(x+y+z)+m_{FGG}(xy+xz+yz)+m_{GGG}xyz$ (the third derivative of $\lambda=\log w$), and
$h^{(4)}$ the symmetric 4-linear form with components
$$(h_{FFFF},h_{FFFG},h_{FFGG},h_{FGGG},h_{GGGG})=(h_{FFFF},\ 3h_Fm_{FFG},\ m_{FFF}+2h_Fm_{FGG},\ 2m_{FFG}+h_Fm_{GGG},\ 3m_{FGG}).$$
Then, modulo terms free of the five level-5 constants,
$$R_1\equiv-\frac\delta t\,m(\ell_a,\ell_a,\ell_b),\qquad R_2\equiv-\frac\delta{t^2}\,m(\ell_a,\ell_b,\ell_b),\qquad
R_5\equiv-\frac1{4t^2}\,h^{(4)}(\ell_a,\ell_a,\ell_b,\ell_b),$$
$$R_4\equiv-\frac1{6t}\,h^{(4)}(\ell_a,\ell_a,\ell_a,\ell_b)-\frac{\delta d}3\,m(\ell_a,\ell_a,\ell_a),\qquad
R_3\equiv-\frac1{24}\,h^{(4)}(\ell_a,\ell_a,\ell_a,\ell_a)-\frac{Da}8\,m(\ell_a,\ell_a,\ell_b)
+\Bigl(\delta t\bigl(\tfrac c4-\tfrac d{12}-\tfrac a8\bigr)+\tfrac{Da}8\Bigr)m(\ell_a,\ell_a,\ell_a),$$
and $R_6,R_7$ are the images under $\iota$.

Interpretation (hand computation; the script checks only the displayed formulas): the components of $h^{(4)}$ are
the part of the fourth derivative of $h$ at the axis that contains level-5 constants when
$h_G=G\lambda_F+h\lambda_G$; this relation is $\operatorname{div}B=0$ in the coordinates $(F,G,\chi)$ of (K1), in which
$B=G\partial_F+h\partial_G+F\partial_\chi$ and the volume form is $dF\,dG\,d\chi/w$. So the level-5 rows are the
components of the Taylor tensors of $\lambda$ and $h$ in the moving null frame $(\ell_a,\ell_b)$, and along a solution
of item 1 the frame moves by
$$\ell_a'=\mathcal V\ell_a+(2q-a)\,\ell_a-2q\,\ell_b,\qquad \mathcal V=\begin{pmatrix}0&1\\h_F&0\end{pmatrix}$$
($\mathcal V$ is the linearised field-line flow in the $(F,G)$-plane; this is item 1). That is the mechanism behind
(A2): the $s$-derivative of the $(\ell_a,\ell_a,\ell_b)$ component of the third-order tensor is expressed by
fourth-order components. Exactly (script, item (I9)), the level-5 constants enter
$4R_5-\frac{24}{t^2}R_3$ only through
$-\frac\delta t\bigl[(\mathcal L_{\mathcal V}m)(\ell_a,\ell_a,\ell_b)+6c\,m(\ell_a,\ell_a,\ell_b)-2d\,m(\ell_a,\ell_a,\ell_a)\bigr]$,
where $(\mathcal L_{\mathcal V}m)(x,y,z)=m(\mathcal Vx,y,z)+m(x,\mathcal Vy,z)+m(x,y,\mathcal Vz)$.

## 2. Reduction of (S): the four rows with sixth-order jets are redundant (proved)

**Theorem 2.** Let $(t,q)$ be real-analytic on an interval $I$ (periodicity is not needed), $t>0$, $q\not\equiv0$,
and fix values of the fourteen constants. Then $(t,q)$ solves (S) on $I$ if and only if it solves

> (S′): item 1, `C3`, `W11`, `R0_Xi`, `R1_W12`, `R2_W21`, `R5_H22`.

So `R3_H04`, `R4_H13`, `R6_H31`, `R7_H40` can be dropped. On real data `R2_W21` is the complex conjugate of
`R1_W12` up to the factor $-t$, and `R0_Xi`, `R5_H22` are real, so beyond the flow $P'=D(P)$ the system consists
of **four real scalar constraints**: $\Xi_4=h_{FFF}$, the complex row $W_{12}$, and $H_{22}$.

*Proof.* Only "if" needs proof. Zeros of $q$ are isolated. On a subinterval where $q\ne0$ the brief's chart
form applies: item 1, `C3`, `W11` are equivalent to $P'=D(P)$ and the q-form rows equal the chart rows at $P(s)$.
Put $r_i(s)=R_i(P(s))$. Since $P'=D(P)$, $(DR_1)(P(s))=r_1'(s)$. By hypothesis $r_0=r_1=r_2=r_5\equiv0$, hence
$r_1'\equiv0$, $r_2'\equiv0$. (A2) gives $\frac{24}{t^2}r_3=0$, (A2′) gives $24t^2r_7=0$, then (A1) gives $r_4=0$
and (A1′) gives $r_6=0$. So the four rows vanish on a dense open subset of $I$; they are real-analytic in $s$, so
they vanish on $I$. $\square$

**Corollary 3.** (P) is equivalent to (P′): *every periodic solution of (S′) is constant.* (For $q\equiv0$, (K3)
uses only item 1, `C3`, `W11`, `R0_Xi` and gives $t$ constant.)

**Remarks (proved by the same identities).**
1. (A1) shows that $R_0$ is itself a consequence of the level-5 rows wherever $\mu\ne0$:
   $\mu R_0=-(R_4-\frac4tR_3-tcR_1)$. On real data $\bar\mu$ is the conjugate of $\mu$.
2. (A1), (A1′) are the two linear relations among the coefficient vectors of the five level-5 constants in
   $R_1,\dots,R_7$: at a chart point the seven rows are solvable for the five constants (when the rank is 5) iff
   $\mu R_0=\bar\mu R_0=0$. So pointwise the eight rows are **six** conditions, not eight.
3. Along a chart solution with $R_0=R_1=R_2\equiv0$, (A2), (A2′) give $R_5=\frac6{t^2}R_3=6t^2R_7$.
4. Why this is to be expected (heuristic, from the interpretation after Proposition 1b; not part of the proof): in
   the coordinates $(F,G,\chi)$, $\operatorname{div}B=0$ reads
   $\partial_G(H/W)=-\partial_F(G/W)-F\,\partial_\chi(1/W)$ for the functions $H=B\cdot\nabla G$ and $W$ of
   $(F,G,\chi)$. Once the $W$-rows hold up to some order, the defect $H-h(F,G)$ of that order does not depend on
   $G$: it is $\kappa(\chi)\,(F-1)^n$, and all its components in the frame $(\ell_a,\ell_b)$ are equal to $\kappa$,
   because $dF(\ell_a)=dF(\ell_b)=1$. So each level carries exactly one real $H$-condition: item 1 ($h_F$), `C3`
   ($h_{FF}$), $\Xi_4$ ($h_{FFF}$), and at level 5 one of $H_{04},\dots,H_{40}$ ($h_{FFFF}$); Theorem 2 is the
   level-5 instance, and (A2) is the transport of the $W_{12}$-defect. I therefore do not expect further
   redundancies among the rows of (S′).

**Consequence for counting (heuristic, generic ranks; not a theorem).** Take $\omega=1$ by scaling. Unknowns at a
point: $P$ (7 real) and 13 constants. The rows at the point use up $h_{FFF}$ and the five level-5 constants
(6 conditions, by Remark 2). Each further derivative along $D$ gives 4 new real conditions (by Theorem 2:
$D^k\Xi_4$, $D^{k+1}W_{12}$ (2 real), $D^kH_{22}$). So the jets of order $k$ of non-stationary solutions form,
generically, a family of dimension $14-4k$ (in addition to the 9-dimensional stationary family): 2 for $k=3$,
negative for $k=4$; with $t'=0$ imposed, 1 for $k=3$. This agrees with the statement in `BRIEF.md` that at a
critical point of $\kappa$ the conditions up to three derivatives leave both signs of $t''$ possible and that
nothing is decided below five derivatives. It also says that a proof at a generic point of a solution needs at
least four derivatives of the four constraints of (S′). A floating-point test supports the count at first order
(`python3 -u work/count_test.py 2`, 1 min): at a random real chart point with $R_0=0$ the seven level-5 rows are
consistent (relative residual $10^{-11}$) and $DR_1=0$; the Jacobian of $(DR_0,\operatorname{Re}DR_3,\operatorname{Im}DR_3,DR_5)$
in the 14 remaining parameters has rank 4; and after solving $DR_0=DR_3=0$, $DR_5\ne0$.

## 3. Where periodicity, reality and $h_F<0$ enter (proved, except where a status is given)

Propositions 4–7 are reformulations; none of them proves (P). They are what a periodicity argument has to close.
Propositions 8–10 are about solutions near a constant solution.

**Proposition 4 (reduction to $t'\equiv0$).** (P) holds iff every periodic solution has $t'\equiv0$; in proving
this one may assume $q\not\equiv0$. *Proof.* (K4), (K3), analyticity. $\square$ On a non-constant periodic
solution the set $\{q\ne0,\ t'\ne0\}$ is open and dense, and there $Da\cdot Db=|a'|^2\ge\omega^2t'^2>0$ (reality:
$a=x+i\omega t$, $x=\operatorname{Re}a$).

**Proposition 5 (level 2 as an eigenvalue problem).** Let $\kappa=t^{-1/2}$, $q=q_R+iq_I$, $\tau=\omega t-2q_I$.
Item 1 is equivalent to $x=2q_R+\kappa'/\kappa$ and
$$\mathcal L\kappa=-h_F\,\kappa,\qquad \mathcal L=-\partial_s^2+(\tau^2-4|q|^2)-2\,(q_R\partial_s+\partial_sq_R).$$
*Proof.* With $x=2q_R+\kappa'/\kappa$ and $\omega^2t^2-4\omega tq_I=\tau^2-4q_I^2$, the Riccati equation of (K2)
reads $\kappa''+4q_R\kappa'+2q_R'\kappa=(h_F+\tau^2-4|q|^2)\kappa$. $\square$
The operator $q_R\partial_s+\partial_sq_R$ is skew on $L^2(\mathbb R/L)$, so pairing with $\kappa$ gives
$$\oint\kappa^2\,(4|q|^2-\tau^2-h_F)\,ds=\oint\kappa'^2\,ds\ \ge0,\tag{K2}$$
with equality iff $\kappa$ is constant. Every constant solution has $4|q|^2-\tau^2=h_F$. Hence
**(P) $\iff$ on every periodic solution the $\kappa^2$-weighted mean of $4|q|^2-\tau^2$ is $\le h_F$.**
(Periodicity: the integration by parts. Reality: $\kappa'^2\ge0$.)
This is no information beyond item 1: pointwise, by the Riccati equation and $2q_R=x+t'/(2t)$,
$$\kappa^2\,(4|q|^2-\tau^2-h_F)=\kappa'^2-(x\kappa^2)',$$
so (K2) is the integral of an identity (script, item (I5)), and the criterion above is "$\oint\kappa'^2=0$". Level 2 alone puts no
condition on the closed curve $a(s)$ (Proposition 6): $q=(a'-V(a))/(4i\,\omega t)$.

**Proposition 6 (the curve $a(s)$ and a convexity inequality).** For $\omega>0$, $a=x+i\omega t$ is a closed
curve in the upper half-plane, item 1 is $a'=V(a)+4i\,\operatorname{Im}(a)\,q$ with $V(a)=h_F-a^2$, and any closed
real-analytic curve in the upper half-plane defines a solution of item 1 by this formula. $V$ has a zero in the
upper half-plane iff $h_F<0$ (at $a=i\sqrt{-h_F}$, where its flow is a hyperbolic rotation); this is the only place
where the sign of $h_F$ enters level 2. Put $N=(N_1,N_2,N_3)=\frac1t(1,\ x,\ |a|^2)$ (up to the factor 4, the
inverse metric $(|\nabla F|^2,\nabla F\!\cdot\!\nabla G,|\nabla G|^2)$ on the axis). Then $N_1N_3-N_2^2=\omega^2$
pointwise, and for a periodic real solution
$$\langle N_1\rangle\langle N_3\rangle-\langle N_2\rangle^2\ \ge\ \omega^2,$$
with equality iff $a$ is constant. *Proof.* $\langle N_1\rangle\langle N_3\rangle-\langle N_2\rangle^2
=\bigl[\langle\tfrac1t\rangle\langle\tfrac{x^2}t\rangle-\langle\tfrac xt\rangle^2\bigr]
+\omega^2\langle\tfrac1t\rangle\langle t\rangle$; both brackets are Cauchy–Schwarz ($t>0$), the second is $\ge1$
with equality iff $t$ is constant, and then the first vanishes iff $x$ is constant. $\square$
So **(P) $\iff$ equality holds** (with (K4)). The constants enter the rows through linear forms in $N$ and its
symmetric powers: exactly (script, items (I2), (I3)),
`W11` $=-\frac{2\delta}{t}\,\ell(a,b)+\dots$, `R1_W12` $=-\frac{\delta}{t}\,m(a,a,b)+\dots$,
`R2_W21` $=-\frac{\delta}{t^2}\,m(a,b,b)+\dots$ ($\ell$, $m$ the polarised quadratic and cubic forms of the
constants at the vectors $(1,a)$, $(1,b)$), and $t^2\,$`C3`$|_{q=0}=(4-\omega_F)ab-h_F\omega_G(a+b)+5h_F-h_{FF}$.
I did not find the linear relation among averages of $N$ that would force equality.

**Proposition 6b (the co-rotating shape curve: $|q|$ is a speed, $\operatorname{Im}(\bar q_0q_1)$ a curvature).**
Let $\omega>0$, give the upper half-plane the metric $|da|^2/(\operatorname{Im}a)^2$ and let $R_s$ be the flow of
$V(a)=h_F-a^2$ (real Möbius maps, hence isometries; for $h_F<0$ the rotations about $a^*=i\sqrt{-h_F}$). For a
solution of item 1 put $\tilde a(s)=R_{-s}(a(s))$. Then
(i) $\tilde a$ has hyperbolic speed $4|q|$;
(ii) where $q\ne0$, its geodesic curvature $k$ satisfies $4|q|\,k=\theta'+2\tau$ with $\theta=\arg q$, i.e.
$k=\operatorname{Im}(\bar q_0q_1)/(4|q_0|^3)$;
(iii) (script, item (I6)) `C3` is a second-order equation for the squared speed in which the curvature enters
linearly:
$$t\,C_3=8(|q|^2)''+\bigl(16(q+\bar q)+4x\bigr)(|q|^2)'+8\omega t\operatorname{Im}(\bar q_0q_1)
-8|q|^2(a\bar q+\bar aq)-4h_F|q|^2-\frac{q_1+\bar q_1+3x(q+\bar q)+2(q-\bar q)^2}{t}+\dots,$$
the dots being $-(10-2\omega_F)\delta(q-\bar q)+2\delta\omega_G(\bar aq-a\bar q)
+\bigl((4-\omega_F)|a|^2-2h_F\omega_Gx+5h_F-h_{FF}\bigr)/t$;
(iv) if $h_F<0$ and the solution is periodic with $q$ nowhere zero, then $|k|>1$ somewhere:
$|\theta'+2\tau|>4|q|$ somewhere.

*Proof.* (i) $\tilde a'=dR_{-s}\bigl(a'-V(a)\bigr)=dR_{-s}\bigl(4i\operatorname{Im}(a)\,q\bigr)$. (ii) Geodesic
curvature is invariant under isometries, so compute it at $s=s_0$ for $z(s)=R_{s_0-s}(a(s))$, which passes through
$a(s_0)$. For a curve with $z'=\operatorname{Im}(z)\,\zeta$ in the upper half-plane,
$k|\zeta|=(\arg\zeta)'+\operatorname{Re}(z')/\operatorname{Im}z$ (the connection form of the frame
$(y\partial_x,y\partial_y)$ is $dx/y$; the formula gives $0$ on vertical lines and on the unit semicircle and $1$ on
the horocycle $y=1$). Here $\zeta=4iq\,e^{i\beta}$ with $\beta(s)=\arg R_{s_0-s}'(a(s))$, $\beta(s_0)=0$,
$\beta'(s_0)=-\operatorname{Im}V'(a)=2\operatorname{Im}a=2\omega t$ (from $\partial_uR_u'=V'(R_u)R_u'$; the term
with $R''$ vanishes because $R_0=\mathrm{id}$). So $4|q|k=\theta'+2\omega t+\operatorname{Re}(4iq)=\theta'+2\tau$;
and $\operatorname{Im}(\bar q_0q_1)=|q|^2(\theta'+2\tau)$ because $q_1=q'+2i\tau q$. (iii) is (I6) with
$a\,q_0\bar q_1+b\,q_1\bar q_0=x(|q|^2)'+2\omega t\operatorname{Im}(\bar q_0q_1)$ on real data. (iv) $R_s$ fixes
$a^*$, so $r=\operatorname{dist}(\tilde a,a^*)=\operatorname{dist}(a,a^*)$ is bounded. In hyperbolic arclength
$\varsigma$ (which runs over $\mathbb R$ because $|q|$ is bounded below), $\operatorname{Hess}\cosh r=\cosh r\cdot g$
gives $\frac{d^2}{d\varsigma^2}\cosh r\ge\cosh r-|k|\sinh r$; if $|k|\le1$ everywhere this is $\ge e^{-r}\ge
e^{-r_{\max}}>0$ on $\mathbb R$, which is impossible for a bounded function. $\square$

Meaning (K1; hand computation, not needed for the proof): $a$ is the conformal class of the Euclidean metric of
the normal plane in the coordinates $(F,G)$ (the Frenet normal is the $F$-direction), $V$ generates the linearised
field-line flow in these coordinates, and $q$ is the strain of $B=\nabla\chi$ in the normal plane; $\tilde a$ is the
same conformal class in coordinates carried along by the field lines. (iv) is, I believe, the sign criterion
mentioned in `BRIEF.md`; it is the only place where $h_F<0$ is used with periodicity in this file, and it uses item
1 only. In this picture (S) is a system of ordinary differential equations for a curve in the hyperbolic plane:
`C3` gives its curvature in terms of its speed, `W11` is a second-order equation for the curvature, and the
remaining four real equations ($\Xi_4$, $W_{12}$, $H_{22}$) over-determine it.

**Proposition 7 (divergence of the chart field).** Exactly (script, item (I1)):
$\operatorname{div}D=D\log\bigl(t/(cd)^3\bigr)+\dfrac{c+d}{8tcd}$, i.e. with respect to the volume
$(cd)^3t^{-1}\,dt\,dc\,dd\,da\,du\,dv\,d\eta$ the divergence of $D$ is $\operatorname{Re}(1/q)/(4t)$ on real data.
(Not used further.)

**Proposition 8 (solutions that stay near a helix; proved, conditional on a linear test).** Fix real constants and
let $P^*$ be a real stationary point of $D$ in the chart at which the rows vanish (a constant solution with $q\ne0$).
Let $J=dD(P^*)$ and assume the *linear test*: for no real $\nu\ge0$ is there a complex vector $v\ne0$ with
$$Jv=i\nu\,v,\qquad dR_i(P^*)\,v=0\quad(i=0,1,2,5).$$
Then there is $\varepsilon>0$ such that every real solution of (S) on all of $\mathbb R$ with
$\sup_s|P(s)-P^*|<\varepsilon$, in particular every periodic one, is the constant solution $P^*$.

*Proof.* Solutions within a small $\varepsilon$ of $P^*$ have $q\ne0$, so they are orbits of $D$ on the chart with
$R_i(P(s))\equiv0$. Suppose there are solutions $P_n\not\equiv P^*$ with $\delta_n=\sup_s|P_n(s)-P^*|\to0$
($\delta_n>0$, since $P^*$ is itself an orbit). Shift $s$ so that $|P_n(0)-P^*|\ge\delta_n/2$ and put
$w_n=(P_n-P^*)/\delta_n$. Then $|w_n|\le1$, $|w_n(0)|\ge\frac12$, and $w_n'=Jw_n+O(\delta_n)$ uniformly, because
$D(P^*)=0$. By Arzelà–Ascoli a subsequence converges locally uniformly to a solution $w$ of $w'=Jw$ on $\mathbb R$
with $|w|\le1$ and $w\not\equiv0$. From $R_i(P_n(s))=0=R_i(P^*)$: $dR_i(P^*)\,w_n(s)=O(\delta_n)$, so
$dR_i(P^*)\,w\equiv0$. A solution of $w'=Jw$ bounded on $\mathbb R$ is a finite sum
$w=\sum_k\operatorname{Re}(e^{i\nu_ks}v_k)$ with distinct $\nu_k\ge0$ and $Jv_k=i\nu_kv_k$ (other eigenvalues and
Jordan blocks give unbounded terms); the functions $e^{\pm i\nu_ks}$ are linearly independent, so
$dR_i(P^*)v_k=0$ for every $k$, and some $v_k\ne0$. This contradicts the test. $\square$

Remarks. (a) Periodicity enters only as boundedness on $\mathbb R$; reality only in that $P_n$ is real; $h_F<0$
is not used. (b) The test holds trivially at hyperbolic helices. (c) Rows $3,4,6,7$ would add nothing to the test:
differentiating (A1)–(A2′) at $P^*$ in the direction of an eigenvector $v$, $Jv=\lambda v$, and using
$D(P^*)=0$, $R_i(P^*)=0$, gives with $g_i=dR_i(P^*)v$:
$(\lambda+a+4c)g_1+4tc\,g_2+\frac{24}{t^2}g_3-4g_5-\nu_{A2}\,g_0=0$, $g_4=\frac4tg_3+tc\,g_1-\mu g_0$, and their
images under $\iota$ (here $\nu_{A2}$ and $\mu$ are the multipliers $\nu,\mu$ of Theorem 1 at $P^*$, not the
frequency). (d) Counting (heuristic): on the family of real helices (7 parameters for $\omega=1$:
$t$, $q$, $\omega_F,\omega_G,\ell_{FG},\ell_{GG}$) failure of the test with $\nu>0$ is $1$ ($\operatorname{Re}\lambda=0$)
$+\,2$ ($g_0=0$) $+\,4$ ($g_1=g_2=g_5=0$, three complex equations, after eliminating the real two-parameter family
of level-5 constants admitted by the helix) $=7$ real conditions; a floating-point Jacobian at the two helices of §4
has rank 7. So for generic constants the test can fail at most at isolated helices, if the conditions are
independent. §4 reports a random search for such helices with $q\ne0$ (nothing found). (e) The test does fail,
however: at explicit helices with $q=0$ (outside the chart, not covered by Proposition 8), and on curves of
helices with $q\ne0$ through them, in the class of reversible constants, where the symmetry halves the number of
conditions:

**Proposition 9 (the quadrupole-free helix: the linearisation of the full system (S) can have periodic
solutions).** *Status: the reduction to five polynomial equations is exact (Singular, over $\mathbb Q(i)$); the
real roots are isolated by msolve; that the modes solve all ten linearised rows is verified in floating point, in
two independent ways. Commands at the end.*

Let $\omega=1$ ($\delta=-2i$). The constant pair $t=\mu>0$, $q=0$ solves item 1 iff $h_F=-\mu^2$ (then $a=i\mu$).
For *reversible* constants ($\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$) it solves the rows `C3`, `W11`, $R_0$, $R_1$,
$R_2$, $R_5$ iff (exact; the other four rows then vanish as well at the six points below, in floating point)
$$h_{FF}=-(1+\omega_F)\mu^2,\qquad \ell_{FF}=-\bigl(\omega_F^2+\ell_{GG}\mu^2-\tfrac12\mu^3-6\omega_F+12\bigr),\qquad
h_{FFF}=2\ell_{GG}\mu^4-\tfrac12\mu^5+(3\omega_F^2-31\omega_F+66)\mu^2,$$
$$m_{FFF}=2\omega_F^3-(4\mu^3+18)\omega_F^2+\tfrac12(51\mu^3+108)\omega_F+\mu^2\ell_{GG}-\mu^2m_{FGG}-\tfrac12(73\mu^3+96),$$
$$h_{FFFF}=36\mu^5\omega_F^2-296\mu^5\omega_F-\mu^4\omega_F\ell_{GG}+\tfrac{1205}{2}\mu^5+26\mu^4\ell_{GG}+3\mu^4m_{FGG}
-4\mu^2\omega_F^2+26\mu^2\omega_F-42\mu^2$$
(one relation each from `C3`, `W11`, $R_0$, $R_1$, $R_5$; $\mu,\omega_F,\ell_{GG},m_{FGG}$ stay free). Linearise (S) at this
solution: $t=\mu+\varepsilon\,\delta t$, $q=\varepsilon\,\delta q$. For a mode
$\delta q=Qe^{\lambda s}$, $\delta\bar q=\bar Q'e^{\lambda s}$ the definitions give
$\delta q_j=(\lambda+2i\mu)^jQe^{\lambda s}$, $\delta\bar q_j=(\lambda-2i\mu)^j\bar Q'e^{\lambda s}$, and item 1
gives $\delta a=Ae^{\lambda s}$, $\delta t=Te^{\lambda s}$ with
$$A=\frac{4i\mu\,Q}{\lambda+2i\mu},\qquad T=\frac{2\mu\,(Q+\bar Q'-A)}{\lambda-2i\mu}.$$
Every linearised row is then a linear form $c_Q(\lambda)Q+c_{\bar Q}(\lambda)\bar Q'$. For `C3` and
$\lambda=i\nu$ the form is, up to a factor,
$$\bigl[\tfrac{\nu^3}{\mu^2}+(4\omega_F-18)\tfrac{\nu^2}{\mu}-(4\omega_F-12)\nu-(8\omega_F-40)\mu\bigr]Q
+\bigl[\tfrac{\nu^3}{\mu^2}-(4\omega_F-18)\tfrac{\nu^2}{\mu}-(4\omega_F-12)\nu+(8\omega_F-40)\mu\bigr]\bar Q',$$
so $(Q,\bar Q')$ can be taken real, and then $T$ is purely imaginary; after a shift of $s$ by a quarter period
($Q,\bar Q'$ imaginary, $T$ real) the mode is invariant under the reversal $s\to-s$, $t\to t$, $q\to-\bar q$.
Taking $(Q,\bar Q')$ from
`C3`, with $\nu$ real, $\nu\ne0$, $\nu^2\ne4\mu^2$, the vanishing of `W11`, $R_0$, $R_1$, $R_2$, $R_5$
on the mode is equivalent (exactly; `lin6.sing`, `lin10.sing`) to five real polynomial equations
$F_1=\dots=F_5=0$ in $(N=\nu^2,\mu,\omega_F,\ell_{GG},m_{FGG})$ (`W11`: one; $R_0$: one, its part odd in $\nu$ is a
multiple of the `W11` equation; $R_1$: two; $R_2$: the same two, by the symmetry $\nu\to-\nu$; $R_5$: one). The
first is the characteristic equation of (item 1, `C3`, `W11`):
$$N^2-(48\omega_F^2-392\omega_F+790)\mu^2N+\mu^3\bigl[(112\omega_F^2-992\omega_F+2120)\mu-32(\omega_F-4)\ell_{GG}\bigr]=0.$$
The system, with $\mu N(N-4\mu^2)\ne0$, is zero-dimensional of degree 114 (msolve) and has 14 real solutions; six
of them have $\mu>0$ and $N>0$:

| | $\mu$ | $\nu$ | $\omega_F$ | $\ell_{GG}$ | $m_{FGG}$ | $h_F=-\mu^2$ |
|---|---|---|---|---|---|---|
| 1 | 0.091861968 | 0.081382773 | 3.951649945 | 2.554438560 | −10.101390312 | −0.008439 |
| 2 | 0.534945774 | 0.824971253 | 4.757353402 | −1.900365785 | 6.228353490 | −0.286167 |
| 3 | 0.548186126 | 0.644421439 | 4.456516819 | −2.609199609 | 9.962062554 | −0.300508 |
| 4 | 0.664700818 | 0.185656443 | 4.609496879 | −2.492289477 | 11.049393198 | −0.441827 |
| 5 | 0.673524747 | 5.482767355 | 6.019310001 | −69.197213599 | −825.058713917 | −0.453636 |
| 6 | 1.545875085 | 3.532767289 | 4.256734668 | 0.082648980 | −23.570410672 | −2.389730 |

(the other constants by the five relations above; e.g. for no. 6: $\ell_{FF}=-2.929779$, $h_{FF}=-12.562175$,
$h_{FFF}=-31.189556$, $m_{FFF}=64.896671$, $h_{FFFF}=-448.385380$). At each of these six real constant solutions
with $h_F<0$:

- all ten rows vanish at the helix (those of level 5 to $10^{-11}$ in floating point), and all ten linearised rows
  vanish on the mode $(Q,\bar Q')\ne0$ to relative accuracy $10^{-13}$ (`work/q0/check_modes.py`);
- independently of all linearisation formulas: the real periodic pair
  $t=\mu+2\varepsilon\operatorname{Re}(Te^{i\nu s})$, $q=\varepsilon\,(Qe^{i\nu s}+\overline{\bar Q'e^{i\nu s}})$,
  inserted into the definitions of `BRIEF.md` ($a$, $\sigma$, $q_j$ by spectral differentiation), leaves in item 1
  and in each of the ten q-form rows a residual that is quadratic in $\varepsilon$: the ratio of the residuals at
  $\varepsilon=2\cdot10^{-3}$ and $10^{-3}$ lies between 4.00 and 4.25 for all eleven equations at all six helices
  (`work/q0/eps_test.py`).

So *at these six helices the linearisation of the full system (S), item 1 and all ten rows, has a non-constant
real solution of period $2\pi/\nu$.* Consequences: (P) cannot be proved by any argument that only uses the
linearisation of (S) at the constant solutions (infinitesimal rigidity fails, for real data with $h_F<0$); a
proof has to use the nonlinear terms at least near these six helices. This is consistent with (P): at second order
the equations are inconsistent there (floating point, §4).

**Lemma 9a (reversal; exact, script item (I10)).** If $(t(s),q(s))$ is a real solution of (S) for the constants
$c$, then $(t(-s),\,-\bar q(-s))$ is a real solution for the constants $c'$ obtained from $c$ by changing the signs
of $\omega_G,\ell_{FG},m_{FFG},m_{GGG}$. In particular, for reversible constants the reversal
$s\to-s$, $q\to-\bar q$ is a symmetry of (S); it fixes exactly the constant solutions with $q$ imaginary, and at
these the spectrum of the linearisation is symmetric under $\lambda\to-\lambda$.
*Proof.* Give the weights (mod 2) $1$ to $a,\delta,\omega_G,\ell_{FG},m_{FFG},m_{GGG}$, $j+1$ to $q_j,\bar q_j$ and
$0$ to $t$ and the other constants. Every monomial of a q-form row has the same weight as the others of that row
(script; `C3`, $R_0$, $R_3,\dots,R_7$ even, `W11`, $R_1$, $R_2$ odd), so the substitution
$\Theta$: $a\to-a$, $\delta\to-\delta$, $q_j\to(-1)^{j+1}q_j$, $\bar q_j\to(-1)^{j+1}\bar q_j$, sign change of the
four constants, multiplies each row by $\pm1$. $\Theta$ is induced by $s\to-s$, $q\to-q$, $\bar q\to-\bar q$,
$\delta\to-\delta$ on complexified solutions: then $\sigma\to-\sigma$, hence $q_{j+1}=q_j'-\sigma q_j\to
(-1)^{j}q_{j+1}$ by induction, $a=q+\bar q-\delta t/2-t'/(2t)\to-a$, and item 1 is invariant. The rows have rational
coefficients, so the complex conjugate of a real solution is the complexified solution $(t,\bar q,q)$ of the system
with $-\delta$ (its $a$ is $b$, its $\sigma$ is $-\sigma$). Applying $\Theta$ to it gives $(t(-s),-\bar q(-s))$ with
$\delta$ and $c'$. $\square$

**Continuation to helices with $q\ne0$ (floating point).** The six points are not isolated exceptions outside the
chart: each lies on a curve of constant solutions with $q=iq_I\ne0$ (reversible constants; these are the constant
solutions fixed by the reversal of Lemma 9a) at which the linearised system (S) again has a periodic solution, i.e. at
which the linear test of Proposition 8 fails. In this class the condition is: the $11\times3$ matrix $M$ of the
linearised equations (item 1 and the ten rows) on a mode with amplitudes $(T,Q,\bar Q')$ and frequency $\nu$ has a
kernel; by the count of remark (d), adapted to the symmetry, these are five real conditions on
$(t,\omega_F,\ell_{GG},m_{FGG},\nu)$ for each $q_I$. `work/q0/branch3.py` builds $M$ analytically from the
definitions and the partial derivatives of the q-form rows, reproduces Proposition 9 at $q_I=0$
($\sigma_{\min}(M)/\sigma_{\max}(M)\approx10^{-13}$), and follows the solution in $q_I$ from each of the six
helices in both directions, with $\sigma_{\min}/\sigma_{\max}\le3\cdot10^{-13}$ and $\sigma_2/\sigma_{\max}\ge0.01$
at every accepted point with $\nu>0$, $h_F<0$ (between 9 and 27 such points on each of the twelve branches,
reaching $|q_I|$ between $0.008$ and $0.6$; the runs stop at turning points in $q_I$, where $\nu\to0$ or
$h_F\to0$ — points with $\nu=0$ that the solver returns beyond are not modes and are discarded —, at $|q_I|=0.6$,
or at their time limit; logs `work/q0/branch3_*.log`, summary `python3 work/q0/branch_stats.py`). Three points on
these curves ($\omega=1$, $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$):

| | A (from helix 2) | B (from helix 5) | C (from helix 3) |
|---|---|---|---|
| $q$ | $0.085\,i$ | $0.1\,i$ | $-0.2\,i$ |
| $t$ | 0.6003041756328 | 0.7133480252 | 0.5057917448224 |
| $\nu$ | 0.9825853313887 | 5.199136699 | 0.6958439412274 |
| $\omega_F$ | 4.5736786726190 | 10.65519242 | 5.3367598771701 |
| $\ell_{GG}$ | −1.5340733071299 | −257.2581133 | −8.6745521599196 |
| $m_{FGG}$ | 5.5995042422511 | 107.1625005 | 26.5480476238729 |
| $h_F$ | −0.1562616836 | −0.2235261950 | −0.6604586850 |
| $h_{FF}$ | −0.9408703502 | −0.9515604357 | −4.0869343847 |
| $\ell_{FF}$ | −5.0548011205 | 70.8811957902 | −5.1745732540 |
| $h_{FFF}$ | −2.7161507126 | 34.2395234469 | −13.4765863319 |
| $m_{FFF}$ | 11.8162906754 | 779.3632377748 | 8.1695883545 |
| $h_{FFFF}$ | −2.9783084484 | 2875.0452735874 | −19.9421328567 |
| eigenvalues of $dD$ | $0,\ \pm0.398087i,\ \pm0.982585i,\ \pm3.063747i$ | $0,\ \pm5.199137i,\ \pm6.618185i,\ \pm7.528161i$ | $0,\ \pm3.054583,\ \pm0.695844i,\ \pm2.044568i$ |

(Digits as far as two refinements from different starting values agree.)

Independent check in the chart (`python3 work/q0/verify_branch.py 0.085 0.6003 4.5737 -1.5341 5.5995 0.9826`,
`... 0.1 0.7133 10.655 -257.26 107.16 5.1991`, `... -0.2 0.5058 5.3368 -8.6746 26.548 0.6958`, 20 s each; the
script refines the rounded input, then uses the chart rows and the chart field of `rows/`, and repeats the
$\varepsilon$-test): the eight chart rows vanish at the helix; $dD$ has the eigenvalue $i\nu$ (real part
$10^{-15}$); on its eigenvector $v$, $|dR_i\,v|/\sum_j|v_j\partial_jR_i|$ is $\le2\cdot10^{-11}$ (A),
$\le6\cdot10^{-13}$ (B), $\le2\cdot10^{-13}$ (C) for all
$i=0,\dots,7$, against $0.006$–$1$ on the other eigenvectors; and the residuals of item 1 and the ten q-form rows
on the perturbed helix are quadratic in the amplitude (ratio 4.0). So **the linear test of Proposition 8 does fail
at helices inside the chart, with $h_F<0$**, along curves in the reversible class. Proposition 10 below is made for
these.

Not analysed: constants that are not reversible (there a count gives two more conditions than unknowns at $q=0$,
and as many conditions as parameters at $q\ne0$, so isolated failures are to be expected), the excluded cases
$\nu=0$, $\nu^2=4\mu^2$, and the case that the `C3` form vanishes identically.

Commands: `Singular -q < work/q0/lin3.sing` (rows and their linear forms at the helix),
`Singular -q < work/q0/lin6.sing` (the five equations), `Singular -q < work/q0/lin10.sing` (the parts of the
minors not used in the five equations vanish identically), `Singular -q < work/q0/lin8.sing`,
`msolve -f work/q0/lin8.ms -o work/q0/lin8.real -p 96` (real roots; seconds), `python3 work/q0/check_modes.py`,
`python3 work/q0/eps_test.py` (40 s); continuation: `python3 -u work/q0/branch3.py K SIGN QMAX` (K = 1..6,
SIGN = ±1; e.g. `6 -1 0.03`, about 2 min).

**Proposition 10 (solutions that stay near a helix at which the linear test fails; proved, conditional on a
second-order test).** Let $P^*$, $J=dD(P^*)$ be as in Proposition 8, let $\rho_1,\dots,\rho_m$ be the real and
imaginary parts of $R_0,R_1,R_2,R_5$ (real-analytic near $P^*$, zero at $P^*$), and write $D''$, $\rho_j''$ for the
second derivatives at $P^*$. Assume

- (H1) there is $\nu>0$ such that $i\nu$ is a simple eigenvalue of $J$ whose eigenvector $v$ satisfies
  $d\rho_j\,v=0$ for all $j$, and no eigenvector of $J$ for an eigenvalue on the imaginary axis ($0$ included),
  other than the multiples of $v$ and $\bar v$, is annihilated by all $d\rho_j$;
- (H2) for $w(s)=\operatorname{Re}(e^{i\nu s}v)$ there is no $C^1$ function $y:\mathbb R\to\mathbb R^7$ with
  $$y'=Jy+\tfrac12D''(w,w),\qquad d\rho_j\,y+\tfrac12\rho_j''(w,w)\equiv0\quad(j=1,\dots,m).$$

Then there is $\varepsilon>0$ such that every real solution of (S) on all of $\mathbb R$ with
$\sup_s|P(s)-P^*|<\varepsilon$, in particular every periodic one, is the constant solution $P^*$.

(H2) holds in particular if $2i\nu$ is not an eigenvalue of $J$ and, with $Y=(2i\nu-J)^{-1}\tfrac14D''(v,v)$,
$d\rho_j\,Y+\tfrac14\rho_j''(v,v)\ne0$ for some $j$ (all forms extended complex-linearly). (Reason: $\tfrac12D''(w,w)=\operatorname{Re}(\tfrac14e^{2i\nu
s}D''(v,v))+\tfrac14D''(v,\bar v)$; every solution $y$ of the linear equation is an exponential polynomial whose
$e^{2i\nu s}$-part is $\tfrac12Ye^{2i\nu s}$, because $2i\nu$ is not an exponent of the homogeneous equation; the
$e^{2i\nu s}$-part of the constraint is then $\tfrac12(d\rho_jY+\tfrac14\rho_j''(v,v))$, and exponentials with
different exponents are independent.)

*Proof.* Suppose there are solutions $P_n\not\equiv P^*$ with $\delta_n=\sup|P_n-P^*|\to0$, and put
$w_n=(P_n-P^*)/\delta_n$, so $\sup|w_n|=1$. By Taylor's formula at $P^*$ ($D(P^*)=0$, $\rho_j(P^*)=0$), uniformly
on $\mathbb R$,
$$w_n'=Jw_n+\tfrac12\delta_nD''(w_n,w_n)+O(\delta_n^2),\qquad
d\rho_j\,w_n+\tfrac12\delta_n\rho_j''(w_n,w_n)=O(\delta_n^2).\tag{$*$}$$
Split $\mathbb R^7=E_h\oplus K\oplus E'$ into $J$-invariant subspaces: $E_h$ for the eigenvalues off the imaginary
axis, $K=\operatorname{span}(\operatorname{Re}v,\operatorname{Im}v)$, $E'$ for the remaining eigenvalues on the
imaginary axis ($i\nu$ is simple). *Step 1.* The $E_h$-component of $w_n$ is a solution, bounded on $\mathbb R$, of
a hyperbolic linear equation with a forcing of size $O(\delta_n)$, so it is $O(\delta_n)$ uniformly (variation of
constants from $\mp\infty$). *Step 2.* Let $e_n$ be the $E'$-component. Since $d\rho_j$ vanishes on $K$, ($*$) and
step 1 give $|d\rho_j\,e_n(s)|\le C\delta_n$ for all $s$, and $e_n(s_0+\sigma)=e^{J\sigma}e_n(s_0)+O(\delta_n)$ for
$0\le\sigma\le1$. The linear map $\Phi:E'\to C([0,1])^m$, $x\mapsto(\sigma\mapsto d\rho_j\,e^{J\sigma}x)_j$, is
injective: if $\Phi x=0$ then, by analyticity in $\sigma$, the $J$-invariant subspace spanned by the $e^{J\sigma}x$
lies in all $\ker d\rho_j$; if it were non-zero its complexification would contain an eigenvector of $J$, with
eigenvalue on the imaginary axis and not a multiple of $v$ or $\bar v$, contradicting (H1). $E'$ is
finite-dimensional, so $|x|\le C\|\Phi x\|$ and $|e_n(s_0)|\le C\delta_n$ for every $s_0$. *Step 3.* Hence
$w_n(s)=\operatorname{Re}(\zeta_n(s)v)+O(\delta_n)$ uniformly, with complex functions $\zeta_n$, bounded,
$\zeta_n'=i\nu\zeta_n+O(\delta_n)$, and $\sup|\zeta_n|\ge c_0>0$ because $\sup|w_n|=1$. Choose $s_n$ with
$|\zeta_n(s_n)|\ge c_0/2$ and put
$$y_n(s)=\frac{w_n(s_n+s)-\operatorname{Re}\bigl(\zeta_n(s_n)e^{i\nu s}v\bigr)}{\delta_n}.$$
From $\zeta_n(s_n+s)=e^{i\nu s}\zeta_n(s_n)+O(\delta_n|s|)$: $|y_n(s)|\le C(1+|s|)$. Subtracting from ($*$) the
identities $\operatorname{Re}(\zeta e^{i\nu s}v)'=J\operatorname{Re}(\zeta e^{i\nu s}v)$ and
$d\rho_j\operatorname{Re}(\zeta e^{i\nu s}v)=0$ and dividing by $\delta_n$:
$$y_n'=Jy_n+\tfrac12D''(w_n,w_n)+O(\delta_n),\qquad d\rho_j\,y_n+\tfrac12\rho_j''(w_n,w_n)=O(\delta_n)$$
($w_n$ at $s_n+s$). *Step 4.* Along a subsequence $\zeta_n(s_n)\to\zeta\ne0$; then
$w_n(s_n+\cdot)\to\tilde w=\operatorname{Re}(\zeta e^{i\nu s}v)$ locally uniformly, the $y_n$ are bounded and
equicontinuous on compact sets, and a further subsequence converges locally uniformly, with its derivatives, to a
$C^1$ function $y$ with $y'=Jy+\frac12D''(\tilde w,\tilde w)$, $d\rho_jy+\frac12\rho_j''(\tilde w,\tilde w)=0$. With
$\zeta=|\zeta|e^{i\varphi}$, $\tilde w(s)=|\zeta|\,w(s+\varphi/\nu)$, so $y(s-\varphi/\nu)/|\zeta|^2$ contradicts
(H2). $\square$

Remarks. (a) As in Proposition 8, periodicity enters only as boundedness on $\mathbb R$, reality in that the
solutions are real, and $h_F<0$ is not used. (b) At the three helices A, B, C of the table above the hypotheses
hold in floating point, with margin (`work/q0/verify_branch.py`, part (d)): the eigenvalues of $dD$ are simple
(smallest distance $0.40$, $0.91$, $0.70$); on the eigenvectors other than $v,\bar v$ the quantity
$\max_{i\in\{0,1,2,5\}}|dR_iv'|/\sum_j|v'_j\partial_jR_i|$ is between $0.26$ and $1$; $2i\nu$ has distance $0.98$,
$2.9$, $0.65$ from the spectrum; and
$|dR_iY+\frac14R_i''(v,v)|/(|dR_iY|+|\frac14R_i''(v,v)|)$ for $i=0,1,2,5$ is $0.91,\ 1.0,\ 0.46,\ 1.0$ (A),
$0.50,\ 0.74,\ 0.27,\ 0.43$ (B), $0.096,\ 0.31,\ 0.88,\ 0.17$ (C). So, up to the certification of these
floating-point numbers, **(P) holds for all periodic solutions that stay near the helices A, B, C, although the
linearisation of (S) there has periodic solutions**; the periodicity (boundedness) is used through the second-order
terms. A scan of all 103 computed points of the twelve curves with $|q_I|\ge0.02$, $\nu>0$, $h_F<0$
(`python3 -u work/q0/scan_branch.py`, 4 min, output `work/q0/scan_branch.log`): at every point the linear test
fails in the chart (the quantity of Proposition 9 is $\le5\cdot10^{-9}$); at 80 of them the four margins above are
$\ge0.058$ (distance of $i\nu$ from the other eigenvalues), $\ge0.020$ (other centre eigenvectors), $\ge0.058$
(distance of $2i\nu$ from the spectrum), $\ge0.066$ (second harmonic), so Proposition 10 applies there in the same
sense; at the other 23 one margin is smaller (mostly the one for the other centre eigenvectors, between $0.001$ and
$0.02$; these points lie on the curve from helix 1, where all quantities are small, near the ends of curves where
$\nu\to0$, and near eigenvalue crossings), and I make no claim there. (c) Proposition 10 does not apply at $q=0$ (no chart; the system is singular there). (d) In terms of the holomorphic chart rows: on real points $R_0$, $R_5$ are real and $R_2$ is the conjugate of
$R_1$ up to the factor $-t$, so the complex span of the $d\rho_j$ is that of $dR_0,dR_1,dR_2,dR_5$, and the
condition after (H2) reads $dR_iY+\frac14R_i''(v,v)\ne0$ for some $i\in\{0,1,2,5\}$ (the factor $-t$ does not
matter because $R_2(P^*)=0$ and $dR_2v=0$). (e) Propositions 8 and 10 together leave open, among the solutions near
a helix with $q\ne0$: helices at which the linear test fails in a more degenerate way than (H1) allows (several
modes, a multiple eigenvalue $i\nu$, or a mode with $\nu=0$, e.g. a helix lying on a curve of helices for the same
constants), and helices at which the second-order test fails too. The same argument can be carried to several
modes and to higher order.

## 4. Numerical observations (floating point; not proofs)

Scripts in `work/` (numpy; they evaluate the chart rows in double precision).

- **Helices are not always hyperbolic.** On the family of real stationary solutions the Jacobian of $D$ has 3 or
  4 eigenvalues with negative real part depending on the point, and there are helices with $h_F<0$ at which a
  complex pair is purely imaginary (`python3 -u work/hopf.py 1 14`).
- **At level 4 the linearisation at a helix does not obstruct.** There are helices with $h_F<0$, a centre pair
  $\pm i\nu$, and $d\Xi_4=0$ on the centre plane, so the linearisation of (item 1, `C3`, `W11`, `R0_Xi`) there has
  non-constant periodic solutions. Example (`python3 -u work/hopf2.py 1`, about 90 s; $\omega=1$):
  $t=1.58683535$, $q=-0.88757827-0.26515677\,i$, $\omega_F=1.51900676$, $\omega_G=-4.40231981$,
  $\ell_{FG}=-0.15461735$, $\ell_{GG}=-0.06914567$; then $\tau=2.117149$, $h_F=-1.049906$, $h_{FF}=-25.458899$,
  $\ell_{FF}=-45.674745$, $h_{FFF}=734.585721$; eigenvalues of $dD$: $-8.2284$, $-0.1910\pm1.2931i$,
  $\pm1.926966\,i$, $1.4226$, $7.0248$; $|d\Xi_4\cdot v|\approx10^{-14}$ (normalised) on the centre eigenvector.
  A second example: $t=2.21239473$, $q=-0.11080135+0.10754882\,i$, $\omega_F=0.58347135$, $\omega_G=1.10861699$,
  $\ell_{FG}=0.50533175$, $\ell_{GG}=0.15990120$ ($h_F=-3.8938$, $\nu=2.6295$).
  This does not decide whether (item 1, `C3`, `W11`, `R0_Xi`) has non-constant periodic solutions (the next orders
  of the bifurcation equations were not computed), but it shows that a proof of that cannot come from the
  linearisation at the helices.
- **At these two helices the level-5 rows do obstruct at first order:** for every choice in the real
  two-parameter family of level-5 constants admitted by the helix, $(dR_i\cdot v)_{i=1..7}\ne0$ (least-squares
  minimum $2.9\cdot10^3$ resp. $1.8\cdot10^2$).
- **Random search, for general constants, for helices with $q\ne0$ at which the linear test of Proposition 8
  fails: nothing found.** The seven
  real conditions of remark (d) were written as a map $G$ of the seven helix parameters ($\omega=1$) and zeros of
  the first $m$ components were sought by least squares from random helices, $m=4,5,6,7$ in turn
  (`python3 -u work/linstage.py 31 40`, and the same with box constraints, `work/linstage2.py 41 40`; both stopped
  by their time limit after 9 resp. 13 starts that reached $m=4$; logs `work/linstage_31.log`,
  `work/linstage2_41.log`). Zeros of the first four components were found in 13 of these 22 starts, of the first
  five in 5, of the first six in none (smallest $|G_{1..6}|$ reached: $3\cdot10^{-5}$, with the parameters drifting
  to size $10^2$); $m=7$ was never reached. So this random search found no failure of the test at a helix with
  $q\ne0$ (the failures of Proposition 9 were found afterwards, by continuation from $q=0$ in the reversible
  class). For generic constants the count predicts isolated failures, and the conditioning of the level-5 part has no lower bound
  (`python3 -u work/lindet.py 1 400`: over 400 random helices the normalised smallest singular value of the
  $3\times3$ level-5 matrix on the eigenvectors of $dD$ ranges down to $9\cdot10^{-6}$, median $3\cdot10^{-2}$).
  (An earlier version of the search with finite-difference derivatives was too noisy to mean anything.)
- **At the six quadrupole-free helices of Proposition 9 the second-order equations are inconsistent**
  (`python3 -u work/q0/order2.py`, 40 s; uses only the definitions and the q-form rows). Ansatz
  $(t,q)=(\mu,0)+\varepsilon w_1+\varepsilon^2w_2$, $w_1$ the periodic mode,
  $w_2=\bigl(\tau_0+2\operatorname{Re}(T_2e^{2i\nu s}),\ k_0+Q_2e^{2i\nu s}+\bar B_2e^{-2i\nu s}\bigr)$ (9 real
  unknowns $x$; a frequency shift and a first-harmonic part of $w_2$ only change the first harmonic). The
  $\varepsilon^2$-coefficient of each of the eleven equations, sampled at 8 points of a period, is
  $\mathcal Q+\mathcal Lx$ with $\mathcal Q$ the quadratic term of the mode. Result, rows scaled individually:
  $\min_x|\mathcal Q+\mathcal Lx|/|\mathcal Q|=0.095,\ 0.78,\ 0.72,\ 0.82,\ 0.60,\ 0.18$ for helices 1–6 (all
  eleven equations), and $0.11,\ 0.81,\ 0.86,\ 0.90,\ 0.52,\ 0.21$ with item 1 and the six rows of (S′) only; the
  same values with $\varepsilon=3\cdot10^{-4}$ instead of $10^{-3}$. $\mathcal L$ has full rank 9 (smallest
  singular value between $1.6\cdot10^{-4}$ and $0.11$, largest between $0.16$ and $1.7$), so the linearised system
  has no constant solution and none of frequency $2\nu$ there. Both the mean (harmonic 0) and the second harmonic
  are obstructed (separately: $0.11$–$0.79$ and $0.07$–$0.87$). Hence, formally, no branch of periodic solutions
  $(\mu,0)+\varepsilon w_1+O(\varepsilon^2)$ leaves these helices; this is floating-point evidence at second order,
  not a proof that there are no periodic solutions near them. (For the subsystem item 1, `C3`, `W11`, with or
  without $R_0$, the linearisation at $\lambda=0$ is singular, so there the test with $w_1$ = mode alone says
  nothing; it is the level-5 rows that remove the constant direction.) The same computation at the helices A, B, C of
  Proposition 9 (`python3 -u work/q0/order2b.py 0.1 0.7133 10.655 -257.26 107.16 5.1991` for B, the arguments of
  `verify_branch.py` for A and C) gives $0.80,\ 0.66,\ 0.63$ (all eleven equations), $0.84,\ 0.69,\ 0.74$ ((S′)
  only), and $0.48,\ 0.67,\ 0.31$ for the second harmonic alone, with $\mathcal L$ of full rank; there Proposition 10
  turns the obstruction into a statement about solutions (its hypothesis (H2) is the second-harmonic part of this
  computation, done in the chart by `work/q0/verify_branch.py`).

## 5. Where the hypotheses are used

- Theorems 1, 2 and Corollary 3: pure algebra; they use neither $h_F<0$, nor reality, nor periodicity. Rows used:
  all of $R_0,\dots,R_7$ (as identities), and Theorem 2 shows which are needed afterwards.
- Proposition 4: (K3), (K4), analyticity. Proposition 5: item 1; periodicity (integration by parts) and reality
  ($\kappa'^2\ge0$). Proposition 6: item 1; reality ($t>0$, $x$ real) and periodicity (averages); $h_F<0$ only in
  the remark on the zero of $V$.
- Proposition 6b: item 1 only for (i), (ii), (iv); `C3` for (iii). Part (iv) is the one place where $h_F<0$ and
  periodicity are used together: $h_F<0$ makes the flow of $V$ a rotation about a point of the hyperbolic plane, so
  the co-rotating curve of a periodic solution is bounded; reality is used in that $a$ lies in the upper half-plane.
- Proposition 8: all rows through $R_0,R_1,R_2,R_5$ and (A1)–(A2′); periodicity only as boundedness on
  $\mathbb R$; reality in that the solutions are real; not $h_F<0$.
- Proposition 9: item 1 and all ten rows, linearised; it shows that $h_F<0$, reality and periodicity together do
  not make the linearised system rigid. Lemma 9a: all ten rows and item 1 (a grading); reality (complex
  conjugation is half of the reversal); neither $h_F<0$ nor periodicity.
- Proposition 10: the flow $D$ (item 1, `C3`, `W11`) and the rows $R_0,R_1,R_2,R_5$ to second order at the helix;
  periodicity as boundedness on $\mathbb R$ (it is what makes the normalised sequence compact and kills the
  hyperbolic and the other centre components); reality in that the solutions are real; not $h_F<0$.
- No argument here uses the rows of levels 4 and 5 together with the periodicity in a way that excludes a
  non-constant solution.

## 6. What remains open — the first case not closed

Everything beyond (K3)/(K4): I could not show $t'\equiv0$ for any class of periodic solutions with $q\not\equiv0$
and $t$ non-constant. In the reduced form the open statement is:

> For real constants with $\omega\ne0$, $h_F<0$: the real flow $P'=D(P)$ on the chart has no non-constant periodic
> orbit along which the four real functions $R_0$, $\operatorname{Re}R_1$, $\operatorname{Im}R_1$, $R_5$ vanish
> (orbits may leave the chart at isolated zeros of $q$; there the q-form applies).

Equivalently (Propositions 5, 6): show $\oint\kappa^2(4|q|^2-\tau^2-h_F)\,ds\le0$, or equality in Proposition 6.

**What is closed locally, and the first case not closed, with its exact data.** Take periodic solutions close to
a constant solution.

- Near a helix with $q\ne0$ that passes the linear test: closed (Proposition 8).
- Near a helix with $q\ne0$ that fails the linear test with one simple mode and passes the second-order test:
  closed (Proposition 10); this is the situation at the helices A, B, C of Proposition 9, up to the certification
  of floating-point numbers that are far from zero.
- Not closed: (a) a proof that *every* helix with $q\ne0$ passes one of the two tests (or a third-order one), i.e.
  an algebraic statement about the stationary points of $D$ for all constants; (b) the helices with $q=0$, where
  neither proposition applies; (c) periodic solutions that are not close to any constant solution, i.e. everything
  global.

The smallest explicit case I could not close is (b) at the six points of Proposition 9:

> $\omega=1$, $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$, and $(\mu,\omega_F,\ell_{GG},m_{FGG})$ one of the six rows of
> the table in Proposition 9 (real roots of an exactly known zero-dimensional system, `work/q0/lin8.ms`; isolating
> intervals in `work/q0/lin8.real`), the other constants given by the five relations there, e.g. no. 6:
> $h_F=-2.389730$, $\omega_F=4.256734668$, $\ell_{GG}=0.082648980$, $m_{FGG}=-23.570410672$, $h_{FF}=-12.562175$,
> $\ell_{FF}=-2.929779$, $h_{FFF}=-31.189556$, $m_{FFF}=64.896671$, $h_{FFFF}=-448.385380$.
> Constant solution: $t=\mu=1.545875085$, $q=0$, $a=i\mu$. The linearised system (S) has the solution
> $\delta q=Qe^{i\nu s}+\overline{\bar Q'e^{i\nu s}}$, $\delta t=2\operatorname{Re}(Te^{i\nu s})$ with
> $\nu=3.532767289$ and $(Q,\bar Q',T)$ as in Proposition 9.
> To show: (S) with these constants has no non-constant periodic solution close to $(\mu,0)$.

What is known there: the second-order equations are inconsistent in floating point (§4), so no branch of periodic
solutions leaves the helix along the mode in a power series in the amplitude. What is missing for a proof: (i) an
exact (interval or rational) version of that second-order computation; (ii) the step from "no formal branch" to
"no periodic solution nearby": the argument of Proposition 10 needs a regular vector field, and the system is
singular at $q=0$ (the leading coefficients of `C3` and of the higher rows vanish with $q$, and the chart
coordinates $q_1/q_0,\dots$ of a small solution are not small).

At the first helix of §4 (generic, non-reversible constants; data there) the only eigenvalues of $dD$ on the
imaginary axis are the pair $\pm i\nu$, and the level-5 rows do not vanish on its eigenvector for any admissible
level-5 constants (§4); so the linear test holds and Proposition 8 excludes periodic solutions of (S) near that
helix (floating point). Whether the subsystem (item 1, `C3`, `W11`, $R_0$) alone has periodic solutions near it is
not decided, and not needed for (P).

## 7. Ideas not pursued, and what I would try next

1. **Use Theorem 2 for the elimination.** All rows are quadratic in $\eta$ and $R_0$ has leading coefficient
   $-16cdt^2$; modulo $R_0$ the rows $R_1,R_2,R_5$ are linear in $\eta$. Eliminating $\eta$ leaves three real
   equations on the 1-jet $(t,t',q,q')$ and a first-order flow on that 6-dimensional space, with `W11` as a fourth
   constraint. This is much smaller than the system with the order-6 rows and is where I would restart the case
   analysis; periodicity gives the points $t'=0$ and $x'=0$ to evaluate at.
2. **A sum-of-squares certificate.** Search for $f$, multipliers $\lambda_i$ and $w>0$ on real points with
   $\sum\lambda_iR_i+Df=w\,Da\,Db$ ($=w|a'|^2$); with (A1), (A2) the search space is only $R_0,R_1,R_2,R_5$. The
   quantity $|a'|^2$ is the right one: $a'$ is the shear (trace-free deformation tensor) of the symmetry field on
   the axis, and the rank drop of (K5) at $Da=0$ is visible in (A2).
3. **Convexity.** Proposition 6 is a strict inequality that separates moving from constant solutions and uses
   exactly reality and periodicity. Needed: an identity from the rows that bounds
   $\langle N_1\rangle\langle N_3\rangle-\langle N_2\rangle^2$ from above. `C3` divided by $t$ is linear in $N$
   up to $q$-terms; I did not get a closed relation.
4. **Geometric form.** With $X(\chi,F,G)$ the position, the whole structure is the first-order system
   $w\,X_F\times X_G=F\,X_\chi+G\,X_F+h\,X_G$, $|X_F\times X_G|^2=F/w^2$: the equipotential surfaces carry
   coordinates $(F,G)$ with prescribed area form and mean curvature, move with normal speed $F^{-1/2}$, and have
   Gauss curvature $-4|q|^2\le0$ on the axis (reality). (Derived by hand; the only check against the rows is
   Proposition 1b, where the relation $h_G=G\lambda_F+h\lambda_G$ that follows from this form reproduces the
   constants of $R_3,R_4,R_5$ exactly.) In these coordinates the symmetry field is $u=\partial_\chi$; it is
   volume-preserving, commutes with $B$, has $u\cdot B=1$, all its orbits are closed with the same period $L$ in
   $\chi$, and its deformation tensor $\pi=\mathcal L_ug$ satisfies $\pi(B,\cdot)=0$, $\operatorname{tr}\pi=0$: it
   is a pure shear transverse to $B$, equal to $a'$ on the axis up to normalisation. (P) says $\pi=0$ on the axis.
   Flatness is the Saint-Venant compatibility of $\pi$ (three equations for the two components of the shear). A
   Bochner-type identity for $\int|\pi|^2$ over a flux tube, or a Gauss–Codazzi/Gauss–Bonnet argument on the
   equipotential surfaces over one period, is the most natural candidate for a geometric proof; the periodicity
   would enter through the closed orbits of $u$.
5. **Stokes on the $W$ rows.** $W_{12}$ says $m(a,a,\bar a)=n(s)$ along the closed curve $a(s)$, and
   $\partial_{\bar a}m(a,a,\bar a)$ is a holomorphic quadratic polynomial; so $\oint n\,\varphi(a)\,da$ is an area
   integral for every holomorphic $\varphi$. Needs information on $n$.
6. **Invariant algebraic curves and complex time.** For fixed constants the common zero set $Z$ of the rows is,
   where the six conditions of Remark 2 are independent, an algebraic curve in the chart; a solution arc is then an
   arc of $Z$, so (by analyticity) $D$ is tangent to a whole irreducible component $Z'$, and the solution is the
   inverse of an abelian integral $s=\int\varpi$ on $Z'$ ($\varpi(D)=1$). A periodic solution is a real oval of
   $Z'$ with $\oint\varpi=L$. On the compactified curve $\varpi$ has poles only at zeros of $D$ (stationary points,
   possibly complex or at the boundary of the chart); e.g. if the solution is entire in $s$, the two ends of the
   cylinder $\mathbb C/L\mathbb Z$ go to stationary points at which $dD$ has the eigenvalue $\pm2\pi i/L$ with
   eigenvector in the kernel of all $dR_i$. This turns periodicity into a residue condition at (complex) helices
   and a Painlevé-type analysis at the singularities in complex $s$. Not carried out.
7. **Level 4 with periodicity.** Decide the bifurcation at the degenerate helices of §4 (second and third order);
   the invariant set of $R_0$ under $D$ could not be determined numerically (`work/v0.py`, ill-conditioned).
8. **Several points of one orbit.** On a periodic orbit every function has a maximum and a minimum, at the same
   values of the constants. Counting as in §2: two points with $t'=0$, each consistent to second order, are
   $2(6+8+1)=30$ conditions on $7+7+13=27$ unknowns; one point needs fourth order to be over-determined. So a proof
   by elimination that uses two extremal points needs two derivatives of the constraints instead of four. The
   brief's remark on extrema of $\kappa$ concerns one point only.
9. **Write (S) intrinsically.** By Propositions 1b and 6b, (S) is a system for a curve in the hyperbolic plane
   (speed $4|q|$, curvature $\operatorname{Im}(\bar q_0q_1)/(4|q|^3)$ in the frame moving with the field lines), in
   which every row says that a differential expression of the curve equals a component, in the null frame
   $(\ell_a,\ell_{\bar a})$ at the point $a(s)$, of a constant tensor: $\ell(\ell_a,\ell_{\bar a})$ for `W11`,
   $m(\ell_a,\ell_a,\ell_{\bar a})$ for $W_{12}$, $h^{(4)}(\ell_a,\ell_a,\ell_{\bar a},\ell_{\bar a})$ for $H_{22}$.
   The constant-free parts of `W11` and $R_0$ in this language (as (I6) does for `C3`) were not worked out; with
   them one could test whether the closed curve $a(s)$ admits a four-vertex or Gauss–Bonnet type argument.
10. **Exact form of the two tests.** On the helix family the linear test is a rank condition on an $11\times3$
   matrix polynomial in $\nu$ (`work/q0/branch3.py` builds it), and the second-order test is a rank condition of
   the same kind. An exact elimination (not attempted beyond $q=0$: the rows have up to 2000 terms and the family
   has 7 parameters) would describe the set $\Sigma_1$ of helices failing the first test and the subset $\Sigma_2$
   failing both. If $\Sigma_2=\emptyset$ (or after a third-order test), Propositions 8 and 10 give:
   *no non-constant periodic solution stays close to a constant solution with $q\ne0$* — a theorem that uses the
   periodicity through boundedness. At $q=0$ with reversible constants the first elimination is Proposition 9 (five
   equations, degree 114, seconds with msolve). By my count $\Sigma_1$ consists of isolated points for generic
   constants and of curves for reversible constants; $\Sigma_2$ should then be empty for generic constants and
   consist of isolated points on those curves, if any.
11. **Certify the floating-point parts.** The roots of Proposition 9 are isolated exactly; the modes, the points
   A, B, C and the hypotheses of Proposition 10 there are floating point. All are evaluations of polynomials with
   rational coefficients at roots of polynomial systems, so interval arithmetic (or reduction modulo the ideal)
   certifies them; the margins in remark (b) of Proposition 10 are large.
12. **The helices with $q=0$.** Find the right blow-up of the system at $q=0$ (e.g. polar coordinates
   $q=re^{i\theta}$ with the frame of Proposition 6b, in which the mode of Proposition 9 is a small ellipse around
   the fixed point of the rotation) so that the argument of Proposition 10 applies; the second-order obstruction
   is already there numerically (§4).
13. **From local to global.** Propositions 8 and 10 are local. A global argument could combine them with a
   continuation in the amplitude: the set of periodic solutions for fixed constants is a real-analytic set; if it
   contained a non-constant solution one would like to deform it (in the period, or in the constants) down to a
   constant solution and contradict the local statements. This needs compactness of the family of periodic
   solutions (a priori bounds on $t$, $1/t$, $q$), for which Proposition 6b (iv) and (K2) are the only tools I see.
14. **Structure of the second-order obstruction.** Which rows obstruct, and whether the obstruction has a sign that
   survives for all constants: that would be a first nonlinear inequality that uses the periodicity
   ($\mathcal Q$ of §4 is where $|\delta a'|^2$ of idea 2 first appears).
15. **Reversible constants as the test case.** By Lemma 9a the chart flow $D$ is a reversible vector field when
   $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$, and the helices with imaginary $q$ are symmetric equilibria with spectrum
   $\{0,\pm\lambda_1,\pm\lambda_2,\pm\lambda_3\}$; several of them are elliptic (helices A and B of Proposition 9:
   all eigenvalues on the imaginary axis). For reversible systems the Lyapunov centre theorem (Devaney) gives, at a
   non-resonant imaginary pair and in the absence of a zero eigenvalue, a one-parameter family of symmetric periodic
   orbits; if that were the situation here, the subsystem item 1, `C3`, `W11` would have many periodic solutions
   and (P) would be purely a statement about the four constraints along these families. A first test speaks
   against it (floating point; `python3 -u work/q0/lyap.py 0.085 0.6003 4.5737 -1.5341 5.5995 0.9826 EPS NFEV`,
   1–3 min each; logs `work/q0/lyap_A2.log`–`lyap_A6.log`): shooting for a periodic orbit of $D$ alone near helix A
   with amplitude $\varepsilon$ along the mode (unknowns: initial point and period; least squares on the closing
   error $|\Phi_L(y_0)-y_0|$ with a phase and an amplitude condition), the closing error does not go to zero but
   stalls at $1.22\cdot10^{-7}$ for $\varepsilon=0.005$ (period $6.394575$; $2\pi/\nu=6.394544$) and at
   $3.06\cdot10^{-8}$ for $\varepsilon=0.0025$ (period $6.394552$), i.e. at $\approx0.005\,\varepsilon^2$
   (integration tolerances: $10^{-11}$ relative, $10^{-13}$ absolute; the same value with 80 and with 400
   evaluations); the linear approximation starts at $2.0\,\varepsilon^2$. (For
   $\varepsilon=0.01$ the minimisation ended in another local minimum, $9.2\cdot10^{-6}$ with period $6.166$.) So
   no periodic orbit of $D$ was found, and the defect scales like a second-order drift. This fits the observation
   in §4 that for the subsystem the mean (harmonic 0) of the second-order equations is not solvable while its
   linearisation at $\lambda=0$ is singular: the zero eigenvalue, forced by reversibility in odd dimension, seems to
   produce a slow drift at second order. Whether the flow $D$ alone has periodic orbits near these helices is
   therefore open, with the evidence against; if it has none, a second-order drift argument for $D$ (a
   Lyapunov-type function near the helices) would be a proof of the local statement that does not need the level-5
   rows at all, and the place to look for the mechanism behind (P). In any case a
   symmetric periodic solution would cross the fixed set of the reversal ($q$ imaginary, $q'$ real, $t'=0$, …)
   twice per period, which gives two points of the kind used in idea 8.

## 8. Files

- `check_identities.py` — exact checks: (I1) divergence, (I2) how the constants enter $R_1$, $R_2$, `W11`, (I3) `C3`
  at $q=0$, (I4) top jets, (I5) the pointwise form of (K2), (I6) the compact form of `C3`, (A1), (A1′), (A2),
  (A2′), (I7)–(I9) how the constants enter $R_3,R_4,R_5$, (I10) the reversal grading of Lemma 9a. Command: `python3 check_identities.py`.
- `work/check_prop6b.py` — floating-point sanity check of Proposition 6b (i), (ii) on an arbitrary curve
  (`python3 work/check_prop6b.py`, 1 s).
- `work/linper.py`, `work/linstage.py`, `work/linstage2.py`, `work/lincont.py`, `work/lindet.py` — the linear test
  of Proposition 8 at helices with $q\ne0$ (floating point; §4); logs `work/linstage_31.log`,
  `work/linstage2_41.log`.
- `work/q0/` — Propositions 9, 10 and the second-order tests. `branch3.py` (float: the $11\times3$ matrix of the
  linearised system at a reversible helix $q=iq_I$, built analytically, and the continuation of its kernel in
  $q_I$; logs `branch3_*.log`), `verify_branch.py` (float: check of a point of these curves in the chart, and of
  the hypotheses (H1), (H2) of Proposition 10), `order2b.py` (float: second-order test at such a point, q-form),
  `scan_branch.py` (float: these hypotheses at all points of the logs; `scan_branch.log`), `branch_stats.py`
  (summary of the logs), `branch2.py` (the same matrix by finite differences; `branch3.py` imports its helper
  functions), `one_point.py`, `lyap.py` (float: shooting for periodic orbits of the flow $D$ without the
  constraints near a helix, idea 15 of §7; logs `lyap_A2.log`–`lyap_A6.log`; `lyap_A.log` is from a first
  version that took $\eta$ real instead of imaginary and is to be ignored); `branch.py`, `branch_probe.py` (first attempts in the chart, superseded: the chart is too
  ill-conditioned near $q=0$). `lin3.sing` (exact: the rows and their linear forms on a
  mode at the quadrupole-free helix; output `lin3.out`), `lin6.sing` (exact: the five equations, `lin6.out`),
  `lin8.sing` (writes the msolve input `lin8.ms`), `lin8.sol` (msolve: dimension 0, degree 114, parametrisation),
  `lin8.real` (isolating intervals of the 14 real roots), `lin9.sing` (linear forms of $R_3,R_4,R_6,R_7$,
  `lin9.out`), `lin10.sing` (exact: the unused parts of the minors vanish), `check_modes.py` (float: all ten linearised rows on the six modes), `eps_test.py` (float,
  independent: residuals of the original equations are $O(\varepsilon^2)$), `order2.py` (float: second order).
  The other `lin*.sing` are intermediate steps (general constants, characteristic polynomial of item 1, `C3`,
  `W11`). Commands in Proposition 9 and §4.
- `work/` — exploration (floating point unless said): `num.py`, `ser.py` (evaluators), `hopf.py`, `hopf_lib.py`,
  `hopf2.py` (§4), `stat.py` (stationary solutions), `bianchi_test.py`, `bianchi_exact.py`, `ea.py`, `ea_chart.py`
  (how (A1), (A2) were found; the last three exact), `v0.py` (inconclusive), `count_test.py` (§2), `reduce1.py`, `reduce2.py`, `qzero.py`, `r0.py`,
  `top.py`, `rowstruct.py`, `phi.py` (structure of the rows; `reduce2.py` shows that reducing modulo $R_0$ does not
  shorten $R_1$, $R_5$).
- `NOTES.md` — log.
