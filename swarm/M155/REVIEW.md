# Review of M155 (candidate M152-a: rows 1-2 of (N)'s algebraic core, checker leftovers)

Referee: Claude Opus 5.5, 7 Dec 2026, on cores 0-11. Lane state: last commit 986ed87; `check.py` sha256 520b9b45…;
certificates and checker identical to the copy I worked on. Everything below is my own work unless I say "the
lane's". My scripts and logs are in `review/` (reproduction table at the end).

**Summary.**
- Rows 1 and 2 are **ACCEPTED**. That is 12 certificates: X75's alternative 1 at $h_F\ne0$ and alternative 3 at
  pole type (iii).
  - I re-derived every equation of all 12 certificates in my own engine, from the M146 row files on. The
    checker's equations agree with mine in all 12 certificates.
  - I re-derived every first-exponent eliminant and every closing independently, exact over $\mathbb Q$.
- Clauses T and P of `lemma_addendum.md`: **ACCEPTED**.
- The checker "M155/1" is **accepted in outline** (**ACCEPTED** at 4534478 after M155-a; addendum). It has two new fail-open rules, X1 and X2 below, and no
  certificate uses either. Everything else behaves as claimed:
  - M152's 11 certificates and its 83 controls pass as before;
  - all 20 of M152's referee exploits still FAIL, for the same reasons;
  - the lane's controls pass, 61/61 with all 12 certificates.
- The lane's text is wrong in one place. The leading equations of type (iii) do **not** give only X73's three
  residues. They also admit $W_0=\pm2X_0$ with $T=-154$, $\omega_F=0$.
  - The certificates close this branch (at $p^{-2}$).
  - X73's and M137's derivations of [58f63063] omit the factor of $W_{11}$ that produces it (Important 2).
    **[WITHDRAWN, see the addendum: per M157 REVIEW the factor is X88's pivot $c_0d_0$ inside M146's $D_e$, not in
    $W_{11}$; the raw $W_{11}$ excludes $S=4$.]**

## Verdicts

### 1. Clause T, twisted jets (`lemma_addendum.md` §T): ACCEPTED

**Statement.** With $\sigma=\delta t+2(c-d)$:
- $c_{[0]}=c$, $c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]}$;
- $d_{[0]}=d$, $d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]}$;
- then $r_j=c_{[j]}/c$ and $s_j=d_{[j]}/d$ satisfy $r_1=u$, $s_1=v$, $r_2=u^2+Du$, $s_2=v^2+Dv$.

On $S$ the substitution $\eta=(r_2-s_2)/2$ is valid, and $D(u)-D_u=D(v)-D_v=(r_2+s_2)/2-A$. So every row becomes
a Laurent polynomial in $t,c,d$ with polynomial dependence on $a,Dt,Da,c_{[j]},d_{[j]}$. It has no $c^{-1},d^{-1}$
after clearing by $c^md^nt^g$.

**Evidence.**
- I read the induction line by line.
- My own Singular derivation, `review/twist_rows.py` (map $r_j\to C_j c^{-1}$, $s_j\to E_jd^{-1}$, reduced modulo
  $tt_i-1$, $cc_i-1$, $dd_i-1$). It gives the same minimal clearing exponents as the lane for all 12 residual names:
  - rows $(0,0,g)$;
  - $D_u$, $D_v$: $(1,1,1)$;
  - $D_e$: $(2,2,2)$;
  - $D_a$: $(0,0,0)$.

  The field identities are 0.
- The checker's twisted evaluation agrees with my engine's equation by equation (verdict 5).

### 2. Clause P, first exponent outside a semigroup, with $D(p)=p^{1+\kappa}\Phi$ (`lemma_addendum.md` §P): ACCEPTED

**Statement.** Let $\Gamma\ni0,1$ be a semigroup of $\mathbb Q_{\ge0}$, and let $\rho$ be the first exponent outside
$\Gamma$, with amplitudes $a\ne0$. Then:
- (i) $P_{m^*}(S(0),0,\dots)=0$ for every residual at its formal order $m^*$;
- (ii) $M(\rho)a=0$, so all maximal minors vanish;
- a $g(\rho)$ in the ideal with no root in $\mathbb Q_{>0}\setminus\Gamma$ excludes $\rho$.

**Evidence.** I read the proof line by line, including:
- the case $m>m^*$ (the exponent $\rho-(m-m^*)$ is below $\rho$ and not in $\Gamma$);
- the case $\kappa<0$: the formal expansion stays a Laurent polynomial in $p$ with integral orders.

It is correct. One remark the text leaves implicit: $S_k\in\mathbb C[[p^{1/N}]]$ (no negative exponents) is what
makes "the others contribute their constant terms" true. It is part of the normal form, a hand step.

**Hand steps a leaf must check:**
- the normal form: $S_k\in\mathbb C[[p^{1/N}]]$, $t=p^e$, $D(p)=p^{1+\kappa}\Phi(S)$, the leading values;
- the nonzero hypotheses;
- the choice of $\Gamma$, i.e. the link to the previous certificate.

**Slip.** At l. 102 the list says $D(p)=p\Phi$. It should say $p^{1+\kappa}\Phi$.

### 3. Checker "M155/1" (`check.py`, `FORMAT_M155.md`): accepted in outline (**ACCEPTED after M155-a**, addendum A5)

**What holds.**
- **M152's certificates and controls.** `controls_m152_copy.py`, run against the new checker: 83/83 `[ok]`, CONTROLS
  OK (`review/controls_m152_rerun.txt`). The 11 M152 certificates PASS.
- **M152's referee exploits.** `swarm/M152/review/exploits.py` and `exploits2.py`, run against the new checker: all
  20 FAIL, and their FAIL reasons are the same as against M152's final checker (`review/m152_exploits_rerun.txt`,
  `review/m152_exploits2_rerun.txt`).
- **The lane's controls.** With all 12 certificates (the lane ran 11; I added W0m1): 61/61 `[ok]`
  (`review/controls_m155_rerun.txt`).
- **M152's three leftovers** are closed, by code reading and by the lane's controls G1-G3 and A1-A3:
  - item 1, genericity: the Jacobian of the free coordinates by the series has a numerical leading coefficient, and
    G1 ($w\to x$) FAILs;
  - item 2, precision cut: exact data are cut at $K=\max(P-v(Dp)+1,\nu(t)+1)$;
  - item 3, alias rule: `D(...)` is allowed only of a coordinate in a coordinate's definition closure.
- **The new code** (`D_shift`, `minors`, `exponent_identity`, `in_semigroup`, twisted jets, `tw_clear`, the
  first-variation code, JSer/`_jm`): I read it.
  - `in_semigroup` is a correct recursion.
  - Roots are taken from the linear factors over $\mathbb Q$ (`fmpq_poly.factor`), which is enough for rational
    exponents.
  - `minors` takes all $k\times k$ minors of any chosen rows. That is sound for any rows that are elements of the
    ideal linear in the amplitudes, fabricated rows included (my probe X7).

**My nine probes** (`review/exploits_m155.py`, transcript `review/exploits_m155.txt`):

| Probe | Result | Meaning |
|---|---|---|
| X1 normalize $W\to1$ in a first-exponent chart, weights $W{:}1,\rho{:}1$ | **PASS (fail-open)** | see below |
| X2 a first-exponent branch closed by `identity` (target with the root 3/5) | **PASS (fail-open)** | see below |
| X3 two series share one leading symbol | FAIL only at a changed identity | no chart rule; printed |
| X4 leading value is a constant ($x(0)=h_F$) | FAIL only at a pivot | no chart rule; printed |
| X5 $t=q^{10}+q^{31}$ in the $r$-chart | PASS, legitimately | the cut puts $t$ at $+O(p^{30})$, and the declared coefficients do not see $q^{31}$ |
| X5b $t=q^{10}+q^{13}$ | FAIL (field check) | correct |
| X6 `D_shift` $=-0.5$ | FAIL | correct |
| X6b `D_shift` 0 with $D(p)=-Mp/2$ | FAIL (field check) | correct |
| X7 a minors row fabricated by `lincomb` | PASS, sound | duplicate row, zero minors |

- **X1: `normalize` (and the `dilation` split) are allowed in first-exponent charts with $\rho$ of nonzero weight.**
  - Setting $W=1$ by a dilation then rescales $\rho$. The conclusion about the rational roots of $g$ is about the
    rescaled $\rho$, not the exponent.
  - My exploit works in the branch $W^2=1$ of `alt1_R2_sqrt_first_exponent.json`. It splits $W+1$. Using the lane's
    cofactors and $W+1$, it forms $h=(5\rho+3W)(\rho+3W)(\rho+2W)^2$, which equals the lane's $g_0$ at $W=-1$. It
    then keeps $h$, normalizes $W\to1$ and gets $(5\rho+3)(\rho+3)(\rho+2)^2$.
  - The checker PASSes and prints "proved: exponents in <1> on root/W^2 - 1=0/W + 1=0". That conclusion is not
    derived. The eliminant of verdict 4 involves $W$ only through $W^2$, so $(\rho,W)=(3/5,-1)$ lies on it just as
    $(3/5,1)$ does.
  - `FORMAT_M155.md` §3 ("Why every step of M152/1 stays sound in these charts") lists every step except
    `normalize`/`dilation`, which do not keep "vanishes at the actual point".
  - **Fix:** forbid both in first-exponent charts, or require weight 0 for the exponent symbol.
- **X2: in a first-exponent chart a branch may end with `identity`** (a stored target, no exponent test).
  - The certificate PASSes with the clause-P assumption on the PASS line. The "proved: exponents in …" list just
    omits that branch.
  - **Fix:** in first-exponent charts allow only `exponent_identity`, `unit` and `open` as branch ends.
- **X3, X4: no rule for leading values.** These are not soundness holes, because the leading values are printed with
  the PASS line. Still, a referee must read them.
  - **Fix:** leading symbols distinct and not constants, as for Laurent coefficients.

**None of the 12 certificates uses `normalize`, `dilation` or `identity` in a first-exponent chart.** I counted the
step operations of every certificate (all first-exponent trees contain only `pivot`, `divide`, `lincomb`,
`drop_zero`, `minors`, `split/zero_nonzero`, `exponent_identity`). So X1 and X2 do not touch verdicts 4-6.

**Missing for ACCEPTED:**
- fix X1 and X2 (and preferably X3/X4);
- add X1-X4 to `controls_m155.py`.

### 4. Row 1: X75 alternative 1 at $h_F\ne0$ (ten certificates): ACCEPTED

**Statement.** At a type-(i) pole of a $D$-invariant curve with $h_F\ne0$, in every spin case of [58f63063], no place
exists. The spin cases are:
- bounded spin, $R=1,2$, with $w$ bounded, $w_0$ free (including $0$);
- square-root spin $R=4/3$, $W$ free;
- square-root spin $R=2$: $W^2\ne1$; $W^2=1$ with $W=\pm1$.

**Scope.**
- complex data (over $\mathbb Q$, no reality, no prime);
- all fourteen constants free, with $\delta\ne0$ (printed `nonzero: dl`, plus the chart's own $W\ne0$ where it
  applies).

**Evidence (all mine, `review/rederive.txt`).**
- **Equations.** My engine (`review/engine.py`: scaled series with per-object precision, my own twisted jets) gives
  the equations below. In each certificate the checker's equations agree with mine one for one (`compare_dump.py`
  replaces the steps by `open` and dumps):
  - the first-exponent equations (i), (ii): $24$ per certificate;
  - the finite equations: 48 ($R=1$), 48 ($R=2$), 73 ($R=4/3$), 73 ($R=2$, $W^2\ne1$), 125 and 125 ($r$-chart,
    $W_0=\pm1$).
  - No declared coefficient depends on a coefficient beyond the chart (precision mode).
- **First-exponent eliminants**, all rows: leading equations, all minors, $\delta\ne0$ (and $W\ne0$):

  | Case | Eliminant | Consequence |
  |---|---|---|
  | $R=1$ | $(\rho-2)(35\rho^2+4)$ | integral |
  | $R=2$ | $\rho(\rho-1)(2\rho+1)$ | integral |
  | $R=4/3$ | $\langle\rho-3,\ W^2-1\rangle$ | integral, and $W^2=1$ is forced |
  | $R=2$, square root | $\langle(W^2-1)(\rho-2)(\rho-3),\ (5\rho-3)(\rho-3)(\rho-2)^2,\ (\rho-2)(W^2-1)(16W^2-1)(5W^2-1)\rangle$ | $W^2\ne1\Rightarrow\rho\in\{2,3\}$; $W^2=1/4\Rightarrow\rho=2$; $W^2=1$ keeps $3/5$ |

  Each equals the lane's $g$, and the last is exactly the lane's §3.1 ideal (101.7 s).
- **Closings** (Singular `std` over $\mathbb Q$ of my equations, after my own unit pivots where needed): unit ideal
  in every finite chart:

  | Chart | Hypotheses | Time |
  |---|---|---|
  | $R=2$ | $\delta$ | 1.1 s |
  | $R=1$ | $\delta$; 13 pivots | 6.6 s |
  | $R=4/3$ | $\delta,w_0$ | 1.8 s |
  | $R=2$, $W^2\ne1$ | $\delta,w_0,w_0^2-1$; 21 pivots | 0.8 s |
  | $W_0=1$ | $\delta$ | 0.1 s |
  | $W_0=-1$ | $\delta$ | 0.1 s |

**Hand inputs** (each certificate's `case_split`), checked:
- $h_F\ne0\Rightarrow X\ne0$: my engine gives $D_a$ at $t^0$ as $X^2-h_F$ (`review/fe_Rgen.json`).
- **The dilation $X=1$.** The twisted rows are weighted homogeneous, with unique weights (`review/dilation_check.txt`):
  - $t{:}-2$; $x,\ell,w,c,d,a{:}1$; $D{:}+1$;
  - $\delta{:}3$; $h_F,h_{FF},h_{FFF},h_{FFFF}{:}2$;
  - $\omega_F{:}0$, $\omega_G{:}-1$; $l_{FF}{:}0$, $l_{FG}{:}-1$, $l_{GG}{:}-2$;
  - $m_{FFF}{:}0$, $m_{FFG}{:}-1$, $m_{FGG}{:}-2$, $m_{GGG}{:}-3$.

  So $X\mapsto1$ is a dilation. $W=W_t(0)$ has weight 0, so $W^2=1$ is invariant, as it must be.
- **The link from first exponent to the next chart.** $\langle1,3/5\rangle$ in $q$ is $\langle3,5\rangle$ in
  $r=q^{1/5}$, with gaps $\{1,2,4,7\}$, $t=r^{10}$, $w=W_t/r^5$. Integral exponents make $t$ (or $q$) a
  uniformizer.
- $W^2=1\Rightarrow W=\pm1$.
- The Hensel choice of the uniformizer.
- **Not re-derived by me:** the spin values and the bounded / square-root alternatives, which are [58f63063]'s
  table (input).

**Stronger than its case split.**
- The $R=4/3$ certificates assume nothing about $W$ (the input says $Y=4$, $W^2=1$).
- The bounded certificates include $w_0=0$.

### 5. Row 2: X75 alternative 3, pole type (iii) (two certificates): ACCEPTED

**Statement.** There is no place of a $D$-invariant curve with $t=p^2$ and $x=X/p$, $\ell=M/p$, $w=W_t/p$, where
$X,M,W_t\in\mathbb C[[p^{1/N}]]$ and $X(0)\ne0$.

**Scope.** Complex data, all constants, $\delta\ne0$. No residue is assumed, no reality, no prime.

**Evidence (mine).**
- **Equations.** The first-exponent equations (24) and the finite equations (62) agree with the checker's.
- **First exponent.** The minors of rows $C_3,W_{11},D_a$ give exactly the lane's degree-15 $g$.
  - Its factors are $\rho$, $\rho-5$, $\rho+2$, $\rho+3$, four quadratics with nonsquare discriminants, and an
    irreducible cubic.
  - With all rows the eliminant is $\rho-5$.
- **Closing.** My equations with hypotheses $\delta,X_0$ and nothing else generate the unit ideal (14 unit pivots,
  then `std`, 8.9 s). So does every branch of the lane's split taken separately. That is eight runs of mine, 0.1-0.3 s
  each:
  - $W_0=0$ with $9X_0^2+1=0$, with $583X_0^2-5=0$, or with neither;
  - $W_0\ne0$;
  - $W_0=2X_0$, and $W_0=-2X_0$;
  - $16W_0^2-64X_0^2+29=0$;
  - none of the factors of $W_{11}$ zero.

**So the lane's claim holds.** Row 2 makes X75's modular check at the spinning end and X75's reality argument
unnecessary for excluding type-(iii) poles. **ACCEPTED.**

**Hand inputs.**
- [58f63063]'s type-(iii) normal form: $T=1/(tx^2)$ finite and nonzero, $S$ finite, $\ell/x\to-2$. Only "$x,\ell,w$ at
  most $O(t^{-1/2})$, $X_0\ne0$" is used; $M_0=-2X_0$ comes out of $D_a$.
- Hensel.
- $D(p)=-M/2$ from $D(t)=-\ell t$. This is the `D_shift` $-1$ chart; the field check verifies it.

### 6. The lane's further claims

- **"The full row set is stronger than X75's first-exponent tables"** (result.md l. 31-34, §3.1): **ACCEPTED** (verdict
  4's eliminants).
  - X75's $r=3/2$ (at $Z^2=1$, i.e. $W^2=1/4$) is removed: $W^2=1/4$ forces $\rho=2$.
  - The quadratic roots are removed.
  - Only $W^2=1$ ($Z^2=4$) keeps a fractional exponent, $3/5$.
- **The row-subset attributions** (§3.1: $\{R_0,R_1,C_3,W_{11},D_a\}$ gives $(\rho-2)(\rho-3)(4\rho^2-8\rho+7)$, and
  $\{R_1,R_3,C_3,W_{11},D_a\}$ gives $(\rho-2)(\rho-3)(2\rho-3)(6\rho^2-10\rho+3)$). These are explanatory, and no
  certificate uses them. **CLAIM.** I tried to check them by membership: `fe_elim.py S2 rows=... hyp2=W^2-1 member=1`,
  a Singular `std` over $\mathbb Q$ of each subset ideal with $W^2\ne1$. Both runs stopped at the 500 s limit.
  They are unfinished and give no result. Verdict 4 does not depend on these claims.
- **"M152's 11 certificates PASS also under M155/1", "controls 83/83, 58/58":** reproduced (verdict 3).
- **"Rows 3-8 not started; they need format extensions":** a scope statement, accepted as such.
- **§3.2 closing patterns** (subset lifts, structure before lifting, split on leading factors, `strip_units`):
  observations. They are consistent with what I saw. Every finite system of mine closed with one Singular `std` over
  $\mathbb Q$ in at most 9 s. For $R=1$, for $R=2$ with $W^2\ne1$, and for type (iii) I first did unit pivots; without
  them, `std` stalled for $R=1$ and type (iii).

## Errors and overstatements

1. **`result.md` l. 114** ("The leading equations give X73's three residues; nothing outside X73's table appears")
   is wrong. The same claim appears at l. 128 ("the three residues $T$ now come out of the leading equations") and in
   `cert/alt3_first_exponent.json` `case_split` ("the remaining $R_1-R_2$ and $W_{11}$ leave X73's three residues").
   - From my own equations: with $M_0=-2X_0$ and $\omega_F=10W_0^2-40X_0^2$, the lowest $W_{11}$ coefficient is
     $-\tfrac1{64}X_0^2W_0(2X_0-W_0)(2X_0+W_0)(64X_0^2-16W_0^2-29)$ (`review/w11_leading.txt`).
   - The lowest-order equations of all twelve residuals, eliminated to $(X_0,W_0)$ with $\delta X_0\ne0$
     (`review/residues_III.py`), have four families:
     - $W_0=0$, $(9X_0^2+1)(583X_0^2-5)=0$;
     - $16W_0^2=64X_0^2-29$ with $57904X_0^2+3711=0$;
     - **$W_0=\pm2X_0$ with $154X_0^2+1=0$**, i.e. $S=4$, $T=-154$, $\omega_F=0$.
   - The last family is not in X73's table (addendum: because the raw $W_{11}$, lowest coefficient $\pm116X_0^3$
     there, excludes it; M146's set carries $W_{11}$ only through $D_e$; M157 REVIEW). The certificates are unaffected: `alt3_finite.json` splits on exactly
     this factor and closes $W_0=\pm2X_0$ at $p^{-2}$, and my closing confirms it.
   - The correct statement: "the leading equations leave X73's three residues and the branch $W_0=\pm2X_0$
     ($T=-154$, $\omega_F=0$), which the next order excludes."
2. **`result.md` l. 111 and l. 39** say "$W_0=\pm2X_0$ ($c$ or $d$ vanishes at the place)". More precisely, the
   $p^{-1}$ coefficient of $c$ (or $d$) vanishes, so one Frenet quadrupole has no pole there. The function itself need
   not vanish.
3. **`result.md` l. 33-34**: "X75's $g$ factors reappear exactly when only the rows $\{R_0,R_1,C_3,W_{11},D_a\}$ are
   used". But §3.1 attributes $(2\rho-3)(6\rho^2-10\rho+3)$ to a different subset $\{R_1,R_3,C_3,W_{11},D_a\}$, so no
   single subset gives all of X75's factors.
4. **`lemma_addendum.md` l. 102**: "$D(p)=p\Phi$" should read "$D(p)=p^{1+\kappa}\Phi$".
5. **`FORMAT_M155.md` §3, last bullet**: the soundness argument lists the steps that keep "vanishes at the actual
   point". It does not exclude `normalize`/`dilation`, which the checker allows in first-exponent charts and which
   break the conclusion when $\rho$ has nonzero weight (verdict 3, X1).

## Relation to the graph

- **[c398917b] (R5) for algebraic orbits.** This is new evidence for two of its steps, which were exact units
  checked mod primes, with a reality argument for alt. 3.
  - alternative 1 at $h_F\ne0$ (X75 verdict 5);
  - alternative 3 (X75 verdict 4).

  Nothing contradicts the fact. Proposed text (new evidence line):

  > [exact | ACCEPTED] Machine-checked leaves (M155): at a type-(i) pole with $h_F\ne0$ (bounded spin $R=1,2$;
  > square-root spin $R=4/3,2$) and at a type-(iii) pole (every residue), no place of a $D$-invariant curve exists,
  > over $\mathbb C$, at all fourteen constants with $\delta\ne0$. Twelve certificates in format M155/1 (M152's
  > place lemma with clauses T, twisted jets, and P, first exponent outside a semigroup with $D(p)=p^{1+\kappa}\Phi$;
  > `swarm/M155/lemma_addendum.md`) PASS `swarm/M155/check.py`. The referee re-derived every equation (own engine
  > from the M146 row files), every first-exponent eliminant (bounded $R=1$: $(\rho-2)(35\rho^2+4)$; $R=2$:
  > $\rho(\rho-1)(2\rho+1)$; square-root $R=4/3$: $\langle\rho-3,W^2-1\rangle$; square-root $R=2$: $W^2\ne1\Rightarrow
  > \rho\in\{2,3\}$, $W^2=1\Rightarrow\rho\in\{2,3,3/5\}$; type (iii): $\rho=5$) and every closing (unit ideals over
  > $\mathbb Q$) independently. Hand inputs: [58f63063]'s spin values and type-(iii) normal form, the Hensel choice of
  > the uniformizer, the dilation $X=1$ (checked: the rows are weighted homogeneous), $W^2=1\Rightarrow W=\pm1$, and
  > the link from each first-exponent certificate to its finite chart. This replaces X75's referee's modular checks
  > for alt. 1 ($h_F\ne0$) and for alt. 3's spinning end, and X75's reality argument for alt. 3. The full row set is
  > stronger than X75's first-exponent tables (no $r=3/2$; only $W^2=1$ keeps the exponent $3/5$). Files:
  > `swarm/M155/result.md`, `swarm/M155/cert/`, `swarm/M155/check.py`, `swarm/M155/lemma_addendum.md`. Verdicts:
  > `swarm/M155/REVIEW.md#Verdicts`.

- **[58f63063] the pole table.** It is input to rows 1-2, not re-derived. **[The note below is WITHDRAWN per M157
  REVIEW (see the addendum); do not merge it.]** Proposed note, as first written:

  > Note (M155 REVIEW): at a type-(iii) pole the full leading $W_{11}$ coefficient carries the factor $S-4$
  > ($z_0=\pm2$, one Frenet quadrupole without pole), which X73 (`curvature_ends.md` l. 78, "$z_0(29T+16S-64)=0$")
  > and M137 (`a_proof.md` l. 67, U1 vertex) do not list. At $S=4$ all lowest-order equations hold with
  > $(\lim k/x^2,\omega_F)=(-154,0)$. M155's `alt3_finite.json` (ACCEPTED) excludes this branch at the next order,
  > and indeed every type-(iii) place, so the three listed pairs are correct for actual places.

- **M152's checker (ACCEPTED in M152 REVIEW).** Unchanged by M155, which works in a copy. M155/1 closes M152's three
  leftovers, and my reruns confirm M152's behaviour under M155/1. The two new holes (X1, X2) are in M155's new
  first-exponent rules only.

## Open questions

1. **[WITHDRAWN per M157 REVIEW, answered there by its verdict 4: M137's U1 faces cover cancelling quadrupoles at
   $m\le1/2$; see the addendum.]** **The small Frenet quadrupole at $m=1/2$.** Does the classification behind [58f63063] (X73 `curvature_ends.md`;
   M137 `a_proof.md`, families U1/U2 with U2 stated for $m>1/2$) cover a pole with $x\sim Xk^{1/2}$ at which one
   Frenet quadrupole cancels? Two cases:
   - at the vertex $q=1/2$ this is $S=4$ above;
   - more generally, a small quadrupole at $m\le1/2$.

   Row 2 needs only $x,\ell,w=O(t^{-1/2})$ and covers $S=4$. But the completeness of the pole-type list itself
   (types (i)-(iii)) is an input of rows 1-2 and of (N).
2. **A certificate for the pole table.** Can [58f63063]'s case split (orders $m$, $d$, $q$, small components) be
   certified in the same format, by Newton-polygon faces as first-exponent charts with rational exponents? That is
   the largest remaining hand input of rows 1-2.

## What it answers

- **The brief.** It asked for the certificates still missing in M152's format, beginning with what was only modular
  (rows 1-2), plus M152's checker leftovers. Rows 1-2 and the leftovers are done; rows 3-8 are not (time and format).
- **The premise** was right. These were the steps of [c398917b] that rested on primes and on a reality argument.
  They now rest on exact certificates over $\mathbb C$, re-derived independently.
- **The round's aim** (R17: make (N)'s proof understandable, simpler, ready to formalize). Two contributions:
  - Rows 1-2 are now in a uniform, machine-checkable form with a small written lemma (clauses E, T, P, C). That is
    the "ready to formalize" part.
  - Clause P turns X75's ad hoc first-exponent tables into one rule. The first exponent outside a semigroup must
    make all minors of the first variation vanish, $g(\rho)$ is in the ideal, and its rational roots are checked.
    That is a simplification.
- **What remains for (N)'s algebraic core:**
  - rows 3-8 ([a5f03b8f], [1acb4528]/[0d12eb98], [90f798f4], [866bc8b6], the arclength lemma);
  - the pole table [58f63063] itself, which is still a hand input. It deserves a certificate (open question 2), but
    no longer because of a gap (open question 1 is withdrawn; addendum).

## Tools and techniques

- **Clause P with formal jets** (exact formal order with the jets as independent symbols, then first variation and
  minors). It applies to any Puiseux-exponent exclusion, and it is better than indicial tables. The lane's lesson
  (lemma remark 2) is worth keeping: valuation bounds alone give $0=0$ when spurious poles cancel only as polynomials
  in the jets.
- **Twisted jets** remove the divisions by $c,d$ from the rows. The minimal clearing exponents are small: rows
  $(0,0,g)$, $D_u,D_v$ $(1,1,1)$, $D_e$ $(2,2,2)$.
- **Independent equation comparison.** Dumping the checker's equations at an `open` step (`M155_DUMP`) and comparing
  them with a second engine took a few seconds per certificate. My engine (`review/engine.py`, `fe.py`, `finite.py`)
  computes in scaled series with per-object precision and is about 300 lines. It could serve as the standard second
  engine for future certificates of this format.
- **Unit pivots with monomial slopes before `std`.** In my own closings Singular's `std` on the raw systems stalled
  (bounded $R=1$, type (iii)). After unit pivots, with $x_0,w_0$ kept for type (iii), each took seconds. This matches
  the lane's §3.2.

## Important

1. **The checker fails open in two new rules** (verdict 3, X1, X2), though no certificate uses them.
   - X1: `normalize`/`dilation` in a first-exponent chart with $\rho$ of nonzero weight PASS a wrong exponent
     conclusion.
   - X2: a first-exponent branch closed by `identity` PASSes without an exponent test.
   - Close both before any further certificate uses M155/1: forbid them in first-exponent charts, or require weight
     0 for $\rho$. Add my probes to the controls.
2. **[WITHDRAWN per M157 REVIEW; see the addendum.]** **[58f63063]'s type-(iii) derivation omits the branch $S=4$.** X73 and M137 write $W_{11}$'s leading equation
   without the factor $S-4$. That factor belongs to a cancelling Frenet quadrupole, and M137's U2 family treats such
   quadrupoles only for $m>1/2$. At $S=4$ ($W_0=\pm2X_0$) the leading equations hold with $(T,\omega_F)=(-154,0)$,
   which is outside the listed pairs.
   - M155's ACCEPTED `alt3_finite.json` excludes it, and in fact all of type (iii). So no accepted conclusion changes,
     but the fact's derivation should cite M155 for this branch.
   - Whether the pole-type classification covers small Frenet quadrupoles at $m\le1/2$ in general is open (open
     question 1).
3. **Text corrections** in `result.md` (errors 1-3), `lemma_addendum.md` l. 102 and `FORMAT_M155.md` §3 (errors 4-5).

## Next steps

1. **A short continuation** (about 30 min): fix X1/X2 (and X3/X4) in `check.py`; add the probes to
   `controls_m155.py`; correct the texts; rerun the 12 certificates.
2. **Certify the pole table** [58f63063] (open question 2). The case split of rows 1-2, with its orders and small
   components, is now the largest unchecked input of the alt-1/alt-3 leaves. M137's parametric faces are a natural
   generator.
3. **Rows 3-8** as the lane assessed:
   - quotient symbols and a valuation argument for [a5f03b8f];
   - exponent intervals for [90f798f4].

   The same second-engine comparison should be standard for each new certificate.

## Reproduction (from the repository root; cores 0-11)

| What | Command | Time | Transcript (`review/`) |
|---|---|---|---|
| all 12 certificates | `swarm/sw run M155 swarm/M155/check.py swarm/M155/cert/<file>.json` (each) | 1.1-11 s each | `check_all12.txt` |
| lane's controls, 12 certificates | `swarm/M155/work/run_final.sh`'s controls line, with `alt1_R2_sqrt_finite_W0m1.json:R1_W12:ti*c^3` added | minutes (not timed) | `controls_m155_rerun.txt` (61 ok) |
| M152's controls on the new checker | `controls_m152_copy.py` (paths to M152's directory, M155's `check.py`), on a copy | minutes (not timed) | `controls_m152_rerun.txt` (83 ok) |
| M152's referee exploits | `swarm/sw run M155 swarm/M152/review/exploits.py swarm/M155/check.py swarm/M152/cert <dir>`; the same with `exploits2.py` (`<dir>/qwrong.txt` from `swarm/M152/review/exploits2_qwrong.txt`) | 5 s, 3 s | `m152_exploits_rerun.txt`, `m152_exploits2_rerun.txt` (20 FAIL) |
| my probes | `swarm/sw run M155 swarm/M155/review/exploits_m155.py swarm/M155/check.py swarm/M155/cert <dir>` | a few minutes (not timed) | `exploits_m155.txt` |
| independent re-derivation | `swarm/M155/review/run_review.sh` (twisted rows, first-exponent equations and eliminants, finite equations, comparison with the checker, closings) | 3-4 min (12:46-12:49) | `rederive.txt` |
| dilation weights | `swarm/sw run M155 swarm/M155/review/dilation_check.py` | 1 s | `dilation_check.txt` |
| $W_{11}$ at type (iii) | `swarm/sw run M155 swarm/M155/review/w11_leading.py` (after `finite.py III prec`) | 1 s | `w11_leading.txt` |
| $D_a$ at $t^0$ with $X$ free | `swarm/sw run M155 swarm/M155/review/fe.py Rgen` | 1 s | `fe_Rgen.json` |

**Regenerable data.**
- `review/piv_R1.json` (33 MB) is in `scratch/M155_review/` (sha256 174106d5…8730). It is regenerated by
  `pivot.py R1 hyp=dl units=dl`.
- The other `fin_*`, `fe_*`, `piv_*` files in `review/` are below 1 MB. They are my equations, cited above as
  evidence.

## Addendum (round 18): M155-a, commit 4534478

Referee: the same, 7 Dec 2026, 16:30-16:50, cores 0-3, 1 GB. Lane state: commit 4534478, `check.py` sha256
9d47237d…. The texts and code I read are the diff 986ed87..4534478 and `swarm/M157/REVIEW.md`. New scripts and logs
are in `review/` with the prefix `addendum_` and in `exploits_m155a.py`.

**Summary.**
- **X1-X4 now fail closed.** Each fails at its new rule, not at a later step. My nine probes behave as required on
  the committed checker. My seven new probes N1-N7 also behave as required: four are rejected at the right rule, and
  three are legitimate and PASS, so the new rules are not too strict.
- **No regression.**
  - The 12 certificates PASS.
  - The lane's controls are 70/70 `[ok]` with all 12 certificates. The lane's 67 is for 11 distinct certificates;
    `W0m1` adds three.
  - M152's 11 certificates: ALL PASS.
  - M152's 20 referee exploits FAIL for the same reasons as before.
- **The corrected texts are right** (errors 1-5). There is one cosmetic leftover.
- **The checker's grade changes from "accepted in outline" to ACCEPTED** (verdict 3).
- **Withdrawn per M157 REVIEW:**
  - Important 2;
  - open question 1;
  - the proposed note on [58f63063] (do not merge; R17's merge already followed M157);
  - the summary bullet that X73 and M137 "omit the factor".

  The places are marked in the text above.

### W. What is withdrawn, and why (my mistake)

- I treated the residual that the certificates call `W11` as the raw row $W_{11}$. It is M146's cleared $D_e$
  residual (`field.txt`, `poly D_e`).
- M157 shows that $32D_e=c\,d\,t\,W_{11}$ modulo the $C_3$ (= $D_u$) residual. So the lowest coefficient of $D_e$
  carries X88's pivot $c_0d_0=(4X_0^2-W_0^2)/4$ (at $M_0=-2X_0$), and that pivot vanishes exactly at $W_0=\pm2X_0$.
- The raw $W_{11}$ has lowest coefficient $2X_0^4W_0(29T+16S-64)$. I checked the arithmetic: at $S=4$, $T=1/X_0^2$
  it equals $\pm4X_0^5\cdot29/X_0^2=\pm116X_0^3\ne0$. So $S=4$ is excluded at the lowest order, as [58f63063]
  says, and X73 and M137 omit nothing.
- **Error 1 stays,** but only as a statement about M155's own residual set. With $W_{11}$ present only through
  $D_e$, the leading equations do admit $W_0=\pm2X_0$ ($T=-154$, $\omega_F=0$). `alt3_finite.json` closes that
  branch at $p^{-2}$. The certificates were never affected.
- Open question 2 (a certificate for the pole table) is still worth doing, but not because of a gap.

### A1. The fixes in `check.py` (+20 lines)

- **X1.** `fe_weight_ok` is called in the `normalize` step and in the `dilation`/`normalize` split. It runs before
  the other checks. In a first-exponent chart it requires `weights[rho]` to be 0, and a missing weight counts as 0.
  - This is the right rule. With $\rho$ of weight 0 the rescaled point has the same $\rho$. Every root of $g$ is
    then a statement about the true first exponent. The other leading symbols may move, and the conclusion does
    not see them.
  - FORMAT §3 now gives exactly this argument.
- **X2.** `identity` is rejected at any depth of a first-exponent tree (`need(op == "unit" or kind !=
  "first_exponent")`). That covers the root (N5) and nested branches (X2).
  - `unit` is still allowed, which is sound: a unit ideal means the branch is empty.
  - `open` still gives no PASS.
  - Laurent charts keep M152's semantics (N7).
- **X3, X4.** A symbolic leading value may not be one of the 14 constants, and may not occur in an earlier series'
  leading value. Since every series is checked against all earlier ones, every pair is covered.
  - A leading value that is an inverse symbol is caught by the existing freshness rule (N6).
  - A jet, an amplitude or $\rho$ was already rejected.

### A2. Probes (`review/addendum_exploits_m155.txt`, `review/addendum_exploits_m155a.txt`)

| Probe | Required | Result |
|---|---|---|
| X1 `normalize` $W\to1$ with $\rho$ of weight 1 | FAIL | FAIL at the weight rule ("must be 0") |
| X2 first-exponent branch closed by `identity` | FAIL | FAIL "identity closes no branch of a first-exponent chart" |
| X3 two series share the leading symbol $W$ | FAIL at a chart rule | FAIL "leading value W is shared with another series" |
| X4 leading value is the constant `hF` | FAIL at a chart rule | FAIL "leading value hF is a constant" |
| X5 $t=q^{10}+q^{31}$ (beyond every declared coefficient) | PASS (sound) | PASS |
| X5b $t=q^{10}+q^{13}$ | FAIL | FAIL, field equation $D(t)-D_t$ at $v=13$ |
| X6 `D_shift` $-0.5$ | FAIL | FAIL "must be an integer" |
| X6b `D_shift` 0 with $D(p)=-Mp/2$ | FAIL | FAIL, field equation at $v=1$ |
| X7 duplicated minors row via `lincomb` | PASS (sound) | PASS |
| **N1** X1 through the `dilation` *split* (not the step), $\rho$ of weight 1 | FAIL | FAIL at the weight rule |
| **N2** `normalize` $W\to1$ with $\rho$ of weight 0, the lane's closing ($\Gamma=\langle1,3/5\rangle$) | PASS | PASS |
| **N3** the same with $\rho$'s weight left out (default 0) | PASS | PASS |
| **N4** N2 with $\Gamma=\langle1\rangle$ | FAIL | FAIL, root 3/5 outside $\langle1\rangle$ |
| **N5** `identity` at the root of `alt1_R2_first_exponent.json` | FAIL | FAIL "[root] identity closes no branch…" |
| **N6** leading value = the inverse symbol `iW` | FAIL | FAIL, inverse symbol `iW` not fresh |
| **N7** `identity` (target 1) in the Laurent chart `alt1_R2_finite.json` | PASS (M152 semantics) | PASS |

The lane's controls X1-X7 in `controls_m155.py` rebuild my probes faithfully: same constructions, same expected
reasons. They are all `[ok]` in my rerun.

### A3. Regression (`review/addendum_controls_m155.txt`, `review/addendum_m152_regression.txt`)

- **Lane's controls.** `controls_m155.py --certs` with all 12 certificates: 70/70 `[ok]`, CONTROLS OK, 3 min 9 s.
  - All 12 certificates are "as is: PASS".
  - The lane's 67 lacks only the three controls of `alt1_R2_sqrt_finite_W0m1.json`.
- **M152's referee exploits.** `swarm/M152/review/exploits.py` and `exploits2.py` against the M155-a checker: 20/20
  FAIL. Sorted, the FAIL reasons are identical to my first run; the only differences are in truncation width.
- **M152's certificates.** All 11 M152 certificates under the M155-a checker: ALL PASS, 2 min 15 s.
- I did not rerun M152's 83 controls. The fixes touch only first-exponent charts and leading values, and M152 has
  neither. The lane reports 83/83 (`work/controls_m152_final.txt`).

### A4. The corrected texts

- **Error 1, all places.** The M155-a section, §0, §1.5 (the row-2 table and the dictionary paragraph), §2 (the
  [58f63063] row) and the `stratum`/`case_split` of `cert/alt3_first_exponent.json` were corrected.
  - The new text: the leading equations leave X73's three residues and $W_0=\pm2X_0$ ($S=4$, $T=-154$,
    $\omega_F=0$). The next order excludes that branch at $p^{-2}$. It is not in X73's table because the raw
    $W_{11}$ excludes it (lowest coefficient $\pm116X_0^3$). M146's set carries $W_{11}$ only through its cleared
    $D_e$, whose leading coefficient has the pivot $c_0d_0$.
  - Correct. It is the wording M157 REVIEW asks for.
  - The text fields of `alt3_first_exponent.json` are not checked by `check.py`, and the certificate still PASSes.
- **Error 2.** "the $p^{-1}$ coefficient of $c$ or of $d$ vanishes (one Frenet quadrupole has no pole there; the
  function itself need not vanish)". Correct: at $M_0=-2X_0$, $c_{-1}=(2X_0+W_0)/2$ and $d_{-1}=(2X_0-W_0)/2$.
- **Error 3.** The two subsets now give their two factors, and no single subset gives all of them. This is correct
  as a reading of §3.1. The attributions themselves stay CLAIM (verdict 6).
- **Error 4.** `lemma_addendum.md` l. 102 now reads $D(p)=p^{1+\kappa}\Phi$. Correct.
- **Error 5.** FORMAT §3 now has the new rules. It also says that `normalize`/`dilation` do not keep "vanishes at
  the actual point" and are sound only at $\rho$-weight 0. Correct.
- **Cosmetic, not an error.** `cert/alt3_finite.json`'s `case_split` still cites `alt3_first_exponent.json` as
  "PASS, all residues". "All leading data" would match the corrected first-exponent text. No conclusion depends on
  it.

### A5. The checker's grade: ACCEPTED

- Verdict 3 was "accepted in outline" only because of the fail-open rules X1 and X2, and because X3/X4 had no
  chart rule.
- All four are now closed at their own rules. Seven further probes find no new opening and no over-strict rule.
- No certificate, control or M152 exploit regressed.
- The checker "M155/1" at commit 4534478 is **ACCEPTED**. My other verdicts are unchanged:
  - clauses T and P: ACCEPTED;
  - rows 1 and 2: ACCEPTED;
  - the proposed evidence line for [c398917b]: stands.

### A6. Reproduction (from the repository root; `SW_CORES=0-3 SW_MEM_GB=1`)

| What | Command | Time | Transcript (`review/`) |
|---|---|---|---|
| my 9 probes, fixed checker | `swarm/sw run M155 swarm/M155/review/exploits_m155.py swarm/M155/check.py swarm/M155/cert <dir>` | about 1 min | `addendum_exploits_m155.txt` |
| new probes N1-N7 | `swarm/sw run M155 swarm/M155/review/exploits_m155a.py swarm/M155/check.py swarm/M155/cert <dir>` | about 1 min | `addendum_exploits_m155a.txt` |
| lane's controls, 12 certificates | `swarm/M155/work/run_final.sh`'s controls line plus `alt1_R2_sqrt_finite_W0m1.json:R1_W12:ti*c^3` | 3 min 9 s | `addendum_controls_m155.txt` (70 ok) |
| M152's exploits and certificates | `exploits.py`, `exploits2.py` as in the first table; `swarm/sw run M155 swarm/M155/check.py swarm/M152/cert/*.json` | 10 s; 2 min 15 s | `addendum_m152_regression.txt` |
