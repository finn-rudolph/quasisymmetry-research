# Addendum to M152's place lemma (M155): twisted jets (clause T) and the first exponent outside a semigroup (clause P)

M155, 7 Dec 2026. Notation of `swarm/M152/lemma.md` (accepted). Two clauses are added; the checker
`swarm/M155/check.py` (format "M155/1") implements them. Everything is internally checked; the referee should read
T and P and the checker's new code (`FORMAT_M155.md` lists it).

## Clause T: the twisted-jet chart (no division by $c$, $d$)

On $U=\{tcd\ne0\}$ put $\sigma=\delta t+2(c-d)$. The canonical field gives $D_c=c\,(u+\sigma)$ and $D_d=d\,(v-\sigma)$
(`field.txt`). For functions $t,c,d,a$ on a $D$-invariant $S\subset U$ (in any chart) define
$$c_{[0]}=c,\quad c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]},\qquad d_{[0]}=d,\quad d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]} .$$

**T.** (i) On $S$: $u=c_{[1]}/c$, $v=d_{[1]}/d$, the true jets $r_{j+1}=Dr_j+ur_j$, $s_{j+1}=Ds_j+vs_j$ ($r_1=u$,
$s_1=v$) are $r_j=c_{[j]}/c$, $s_j=d_{[j]}/d$, and $\eta=(r_2-s_2)/2$, $A=(r_2+s_2)/2$.
(ii) For every canonical row, $R_i^{\rm jet}(t,c,d,a,u,v,r_j,s_j)$ at the true jets vanishes on $S$, and so do
$D(y)-D_y$ for all seven coordinates $y$. Written with (i), $D(u)-D_u=D(v)-D_v=(r_2+s_2)/2-A$ ($=-C_3$),
$D(\eta)-D_\eta=\tfrac12(r_3-ur_2-s_3+vs_2)-D_\eta$ ($=W_{11}$), $D(c)-D_c$ and $D(d)-D_d$ are $0$ identically, and
$D(t)-D_t$, $D(a)-D_a$ involve $Dt$, $Da$.
(iii) Substituting (i) turns each of them into a Laurent polynomial in $t,c,d$ with polynomial dependence on $a$,
$Dt$, $Da$, $c_{[j]}$, $d_{[j]}$ (and the constants). If $c^md^nt^g$ times it has no negative exponent, then
$c^md^nt^g\,B$ is a polynomial in these functions, and its value at a place is computed from the expansions of
$t,c,d,a$ and $D$ alone, by $+,-,\times$ and $D$: no division by $c$ or $d$.

*Proof.* (i) $Dc=c(u+\sigma)$ is $D(c)=D_c$, i.e. the definition of $u$; then $c_{[1]}=cu$. By induction, if
$r_j=c_{[j]}/c$ then $Dr_j=Dc_{[j]}/c-c_{[j]}Dc/c^2=(c_{[j+1]}+\sigma c_{[j]})/c-r_j(u+\sigma)=r_{j+1}-ur_j$. The same
for $d$ with $-\sigma$. On $S$, $Du=D_u=A+\eta-u^2$ and $Dv=A-\eta-v^2$, so $r_2=Du+u^2=A+\eta$, $s_2=A-\eta$.
(ii) The chart-form row is $R_i^{\rm jet}$ at the jets computed with the field $D_y$; on $S$ the field is $D$, so these
are the true jets, and the chart-form rows lie in $I(S)$ (M146 rows README; M152 REVIEW verdict 5). The formulas are
(i) inserted: $D(u)=r_2-u^2$, $D(\eta)=\tfrac12(Dr_2-Ds_2)$. (iii) is (i), and the denominators are monomials in $c,d,t$,
all nonzero on $U$. $\square$

*What the checker does with it* (`jets: "twisted"`). The chart defines only $t,c,d,a$ (from the uniformizer and the
series); the checker builds $Dt$, $Da$, $c_{[j]}$, $d_{[j]}$ itself and may not be given $u,v,\eta$, the jets, $c^{-1}$,
$d^{-1}$, $t^{-1}$ or $\sigma$. A residual is `scale` $\cdot c^md^nt^g\cdot B$ for one basic residual $B$; the checker
transforms $B$ (its own code, from the canonical files) and fails if a negative exponent is left. $D(t)-D_t$,
$D(c)-D_c$, $D(d)-D_d$ must be field checks (the last two are identically zero in the twisted ring); $D(u)-D_u$,
$D(v)-D_v$, $D(\eta)-D_\eta$, $D(a)-D_a$ are residuals. So the chart is the brief's canonical chart, and the leading
coefficients of $c$, $d$ may be symbols or zero (bounded spin $R=2$: $c,d$ vanish at the place).

## Clause P: the first exponent outside a semigroup

**Setting.** A place of a curve (clause C), a uniformizer of a Puiseux field $p$ (in the charts $t=p^e$ exactly, $e$
fixed by the normal form; clause E), series $S_1,\dots,S_r\in\mathbb C[[p^{1/N}]]$ for some $N$ (the normal form: all
coordinates bounded after the chart's explicit powers of $p$), with
- $D(p)=p^{1+\kappa}\,\Phi(S)$ for a fixed integer $\kappa$ (chart key `D_shift`, default $0$), $\Phi$ a polynomial over
  $K_0=\mathbb Q[\text{constants}]$; so $D=p^\kappa\Phi(S)\,\theta$ with $\theta=p\,d/dp$ ($\kappa=-1$ at pole type (iii),
  where $D$ has a pole; $\Phi(0)\ne0$ is not needed);
- $t,c,d,a$ given by expressions in $p$ (integral powers, also negative), the $S_k$ and constants, with $+,-,\times$
  and division by nonzero numbers or by series with a nonzero numerical leading coefficient.

Let $\Gamma\subset\mathbb Q_{\ge0}$ be an additive semigroup with $0,1\in\Gamma$ (so $\Gamma+\mathbb Z_{\ge0}=\Gamma$).

*Formal expansion.* Introduce symbols $J_{k,j}$ for $\theta^jS_k$. Every residual $Q$ (a polynomial in $t,c,d,a$,
their $D$-derivatives, constants; clause T) is then a Laurent series $Q=\sum_{m\ge m^*}p^m P_m(J)$ with
$P_m\in K_0[J]$, computed with $D(p)=p^{1+\kappa}\Phi(J_{\cdot,0})$, $D(J_{i,j})=p^\kappa\Phi(J_{\cdot,0})J_{i,j+1}$ (since
$D(\theta^jS_i)=p^\kappa\Phi\,\theta^{j+1}S_i$; all $p$-orders stay integral), and
$P_{m^*}\ne0$ as a polynomial: the *formal order* $m^*$. It is an identity: substituting $J_{k,j}=\theta^jS_k$ gives
the expansion of $Q$ at the place, for every choice of the series.

**P.** Suppose some exponent of some $S_k$ lies outside $\Gamma$; let $\rho$ be the smallest such and
$a_k=[p^\rho]S_k$, so $a=(a_k)\ne0$ and $\rho>0$. Then for every residual $Q\in I(S)\cdot(\text{functions})$:

(i) $P_{m^*}(S(0),0,0,\dots)=0$ (all $J_{k,0}=S_k(0)$, all $J_{k,j\ge1}=0$);

(ii) $\sum_{k,j}\dfrac{\partial P_{m^*}}{\partial J_{k,j}}(S(0),0,\dots)\,\rho^j\,a_k=0.$

Hence the matrix $M(\rho)$ of the forms (ii), one row per residual, has a nonzero kernel vector, and every maximal
minor of $M(\rho)$ vanishes. If $g(\rho)\in K_0[\rho]$ lies in the ideal generated by the equations (i), these minors
and the hypotheses ($f\cdot i_f-1$), and no root of $g$ lies in $\mathbb Q_{>0}\setminus\Gamma$, the supposition is
false: **all exponents of all $S_k$ lie in $\Gamma$.**

*Proof.* Every exponent of every $S_k$ below $\rho$ lies in $\Gamma$, so every exponent below $\rho$ of a monomial in
the $\theta^jS_k$ lies in $\Gamma$ (sums of elements of $\Gamma$). $\theta^jS_k(0)=0$ for $j\ge1$, and the only term of
$\theta^jS_k$ with exponent $\rho$ is $\rho^ja_kp^\rho$. Write $Q(S)=\sum_mp^mP_m(\theta^jS)$.
- Coefficient of $p^{m^*}$: the terms $m>m^*$ have exponents $\ge m>m^*$; in $P_{m^*}(\theta^jS)$ the constant term is
  $P_{m^*}(S(0),0,\dots)$. This is (i).
- Coefficient of $p^{\rho+m^*}$: a term $p^mP_m$ with $m>m^*$ needs the exponent $\rho-(m-m^*)$ in $P_m(\theta^jS)$.
  That exponent is below $\rho$ and not in $\Gamma$ (else $\rho\in\Gamma+\mathbb Z_{\ge0}=\Gamma$), so its coefficient
  is $0$. In $P_{m^*}(\theta^jS)$ the coefficient of $p^\rho$ comes from products of terms whose exponents add up to
  $\rho$. If all of them are below $\rho$, the sum lies in $\Gamma$, which is impossible; so one factor contributes its
  $p^\rho$ term and the others their constant terms. That is the first variation (ii) at the leading data.
Since $Q$ vanishes at the place, both coefficients vanish. $a\ne0$ gives the minors. $\square$

*Remarks.* (1) No bound on $\rho$, on $N$ or on the other exponents is needed; this is X75's "first exponent outside
the expected semigroup" (alt1.md: "earlier exponents and explicit integer powers cannot sum to $r$") made exact.
(2) The formal order must be computed with the jets as **independent symbols**. A lower bound obtained by valuations
of the series alone is too low for the square-root-spin charts (the twisted jets carry spurious poles $\sigma\sim w$
that cancel only as polynomials in the jets): with it every row gave $0=0$ (`NOTES.md`, 10:05). The checker computes
the exact formal expansion (series $S_k=J_{k,0}$, exact, coefficient derivation $J_{k,j}\mapsto\Phi J_{k,j+1}$, the
last declared jet may not be differentiated), takes $m^*$ as the first nonzero coefficient, and then (i), (ii) by
substitution and differentiation. (3) Truncating the formal series at an absolute precision is allowed (Lemma C1); the
checker fails if $m^*$ is not below it.

*What the checker does with it* (`kind: "first_exponent"`). Series are declared as `{"jets": [J_0..J_n], "leading":
S(0)}` (a number or a symbol, printed); one amplitude symbol per series and the exponent symbol $\rho$. Each residual
yields `name[m*]` (equation (i)) and `name[rho]` (the form (ii), checked to be linear homogeneous in the amplitudes by
the step `minors`). `minors` computes all $k\times k$ minors ($k$ = number of series) and drops the forms;
`exponent_identity` checks $g=\sum$ cofactor $\cdot$ generator with stored cofactors, that $g$ is a nonzero polynomial
in $\rho$ alone, and, by factoring $g$ over $\mathbb Q$, that no rational root is positive and outside the semigroup
generated by the listed generators (which must contain $1$).

**Hypotheses a leaf must check by hand:** the normal form ($S_k\in\mathbb C[[p^{1/N}]]$, $t=p^e$, $D(p)=p^{1+\kappa}\Phi$, the
leading values), which are the same hand steps as for clause C, plus the choice of $\Gamma$ (the conclusion of an
earlier first-exponent certificate, or $\mathbb Z_{\ge0}$).

## Use in the leaves

| Certificate | Clauses | What the PASS proves |
|---|---|---|
| `alt1_R{1,2}_first_exponent.json` | E, T, P ($\Gamma=\mathbb Z_{\ge0}$, $p=t$) | at a type-(i) pole with bounded spin $R$, $x,\ell,w\in\mathbb C[[t]]$; so $t$ is a uniformizer |
| `alt1_R{1,2}_finite.json` | E, T, C | with integral exponents, the coefficient equations through $t^3$ generate the unit ideal |
| `alt1_R4_3_sqrt_first_exponent.json` | E, T, P ($\Gamma=\mathbb Z_{\ge0}$, $q=t^{1/2}$) | square-root spin $R=4/3$: $x,\ell,W_t=qw\in\mathbb C[[q]]$ |
| `alt1_R2_sqrt_first_exponent.json` | E, T, P (three branches) | square-root spin $R=2$: $W^2\ne1$: exponents in $\mathbb Z_{\ge0}$ (in $q$); $W^2=1$: in $\langle1,3/5\rangle$ |
| `alt1_R4_3_sqrt_finite.json`, `alt1_R2_sqrt_finite_W2ne1.json` | E, T, C ($q$ a uniformizer) | unit ideal |
| `alt1_R2_sqrt_finite_W0{p,m}1.json` | E, T, C ($r=t^{1/10}$, exponents in $\langle3,5\rangle$) | unit ideal for $W_0=\pm1$ |
| `alt3_first_exponent.json` | E, T, P ($\kappa=-1$, $p=t^{1/2}$, $\Gamma=\mathbb Z_{\ge0}$) | at a type-(iii) pole (alt. 3), $X=px$, $M=p\ell$, $W_t=pw$ lie in $\mathbb C[[p]]$, at every residue |
| `alt3_finite.json` | E, T, C | unit ideal: no type-(iii) place, all three residues and the branches $W_0=\pm2X_0$ |

The link "first-exponent certificate $\Rightarrow$ chart of the finite certificate" is a hand step (one line, in
`case_split` and `ramification`): if all coordinates lie in $\mathbb C((p))$ with exponents in $\Gamma$, take
$F'=F(p)$ ($p=t^{1/e}$); the expansions embed $F'$ in $\mathbb C((p))$, so $p$ is a uniformizer of the induced place of
$F'$ over the place of $F$ (clause E, any index), and clause C applies to the chart in $p$ with the coefficients at
exponents outside $\Gamma$ set to $0$. For $\Gamma=\mathbb Z_{\ge0}$ and $p=t$ this is "$\nu(t)=1$".
