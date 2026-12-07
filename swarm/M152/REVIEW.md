# Review of M152 (S2-5): one place lemma, one certificate format, one checker

Referee, 7 Dec 2026, cores 0-7. I read `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `lemma.md`, `FORMAT.md`,
all of `check.py`, `controls.py`, `gen/curve_series.py` and the head of `gen/curve_ii.py`, and every certificate
header. My scripts and transcripts are in `review/`; the index is at the end. Nothing in `swarm/M152/` outside
`review/` and this file was changed.

**Summary.**
- **The decisive result holds.** `cert/curve_ii_full.json` is an exact proof over $\mathbb Q$ that a $D$-invariant
  curve in $Z$ has no pole of $k$ of type (ii), for all constants with $\delta\ne0$. It **assumes** the type-(ii)
  normal form: $\nu(t)=2$, $\nu(Dp)=0$, $c-d$ bounded, from [58f63063] and X75's arclength lemma. I re-derived its
  closing steps in Singular and all 88 of its coefficient equations in Singular. Without any step of the
  certificate, the branch $h_F=0$ ($x_0=0$) is the unit ideal modulo two primes. The branch $x_0\ne0$ is the unit
  ideal modulo two primes after the checker's pivots. **ACCEPTED** in that scope.
- **Two statements about earlier work are wrong.**
  - X75 closed alternative 2 exactly over $\mathbb Q$. Only X75's referee's second engine worked modulo primes. So
    the lane's certificate is the first exact *independent* derivation, not the first exact one.
  - The certificate does not regenerate [58f63063]'s type (ii). It uses it as an input.
- **The checker does not fail closed in five ways.** I wrote wrong certificates that it passes
  (`review/exploits.txt`). None of the eleven certificates uses these holes; I checked each one. So all eleven
  verdicts stand. The checker must be fixed before M146-a, M148-a or X89-a rely on it.
- **"X75's cubic is not found in the canonical chart" is wrong.** The cubic is the lowest $t$-coefficient of
  $R_2-R_1/t$, with the rows evaluated at the true jets, modulo the first display, level two and their derivatives.
  This is exact (`review/cubic.txt`).
  - The lane evaluated the rows in chart form. There $s_2=A-\eta$ differs from the true jet $Dv+v^2$ by the $Dv$
    residual, which has a pole at such a place (and the higher jets by more residuals). That pole hides the cubic.
  - No row outside the eight canonical rows is involved: X75's W30 and W31 are the sum and the difference of W12 and
    W21.
- **The lemma is correct as written.** It is short and ready to formalize. Its table of which leaf uses which clause is a plan; only clauses S, C and R are exercised.

## Verdicts

### 1. No type-(ii) pole, all constants with $\delta\ne0$ (`cert/curve_ii_full.json`; contains `cert/curve_ii_alt2.json`)

**Statement.** Let $S\subset Z$ be an irreducible $D$-invariant curve with $D\ne0$ on $S$, at fixed complex constants
with $\delta\ne0$. Suppose a place of $S$ has the type-(ii) normal form:
- a uniformizer $p$ with $t=-p^2/4$;
- $D=V(p)\,d/dp$ with $V(0)=1$;
- $x=a+\delta t/2$ and $c-d$ in $\mathbb C[[p]]$.

Then the Laurent coefficients of the field residuals $Da,Dv,D\eta$ and of the eight rows (jet form), through relative
order 7, have no common zero. So no such place exists. The pivots turn $h_F$ into $2x_0^2$, and
`curve_ii_alt2.json` (hypothesis $h_F\ne0$) is the branch $x_0\ne0$, normalized to $x_0=1$.

**Grade: ACCEPTED (exact)**, with the scope below.

**Scope.**
- All complex constants with $\delta\ne0$, $h_F$ included. There are no guards besides $\delta\ne0$, and the
  branches $W_0=0$ and $q=0$ are closed.
- **Hand inputs**, recorded in `case_split`, `ramification` and `D_form`:
  1. The trichotomy of poles, which is trivially exhaustive.
  2. The normal form. $\ell^2/k\to-1$ and bounded torsion come from [58f63063] (ACCEPTED). $\nu(t)=2$ and
     $\nu(Dp)=0$ come from X75's arclength lemma (X75 REVIEW verdict 2, ACCEPTED). The sign of $p$ is chosen.
- This is X75's theorem "alternative 2 is impossible at all profile constants", proved again in another chart and
  engine. It is not a regeneration of [58f63063](ii), because the normal form is an input.

**Evidence** (all reruns on a copy in the scratchpad):
1. **Rerun.** `SW_CORES=0-7 swarm/sw run M152 <copy>/check.py <copy>/cert/*.json`: ALL PASS in 3 min 39 s. The
   two type-(ii) certificates take 102 s each (`review/check_all_rerun.txt`).
2. **Header audit**, which the checker does not do (see verdict 2; `review/headers.py`, `review/headers.txt`):
   - The chart is the normal form above, with $c+d=V/p+x$ (from $Dt/t$), $u=Dc/c-\sigma$, $v=Dd/d+\sigma$ and
     $\eta=Du+u^2-A$.
   - The residuals are exactly the eight rows and $Da,Dv,D\eta$. The field checks cover $t,c,d,u$, so all seven
     components of $D$ enter.
   - The constants are the 14 of the statements, and the only hypothesis is $\delta\ne0$.
3. **Probe** (`review/probe_checker.py`, an instrumented copy of `check.py` that only adds hooks).
   - Every inverse symbol is fresh and distinct at every step.
   - Every `gcd` is over polynomials in one common variable:
     - $\omega_F$: degrees 10 and 32 ($W_0=0$);
     - $W_0$: degrees 16, 24 and 32 ($q=0$);
     - $W_0$: degrees 408 and 509 ($q\ne0$).
4. **Closing steps in Singular** (`review/closing_singular.py`, transcript `review/closing.txt`), from the equation
   sets the checker holds at those steps:
   - **$x_0=0$:** $\sum$ cofactor $\cdot$ generator $=1$.
   - **$x_0=1$, $W_0=0$:** $\mathrm{Res}_{\omega_G}$ gives univariate polynomials of degrees 10 and 32 in $\omega_F$,
     with gcd 1.
   - **$q=0$:** degrees 16, 24 and 32 in $W_0$, with gcd 1.
   - **$q\ne0$:**
     - $\mathrm{Res}_V(F_2,Y_{3P})$ is divisible by $q^2$, and $\mathrm{Res}_V(F_2,Y_{34})$ and
       $\mathrm{Res}_V(F_2,Y_{45})$ by $q$. These are exactly the certificate's `divide` steps.
     - $\mathrm{Res}_U$ gives degrees 408 and 509 in $W_0$, with gcd 1 (97 s).
5. **The equations, in another engine** (`review/type2_singular_jet.sing`, 361 s; comparison
   `review/compare_type2_jet.txt`). My own Singular derivation (own series code: uniform relative precision 8,
   Newton inverses, Horner evaluation) computes the jet-form rows with the chart above. All **88 of 88** coefficient
   polynomials equal the checker's exactly. The 32 field-identity coefficients are zero, and the nominal valuations
   equal the certificate's `orders`.
   - Like the certificate, it takes $r_2=A+\eta$ and $s_2=A-\eta$ and the true recursion above them. $r_2$ is then
     the true jet $Du+u^2$ (definition of $\eta$). $s_2$ differs from the true $Dv+v^2$ by the residual
     $D(v)-D_v\in I(S)$, so the rows used are still in $I(S)$, and the $Dv$ coefficients are equations anyway.
     Sound on a curve; at a $D$-regular place the same choice hides the cubic (verdict 5).
6. **Modulo primes** (`review/closing.txt`, `review/full_modp.txt`).
   - The checker's post-pivot system of the branch $x_0=1$ (58 equations, $\delta\ne0$, $W_0$ not split) is the unit
     ideal modulo 32003 and modulo 65521. So is the final system of the branch $W_0\ne0$ (Singular std, 9 s).
   - **Branch $x_0=0$ with no step of the certificate:** the unit ideal modulo 32003 and 65521. This uses
     - my own equations (item 5);
     - my own dilation split: all 72 nonzero equations are weighted homogeneous for the dilation weights
       (`review/homog.py`), so $x_0=0$ allows $\delta=1$;
     - my own unit pivoting over $\mathbb Q$ (`review/own_pivots.py`, Markowitz order, 27 pivots, 26 generators
       left in 5 variables);
     - a Singular std (0 s).
   - **Branch $x_0\ne0$ without the certificate's steps: not decided.**
     - My own pivoting leaves 4.7-16 MB of generators, or, with only $\delta=1$, 39 generators in 12 variables.
     - Singular std ran out of my limits (900 s), and msolve reached 3.3 GB before I stopped it.
     - X75 met the same wall (a "rational standard-basis attempt reached a 180-second limit"), and so did the lane.
       That is why both split on $W_0$ and close with resultants.
     - So this branch rests on the checker's pivots (read line by line; their result is the unit ideal mod $p$) and
       on my recomputation of every closing step (item 4).
7. **Row perturbations** (`review/row_perturb.sh`, `review/row_perturb.txt`). Seven perturbations of my own, each
   one monomial of the polynomial's (R2) weight, in five rows, in `D_e` and in `A`. Five FAIL: three at the stored
   lift of $x_0=0$, `D_e` at a pivot whose coefficient stops being a unit, `A` at the field identity for $D(u)$.
   Two PASS, and a PASS is correct there:
   - $\omega_Fa^{10}$ in $R_7$. $a$ has valuation $\ge0$, so this changes $R_7$ only from $p^0$ on; the certificate
     uses $R_7$ only through $p^{-3}$.
   - $h_Fc^2d^2a^2$ in $R_6$. It changes $R_6$ only from $p^{-4}$ on, so not the pivots $R_6[-7],R_6[-6]$. The
     certificate uses $R_6[-4],R_6[-2],R_6[-1]$ only in the branch $x_0=0$. There the pivots turn $h_F$ into
     $2x_0^2=0$ (`result.md` l. 48), and every coefficient of the perturbation carries the factor $h_F$. So the
     generators the stored lift uses do not change. I verified this with the probe (`PROBE_MUTATE_ROW`): the raw
     $R_6[-4..-1]$ change, and they still differ after the common pivots, but at the lift of $x_0=0$ all generators
     are identical with and without the perturbation. No hole is involved.

   This confirms the lane's own note (`result.md` l. 152-160): a branch closed by recomputation notices a row
   perturbation only at a later stored datum, or not at all if the perturbed system is still inconsistent. That
   costs no soundness, because every generator is recomputed from the rows. It does mean that row perturbations
   test only the stored data, and S2-6 should count recomputed and stored closings separately, as the lane says.

**A cross-check with X75.** The factor $q=160U^2-1262U+2491$ that the certificate splits off is X75's first gcd
factor in `alt2.md`. X75 has $U=\omega_F+\omega_G-Z/2$, $V=\omega_G+Z/2$, and the lane $U=\omega_F+\omega_G+2W_0$,
$V=\omega_G-2W_0$; they match for $Z=-4W_0$. The same spurious factor turns up in two independent charts.

### 2. The checker (`check.py`; `FORMAT.md`, "M152/1")

**Claims** (`result.md` l. 16-20, `FORMAT.md` l. 3-8): it is independent of the generators, does no search, and
fails closed ("anything unknown is an error").

**Grade: accepted in outline.**
- It is **independent**: it imports only the standard library and python-flint. It has its own parser and its own
  series class.
- It does **no search**, and the recomputations are marked.
- Its series arithmetic implements Lemma C1 correctly. I read `Ser` line by line, and verdict 1 item 5 reproduces
  its output exactly.
- It **fails closed against perturbed stored data and perturbed rows**: the lane's controls and mine.
- It does **not** fail closed against wrong step semantics or a wrong header. `review/exploits.py` builds wrong
  certificates from `dreg_a5f03b8f_first.json`, and `check.py` **PASSes** these (`review/exploits.txt`):
  1. **`gcd` over different variables.** It checks that each input is univariate, but not that they share the
     variable. $\gcd(X_1-1,X_2-2)=1$ "closes" a consistent system (`check.py` l. 794-803, test at l. 800).
  2. **Inverse symbols** are not checked to be fresh or distinct:
     - for the top-level `nonzero` (l. 966-968: no check at all);
     - in `split` (l. 866-869, which checks the equations but not the other hypotheses);
     - in `nonzero_divisor` (l. 709-717, which checks the hypothesis polynomials but not the equations).

     Two consistent hypotheses $h_F\ne0$ and $-h_F\ne0$ that share one inverse give a "unit identity"
     (`shared_inverse_symbol`). One hypothesis $h_F\ne0$ whose inverse is the chart symbol $a_0$ "proves" the false
     relation $h_Fa_0=1$ (`inverse_is_chart_symbol_single`). `define` (l. 699-703) likewise ignores the inverse
     symbols when it checks that a variable is fresh.
  3. **Residuals** may be any expression (l. 575-618): `T/T` passes as a residual, which gives $1=0$.
  4. **The `constants` list is taken from the certificate.** Declaring the chart symbol $a_0$ a constant changes
     $D(a)$ and still passes.
  5. **Field identities are optional, and the chart is trusted.** The certificate chooses `field_check`. A wrong
     $D(T)$, or a chart with $u=0$, passes if those checks are left out. The static `substitution` is not checked
     to be invertible.

  Items 3-5 are the **header**: what is being proved. Items 1-2 are step soundness. For all eleven certificates I
  checked that none of these occurs:
  - the probe on all eleven (`review/probe_full.txt`: NO PROBLEMS FOUND), for gcd variables and inverse symbols;
  - `review/headers.py` (`review/headers.txt`) for the headers: the constants are the 14 of the statements; every
    residual is a canonical row, a field residual, or (dreg, M148 Prop. 3) a combination of them with polynomial
    multipliers; every static substitution is linear and invertible ($u,v\leftrightarrow s,m$; $\eta=\rho-A$);
  - by reading, the charts and the field checks (verdict 1 item 2; the static charts use no $D$).

  Smaller points: the checker catches only `CheckError`, `KeyError`, `ValueError`, `AssertionError`, so a malformed
  residual such as `D(a) - D_a + 1` ends in an uncaught `AttributeError` (exit 1, no FAIL line); that is closed but
  untidy. `divide` correctly refuses a divisor that is not itself a declared hypothesis.

**What is missing for ACCEPTED.**
- `gcd`: require one common variable.
- Keep one set of used symbols: ring variables in equations, hypothesis inverses and defined variables. Require
  every new inverse or defined variable to be fresh against it.
- Fix the constants to the 14 names of the statements.
- Allow as residuals only:
  - canonical row names;
  - $D(y)-D_y$ for the seven coordinates;
  - their products with monomials in chart symbols (congruence charts);
  - `lincomb`-style combinations with polynomial multipliers.
- Require each of the seven field components to be a field check or a residual.
- Add my exploit certificates to `controls.py` as negative controls.

The fixes are about an hour of work. The chart definitions themselves (the normal form) stay a hand step, and the
format must keep saying so.

### 3. The lemma (`lemma.md`)

I read every proof line by line.

| Clause | Grade | Notes |
|---|---|---|
| Definition of shift; existence of a shift | ACCEPTED | $z^ND\in\operatorname{Der}(\mathcal O)$ for large $N$; $D'\mathcal O\subseteq\mathcal O$ gives shift $\ge-1$. |
| Lemma 0 (a)-(d) | ACCEPTED | (c) as written matches M146's definition with order $k+1$. |
| Lemma 0 (e) | ACCEPTED | The proof uses $D'g\in\mathcal O$ for units $g$. This follows from the stated $D'(z\mathcal O)\subseteq z\mathcal O$: $zD'g=D'(zg)-gD'z\in z\mathcal O$. One line in the proof would help a formalizer. |
| Trichotomy after Lemma 0 | ACCEPTED | At the exact shift $(\bar\partial,\phi)\ne(0,0)$: otherwise the shift is $\ge k+1$ by (b). |
| E (any ramification) | ACCEPTED | The completion argument is right. $\nu'(\sum a_{ij}\beta^iw^j)=\min$ uses a residue basis $\beta^i$ and the distinct classes $j$ mod $e$. $\phi'=\phi\bar\varepsilon^{-k}/e$ is correct. |
| S | ACCEPTED | |
| G | ACCEPTED | The hypothesis $\operatorname{wt}\Phi_i\le w_i+\sigma$ at fixed constants (constants of weight 0) holds for the field at (R2). I checked every term of $D_t,\dots,D_\eta,A$: each is homogeneous of weight $w+1$ with constants weighted as in (R2), the constant part of every term has weight $\ge0$, so the chart-symbol weight is at most $w+1$ (`review/weights.py`, `review/weights.txt`). No certificate uses G. |
| C and Lemma C1 | ACCEPTED | C1 is what `Ser` implements. My uniform relative-precision engine gives the same 88 coefficients. |
| R (i)-(iii) | ACCEPTED | R(iv) is a usage rule ("(iv) is the definition"), not a claim. The checker's guards for R(iii) are right: exact series, no inverse symbol in any coefficient, only the lowest coefficient, lower ones zero. |
| F | ACCEPTED (trivial) | "Only [0d12eb98] 5(a) needs F, and R cannot replace it" is the author's opinion (CLAIM); 5(a) was not attempted. |
| Secs. 7-8 (hypotheses per leaf, leaf → clause) | CLAIM | Only S (static certificates), C (type ii) and R (first step of [a5f03b8f]) are exercised. E is used only as the choice of uniformizer; G and F not at all. |

**Do the pilots use only their clauses' hypotheses?** Yes.
- **Type (ii)** uses C. Its hypotheses are $\dim S=1$, $D\ne0$ (here $V(0)=1$) and the chart. The leading `expect`s
  are S-type comparisons inside C.
- **The static certificates** use S at a place over $K_B$, with weight 0 on the positions and the constants. The
  hypotheses $\nu(y_i)\ge-w_i$ come from M148's hand analysis.
- **The congruence certificate** uses R(iii). Its hypotheses are $D$-regularity and $c,d\in\mathcal O$; then
  $a=c+d-(Dt/t+\delta t)/2\in\mathcal O$. The multiplier $cdt$ clears the inverses.

### 4. Static certificates (clause S)

- **`static_M148_prop2.json`** ([5d4db2d5], M148 Prop. 2): **ACCEPTED**. It reruns, and the lane's controls
  (`controls.txt`) record FAIL for its perturbations; I did not rerun `controls.py`. The identity
  $64t^2T_5-384T_3=-8m^5t^3cd(c+d)$ is M148's (Prop. 2; M148 REVIEW verdict 1), now in the format.
- **`static_M148_prop3_side{1,2}_w{1,2,3}.json`** (M148 Prop. 3, C1-C3): **ACCEPTED** as stated. The certificates
  prove:
  - the leading forms;
  - the pivot on $\rho$;
  - the identity next form $=$ unit $\cdot\Theta$.

  The Newton polygon of (3.5), C4 and the rationality argument remain M148's hand steps, and the certificates say
  so.
- **`static_M146_6.4_scaling.json`**: **ACCEPTED** for what it states, the six leading forms and the first
  constraints of type (iii). The type-(iii) values of $T$ and $\omega_F$ are not covered.

### 5. The $D$-regular pilot ([a5f03b8f], `cert/dreg_a5f03b8f_first.json`) and "the cubic is not found"

- **Level two and X75's first display: ACCEPTED (exact).** The certificate reruns. I also reproduce it in my own
  Singular congruence chart (`review/cubic_congruence.sing`): the lowest coefficient of $cd\,(D(v)-D_v)$ is exactly
  $-L/8$, where $L=\partial S-((4-\omega_F)X^2-3XS+5h_F-h_{FF}-2\omega_Gh_FX)$.
- **"X75's cubic (second display) is not found in the canonical chart" (`result.md` l. 129-141, 233): rejected.**
  - In my Singular reproduction of the lane's computation (`review/cubic.txt`, first part), the chart-form rows (via
    `rows_chart.txt`) behave as the lane says:
    - after the multiplier $(cd)^3$, the lowest coefficients of $R_1$ (at $t^{-2}$) and $R_2$ (at $t^{-3}$) reduce to
      0 modulo $(L,Da)$;
    - the combination that cancels them exactly has order $t^{-1}$, and its next coefficient (454 terms modulo
      $(L,Da)$, with the level-5 constants) does not reduce to 0 modulo $(L,Da,\text{cubic})$.
  - **The rows at the true jets give the cubic** (`review/cubic_truejets.sing`). Evaluate `rows_jet.txt` at the true
    jets $r_{j+1}=Dr_j+ur_j$, $s_{j+1}=Ds_j+vs_j$ ($r_1=u$, $s_1=v$), with the free symbols $c_j,d_j,a_j$. Both are
    elements of $I(S)$.
    - $R_1$ has order $t^{-1}$ and $R_2$ order $t^{-2}$, and their lowest coefficients are not multiples of $L$.
    - All terms with $\delta$ and the level-5 constants are equal in the two coefficients.
    - So $R_2-R_1/t$ (an element of $I(S)$ times a power of $t$) has order $t^{-2}$, with lowest coefficient
      $$8S^3-4XS^2+SX^2-h_FS+2S\,\partial S-X\,\partial S-\partial^2S\qquad(S=c_0+d_0,\ X=a_0,\ \partial S=c_1+d_1,\dots).$$
      With $Da$ ($\partial X=h_F-X^2$) this is $8S^3-4XS^2+2S\partial S-X\partial S-S\partial X-\partial^2S$.
      R(iii) applies directly: the coefficient vanishes on the divisor.
    - Modulo $L$, $Da$ and their $\partial$-prolongations (legitimate, since the divisor $T=0$ is $D$-invariant and
      $\partial$ is $D$ on it) it equals **exactly** X75's cubic (`swarm/X75/regular_position_prime.md` l. 38-39)
      $8S^3-10XS^2-2\omega_FX^2S+(16-4\omega_F)X^3-\dots+2h_F^2\omega_G$: the reduction of the difference is 0.
  - **Why the lane missed it.** In chart form, $s_2=A-\eta$, while the true jet is $s_2=Dv+v^2$. The difference is
    the $Dv$ residual; the higher chart jets differ by it, the $D\eta$ residual and their derivatives. At a
    $D$-regular place with $c,d\in\mathcal O$, $A$ has a pole, so these residuals are not small: the lowest
    coefficient of the $Dv$ residual is $-L/(8cdt)$ (`review/cubic.txt`, first part). The chart-form rows are the
    true-jet rows plus multiples of these poles, and the multiples of $L$ swamp the lowest coefficients. (On a curve
    the same choice is harmless, because there the residuals' coefficients are equations themselves; verdict 1
    item 5.)

  So the rest of [a5f03b8f] can be certified in the canonical chart with the eight rows. Nothing deeper than R(iii)
  is needed for the cubic.

### 6. "Rows outside the eight canonical files" (`result.md` §3.6, l. 219-226)

**Rejected as stated.** The rows named are all in the canonical system:
- **W30 and W31.** In X75's code (`swarm/X75/alt1_faces.py` l. 17-33), `raw("W3v")` is
  $\sum_{j=1,2}\mathrm{polar}(3,j,v)\,$`L5_W{j}{3-j}`, with $\mathrm{polar}(3,1,0)=\mathrm{polar}(3,2,0)=1$,
  $\mathrm{polar}(3,1,1)=-1$, $\mathrm{polar}(3,2,1)=1$. So $W_{30}=W_{12}+W_{21}$ and $W_{31}=W_{21}-W_{12}$ (X73's
  raw rows). X75 says the same in words: the cubic comes from "the difference of the two mixed cubic $W$ equations"
  (`regular_position_prime.md` l. 31-32). In the canonical chart $W_{12},W_{21}$ are $R_1,R_2$ up to the section's
  normalization (X88 `proof.md` l. 41), and the combination of verdict 5 is $R_2-R_1/t$. X75's "H3v" and "H4v" are
  likewise polarizations of the level-4 and level-5 H rows.
- **C3 and $W_{11}$** vanish identically on the canonical chart: C3 is solved for $(r_2+s_2)/2$ (giving $A$) and
  $W_{11}$ for $D\eta$ (giving $D_\eta$) (statements (R1); X88 `proof.md` l. 37).
- **$H_{03}$**: $R_0=\Xi_4-h_{FFF}=6H_{03}$ in the section (X88 `proof.md` l. 49; M146 REVIEW l. 277).
  $H_{12},H_{21},H_{30}$ follow from $H_{03}$, $W_{11}$ and C3 by M145 `hierarchy.md` (16), l. 184-187.

What it means for regenerating those leaves: no new input is needed. A leaf that uses C3 or $W_{11}$ uses, in the
canonical chart, the field residuals $D(v)-D_v$ (with $D(u)-D_u$) and $D(\eta)-D_\eta$ instead, as the type-(ii)
certificate does. A leaf that uses W30, W31 or X75's H rows uses the corresponding combinations of $R_0,\dots,R_7$,
which needs the dictionary from X73's raw gauge to the canonical rows (powers of $t$). Where the place is
$D$-regular, the rows must be evaluated at the true jets (verdict 5).

### 7. Other results

- **Sec. 3.3, "cofactors are the wrong data"** (10 KB and 144 KB of stored eliminations against at least 3.4 MB of
  cofactors): **ACCEPTED** as a measured observation. The certificate sizes are as stated: 157 KB and 199 KB.
- **The S2-6 counts table**: correct against the rerun's statistics (pivots 38 and 44, 17 recomputations, 3 and 4
  identities).
- **Coverage table** (§2): correct except for two rows (see Errors 2 and 3).
- **The log leaf, surface leaves, other curve leaves**: not done, as the lane says.

## Errors and overstatements

1. **`result.md` l. 22-23**: "X75 closed it only modulo two primes."
   - Wrong. X75 closed alternative 2 exactly over $\mathbb Q$ (`swarm/X75/alt2.md`, "The finite certificate";
     X75 REVIEW verdict 3, ACCEPTED): two verified rational identities $1=\sum A_if_i$ in the charts $X=0$ and
     $Z=0$; resultants of degrees 386, 419 and 556 whose gcd has four factors; four more verified rational identities,
     one per factor. Only the referee's second engine (`review/alt2_direct_modp.py`) worked modulo 65521 and 65519.
     The brief's table says so ("mod 65521 and 65519 only" in the column for the second engine).
   - Correct statement: the certificate is the first exact derivation **independent of X75's chart and engine**, and
     the first with stored, independently checked data.
   - The same error is at l. 93 ("now exactly") and l. 171 ("unit identities mod $p$" as the original closing, and
     "first exact derivation of this leaf").
   - l. 172 gives "mod $p$ unit identities" as the original closings of alt. 1 and alt. 3. X75's own certificates
     there are exact too (X75 REVIEW verdicts 4-6); the mod-$p$ runs are the referee's second engines (for alt. 3
     exact over $\mathbb Q$ at two of the three residues).
2. **`result.md` l. 24-25 and l. 168**: "it also covers type (ii) of [58f63063]" / "[58f63063] pole type (ii) …
   PASS". [58f63063](ii) is the normal form at a type-(ii) pole ($\ell^2/k\to-1$, bounded torsion), and the
   certificate takes it as input. Correct: "[c398917b] alternative 2 at all constants with $\delta\ne0$, given
   [58f63063](ii) and the arclength lemma". [58f63063](ii) itself is not regenerated.
3. **`result.md` l. 129-141 and 233**: "X75's cubic is not found in the canonical chart … needs a deeper combination
   … or the prolongations that produce W31". Wrong; see verdict 5. W31 is not a prolongation.
4. **`result.md` l. 219-226** (§3.6): rows "not among the eight canonical files". They are all in the canonical
   system (verdict 6).
5. **`result.md` l. 18-19, `FORMAT.md` l. 6-8**: "anything unknown is an error" / fails closed. True for stored data
   and rows. Not true for `gcd` variables, inverse symbols and the certificate header (verdict 2).
6. **Process** (the lane reports these itself):
   - a `pkill -f` against the rules;
   - home-directory paths in the `controls.txt` of commit 8219c36 (one line). The current file is clean (I grepped
     all of `swarm/M152`), but the old version stays in the history. Whether to rewrite history is the user's call;
     I changed nothing.

## Relation to the graph

- **[c398917b] (R5) for algebraic orbits: new evidence**, no change of grade. Proposed entry:
  > [exact | ACCEPTED] Alternative 2 (pole type (ii)) excluded at level 5 in the canonical chart, all constants with
  > $\delta\ne0$ (M152). Assume a place of a $D$-invariant curve in $Z$ with $D\ne0$ has the type-(ii) normal form:
  > $t=-p^2/4$, $D=V\,d/dp$, $V(0)=1$, $x$ and $c-d$ bounded ([58f63063] and X75's arclength lemma). Then the
  > Laurent coefficients through relative order 7 of $Da$, $Dv$, $D\eta$ and the eight canonical rows have no common
  > zero.
  >
  > Certificate: `swarm/M152/cert/curve_ii_full.json` (199 KB), checked by `swarm/M152/check.py` (102 s). It has:
  > - 44 unit pivots;
  > - a checked dilation split $x_0=0/1$;
  > - at $x_0=0$, a stored Singular lift over $\mathbb Q$;
  > - at $x_0=1$, stored eliminations, then 14 resultants and 3 univariate gcds.
  >
  > Referee (M152 REVIEW verdict 1):
  > - every closing recomputed in Singular;
  > - all 88 coefficient equations re-derived in Singular and equal;
  > - the post-pivot system the unit ideal modulo 32003 and 65521;
  > - the branch $x_0=0$ the unit ideal modulo both primes with the referee's own equations, split and pivots.
  >
  > This is the first exact derivation of alternative 2 that is independent of X75's chart and engines. X75's own
  > certificate was exact; its referee's cross-check was modulo primes.

  In the note "Cross-checks: the alt-2, alt-3 and h_F != 0 exclusions in X75's referee's own … engines (mod 2
  primes …)", add "alt-2 also exact in the canonical chart (M152)".
- **[a5f03b8f]: new evidence (note).**
  > X75's level-two relation and first display reproduced exactly in the canonical $D$-regular chart
  > (`swarm/M152/cert/dreg_a5f03b8f_first.json`, checked by `check.py`; ACCEPTED, M152 REVIEW verdict 5). X75's mixed
  > cubic is the lowest $t$-coefficient of $R_2-R_1/t$ at the true jets, modulo the first display, level two and
  > their derivatives (referee's own computation, exact, one engine: Singular, `swarm/M152/review/cubic_truejets.sing`).

  No grade change; this is a third derivation of the cubic, the first outside a Frenet frame.
- **[5d4db2d5]: new evidence (note).** M148 Prop. 2 and Prop. 3 (C1-C3, both families, $k=1,2,3$) exist as format
  certificates (`swarm/M152/cert/static_M148_*.json`), ACCEPTED (M152 REVIEW verdict 4).
- **[58f63063]: no change.** Its type (ii) is used by M152, not regenerated.
- **Contradictions:** none.
- **The lemma** has no node yet. If the graph keeps tools, propose:
  > [proved | ACCEPTED] M152 place lemma (Lemma 0, clauses E, S, G, C with C1, R(i)-(iii), F), `swarm/M152/lemma.md`
  > (M152 REVIEW verdict 3).

## Open questions

1. **Can the type-(ii) normal form be certified in the canonical chart?** Start from "$x$ bounded, $\ell$ unbounded"
   only: $\nu(t)=n$ and $\nu(V)=m$ symbolic, $c-d$ of unknown order. Derive $n=2$, $m=0$ and $c-d$ bounded with the
   same machinery. Then the type-(ii) certificate needs no hand step except the trivial trichotomy, and it
   regenerates [58f63063](ii) and X75's arclength lemma as well.
2. **Why does $q=160U^2-1262U+2491$ appear in two independent charts?** It is a common factor of leading
   coefficients, spurious for the exclusion. It may be a degenerate balance worth naming.
3. **Where else do chart-form rows hide information at $D$-regular places?** For example in X78 5(b), C8 and
   [1acb4528], where the field residuals have poles. Every surface leaf should use the true-jet rows.
4. **Can the certificate header be machine-checked against a short list of admissible charts?** That is, the curve
   normal forms and the congruence chart, with the residual whitelist of verdict 2.

## What it answers

- **The brief asked for five things.** The lane delivered:
  - **the lemma:** done, correct;
  - **the format and checker:** done, with the holes of verdict 2;
  - **one pilot per clause:** S and C done; R only the first step of [a5f03b8f]; F (the log leaf, wanted since the
    lemma keeps F) not done;
  - **regeneration:** one curve leaf ([c398917b] alternative 2, all constants) is regenerated exactly. The rest is
    not done. The coverage table is honest about this, except for Errors 2-3.
- **Premise.** The brief asked the right thing for the round's aim: an algebraic core that is data checked by one
  small program, one lemma and a measured certificate size. The lane shows that this works for the hardest curve
  leaf, at about 200 KB and 100 s instead of MB-sized cofactors. Its finding that the [a5f03b8f] leaf "does not
  regenerate" would have been the brief's "real finding". It is an artifact, so no leaf is known that fails to fit
  the canonical chart.
- **For (N).** Nothing changes in (N)'s proof status; (N) was already proved. Trust in [c398917b] alternative 2 now
  rests on two exact derivations in different charts and engines, instead of one exact derivation and a modular
  check.
- **What remains of S2-5:**
  - types (i) and (iii);
  - alt. 1 and alt. 3;
  - [90f798f4];
  - the surface leaves ([0e11e0c0], [1acb4528], [0d12eb98] 5(a), 5(b), the rest of [a5f03b8f]);
  - M148 Prop. 1;
  - [866bc8b6].

## Tools and techniques

- **Small exact closings** (`gen/curve_ii.py`; `result.md` §3.3):
  - eliminate the variables that occur linearly, with stored multipliers and remainders checked by division;
  - change to coordinates where the degrees are low;
  - split off common factors of the leading coefficients before each resultant;
  - finish with univariate gcds.

  This turned more than 3 MB of cofactors (and a lift over $\mathbb Q$ that does not finish) into 144 KB of stored
  data. It should be the default closing for every curve leaf, and for X89-a.
- **A series class with absolute precision** (`check.py`, `Ser`) that enforces "truncate one order above"
  mechanically (Lemma C1). It is reusable by any lane that expands rows at a place.
- **The congruence chart with true jets.** At a $D$-regular place, take free symbols $D^jc$, $D^jd$, $D^ja$, $T=t$,
  and evaluate the jet-form rows at the jets of the recursion, not at the chart form. Then R(iii) reads off X75's and
  X78's residue relations directly. Verdict 5 is the example.

## Important

1. **`check.py` fails open** in five ways (verdict 2; `review/exploits.txt`):
   - `gcd` over different variables;
   - inverse symbols not fresh or not distinct;
   - arbitrary residual expressions;
   - a trusted `constants` list;
   - optional field identities.

   The eleven certificates are not affected; I audited each. Fix this before M146-a, M148-a or X89-a write
   certificates for it.
2. **X75's cubic is in the canonical chart** (verdict 5). The lane's negative finding, and its reading that
   [a5f03b8f] uses a row outside the canonical eight, are wrong. Do not record either in the graph.
3. **History:** X75's alternative 2 was already exact (X75 REVIEW verdict 3). The new fact is an exact
   *independent* derivation. The brief's table had this right: its column for the second engine says "mod 65521
   and 65519 only".

## Next steps

1. **Fix `check.py`** (about 1 h). Then rerun all certificates and `controls.py` with my exploit certificates added.
   A small M-lane or the next certificate lane's first hour.
2. **Finish [a5f03b8f] in the congruence chart with true-jet rows**, then [1acb4528] and [0d12eb98] 5(b), C8 in
   the same chart (clause R). The cubic is available (verdict 5).
3. **Type (ii) from the minimal hypothesis** (open question 1). Then [58f63063](ii) and the arclength lemma are
   regenerated as well.
4. **The other curve leaves** with the closing pattern above: alt. 1 with its $h_F=0$ split and alt. 3 first (their
   second engines are modulo primes, alt. 3 partly exact); then types (i) and (iii), which already have M137's exact
   second engine.
5. **The log leaf [0d12eb98] 5(a)**: try R with an adjoined $v$, $\partial v=1$, before formalizing F (lemma §6).

## Reproduction (referee)

All runs are pinned (`SW_CORES` within 0-7) and run from the repository root. `<S>` is the session scratchpad; it
held a copy of `swarm/M152` (byte-identical `check.py` and certificates) and a link to `swarm/M146`. Singular runs go
through `qslib.singular.run`. The Singular scripts read `M152_ROWS` and `M152_OUT` from the environment (default
`swarm/M146/attach/rows/`); I parameterized these paths after the runs, nothing else changed.

| What | Script (in `review/`) and command | Time | Transcript (in `review/`) |
|---|---|---|---|
| all eleven certificates | `swarm/sw run M152 swarm/M152/check.py swarm/M152/cert/*.json` | 3 min 39 s | `check_all_rerun.txt` |
| probe: gcd variables, inverse symbols, state dumps | `probe_checker.py`: `swarm/sw run M152 swarm/M152/review/probe_checker.py <cert> <dir> swarm/M152/check.py` | 136 s per type-(ii) certificate | `probe_full.txt` |
| headers of all certificates | `headers.py`: `swarm/sw run M152 swarm/M152/review/headers.py swarm/M152/cert` | 5 s | `headers.txt` |
| closing steps in Singular | `closing_singular.py`: `swarm/sw run M152 swarm/M152/review/closing_singular.py <probe dir> <dir> [x0zero w0zero qzero qnonzero modp]` | 97 s ($q\ne0$), the rest under 10 s | `closing.txt` |
| the 88 equations in Singular | `type2_singular_jet.sing`: `M152_OUT=<file> swarm/sw run M152 -m qslib.singular run swarm/M152/review/type2_singular_jet.sing --timeout 3500`; then `compare_type2.py <file> <probe dir>/residual_eqs.json` | 361 s | `compare_type2_jet.txt` |
| own split and pivots, then std mod $p$ | `homog.py <file>`; `own_pivots.py <file> <dir> [maxterms [split\|dl1]]`; `full_modp.py --pivoted <dir> <workdir>` (also modes `whole`, `split`: Singular-side pivoting, too slow); `to_msolve.py` for msolve (all via `swarm/sw run M152 ...`) | branch $x_0=0$: 1 s; the rest stopped (see transcript) | `full_modp.txt` |
| wrong certificates | `exploits.py`: `swarm/sw run M152 swarm/M152/review/exploits.py swarm/M152/check.py swarm/M152/cert <dir>` | 5 s | `exploits.txt` |
| row perturbations | `row_perturb.sh`: `swarm/M152/review/row_perturb.sh <check.py> <cert>` (inside the venv, `taskset -c 6-7`) | 17 min | `row_perturb.txt` |
| the cubic | `cubic_congruence.sing`, `cubic_truejets.sing`: `swarm/sw run M152 -m qslib.singular run swarm/M152/review/<script> --timeout 600 --log <log>` | 1 s | `cubic.txt` |
| weights of the field (clause G) | `weights.py`: `swarm/sw run M152 swarm/M152/review/weights.py swarm/M146/attach/rows/field.txt` | 2 s | `weights.txt` |

## Addendum, 7 Dec (after commit ae8a770): the checker's fixes

The lane revised `check.py`, `controls.py` (`--exploits`), `FORMAT.md` ("Header rules") and `result.md` (a revision
note at the top). I checked the revision on cores 0-7 (M153 ran beside me on 8-11; I did not touch its files).

**Checks.**
1. **My eleven exploit certificates** (`review/exploits.py`, unchanged) against the new `check.py`: all eleven FAIL,
   each with a FAIL line and the right reason (`review/exploits_after_fix.txt`). For example, `gcd: def:X2 is not
   univariate in the common variable`; `inverse symbol a0 of hF is a constant or a chart symbol`; `residual 'T/T' is
   not a combination sum_i m_i B_i`; `ring.constants must be exactly the 14 constants`; `field components D_y for y in
   [...] are neither checked nor residuals`.
2. **All eleven certificates** rerun with the new checker: ALL PASS in 3 min 54 s, with the same statistics as before
   (`review/check_all_after_fix.txt`). The certificates are unchanged by the commit.
3. **The lane's controls**, rerun with the command in `NOTES.md` (all eleven certificates, its row perturbations and
   `--exploits`): CONTROLS OK, all 66 lines `[ok]` (`review/controls_after_fix.txt`). The eleven certificates PASS
   as given; 37 row and certificate perturbations, the 17 exploit certificates and the rule probe each FAIL.
4. **Nine new probes of the new header rules** (`review/exploits2.py`, transcript `review/exploits2.txt`), built from
   `dreg_a5f03b8f_first.json`. Each one is a wrong certificate or "proves" something under a hidden assumption. Six
   PASS:

   | Probe | What it does | New `check.py` |
   |---|---|---|
   | `vacuous_coverage_zero_multiplier` | chart sets $u=0$ (false); $D_c$, $D_u$, $D_\eta$ "covered" as `0*(D(y) - D_y)`; the $Dv$ residual then "proves" a wrong first display ($c_1$ replaced by $2c_0^2-2c_0d_0$) | **PASS** |
   | `vacuous_coverage_low_order` | the same, covered by residuals declared at order $T^{-3}$, below their valuation (coefficients 0) | **PASS** |
   | `wrong_DT_field_residual_demoted` | $D(T)=T(c+d)$ (false); `D(t) - D_t` moved from `field_check` to a residual; its $T^1$ coefficient "proves" $2a_0=c_0+d_0$ | **PASS** |
   | `wrong_coefficient_derivation` | `coefficient_derivation` $a_0\mapsto a_1+1$; $Da$ "proves" $a_1=h_F-a_0^2-1$ | **PASS** |
   | `zero_hypothesis` | top-level hypothesis `hF - hF` $\ne0$; closes with one unit identity | **PASS** |
   | `fix_constants_hF_0` | `chart.fix_constants` $h_F=0$; "proves" $Da=a_0^2+a_1$; the fixed constant is not printed | **PASS** |
   | `residual_divided_by_relation` | a residual divided by $a_0^2+a_1-h_F$ (zero on $S$) | FAIL (series inverse needs a numeric leading coefficient) |
   | `inverse_pair_on_chart_symbol` | chart inverse pair $(h_F,a_1)$ | FAIL, but only through the R(iii) guard of congruence charts |
   | `inverse_pair_hidden_hypothesis` | chart inverse pair $(h_F,i_{h_F})$, a hypothesis not in `nonzero` | FAIL (my construction did not reach a false identity) |

   - The first two defeat the new rule "every field component is checked or a residual". That rule counts any
     occurrence of `D(y) - D_y` in any residual, even with multiplier 0 or at orders where the coefficients vanish.
   - The third shows that the rule cannot replace the field check where the chart fixes the data. In a congruence chart
     $T=t$ and $D(T)$ is given, so a wrong $D(T)$ turned into an equation becomes a "proved" relation.
   - The fourth is the same for the coefficient derivation, which the checker trusts.
   - The last two are header hypotheses: the statement is restricted (to nothing, or to $h_F=0$) and the PASS line
     does not say so.
   - Probes 1-4 are chart errors, and `FORMAT.md` l. 42 leaves "the chart itself" a hand step. But `FORMAT.md` lists
     the field coverage among the **checked** header rules, and the field checks exist to catch exactly these errors.
     So probes 1-2 show a declared check failing open; probes 3-4 show where the check can be extended cheaply.

**None of the eleven certificates is affected** (headers read again for this addendum):
- no `fix_constants`, no zero hypothesis;
- every Laurent and congruence certificate has field checks for $t,c,d,u$;
- $D_a$, $D_v$, $D_\eta$ enter as residuals with multiplier 1 or a nonzero monomial (in $Q$, the lane's cancelling
  combination, $16c^2dt^2$ and $cdt$). In the two Laurent certificates their ranges span eight orders each; in the dreg certificate each declared
  coefficient is expected as a nonzero value;
- the dreg certificate's coefficient derivation is $c_j\mapsto c_{j+1}$, $d_j\mapsto d_{j+1}$, $a_j\mapsto a_{j+1}$,
  $c_{i0}\mapsto-c_{i0}^2c_1$, $d_{i0}\mapsto-d_{i0}^2d_1$, which is correct.

**Text.** The corrections in `result.md` (revision note; §0, §1.1, §1.3, §1.4, the coverage table, §3.6, §4, §6, §7) and
in `FORMAT.md` match verdicts 1, 5 and 6 and Errors 1-5. The old statements are withdrawn explicitly. `NOTES.md` is a
time-ordered log; it keeps the old entries (l. 31, 40) and records the withdrawal (l. 50), which is acceptable.
Two points remain:
- `FORMAT.md` "Field components" and `result.md` §0 ("every field component either checked or a residual") are true
  only vacuously (probes 1-2).
- `result.md` §0 says "the referee has not yet re-checked the fix"; this addendum is that check.

**Grade of the checker: accepted in outline. The step semantics are ACCEPTED.**
- All five holes of verdict 2 are closed. The gcd, the inverse symbols and the residual whitelist now fail closed in
  every case I tried.
- What keeps it from ACCEPTED are four header and chart gaps, each a few lines:
  1. **Coverage must not be vacuous.** A field component counts only if the residual has a nonzero multiplier of
     `D(y) - D_y`, and its declared range starts at its valuation (first declared coefficient nonzero).
  2. **Fixed chart data must be checked.** Where the chart gives the derivation of a coordinate outright (in a
     congruence chart: $t$, since $D(T)$ is given; in both present charts $t,c,d,u$), `D(y) - D_y` must be a field
     check.
  3. **Coefficient derivation.** Each image must be the next jet symbol (fresh, used once), or $-x_i^2D(x)$ for an
     inverse pair $(x,x_i)$.
  4. **The statement.**
     - Reject hypotheses whose polynomial is 0.
     - Allow `inverse_pairs` only between a chart symbol and a fresh symbol; Laurent charts have no R(iii) guard
       (untested).
     - Print the statement's assumptions with every PASS: the `nonzero` list, the chart's inverse pairs and any
       `fix_constants`.
- With these, add probes 1-6 to `controls.py --exploits`.
- The eleven certificates and all verdicts above stand.

**Reproduction (addendum).**

| What | Command (from the repository root) | Time | Transcript (in `review/`) |
|---|---|---|---|
| old exploits, new checker | `SW_CORES=0-7 swarm/sw run M152 swarm/M152/review/exploits.py swarm/M152/check.py swarm/M152/cert <dir>` | 5 s | `exploits_after_fix.txt` |
| all eleven certificates | `SW_CORES=0-7 swarm/sw run M152 swarm/M152/check.py swarm/M152/cert/*.json` | 3 min 54 s | `check_all_after_fix.txt` |
| the lane's controls | the command in `NOTES.md` l. 53, with `SW_CORES=0-7` | 10 min | `controls_after_fix.txt` |
| new probes | `SW_CORES=0 swarm/sw run M152 swarm/M152/review/exploits2.py swarm/M152/check.py swarm/M152/cert <dir>` (`--probe` first; value in `exploits2_qwrong.txt`) | 3 s | `exploits2.txt` |

## Second addendum, 7 Dec (after commit 97b20ed): final check of the checker

The lane's second and last fix round implements the six items of the first addendum, adds my nine probes and eight
of its own to `controls.py --exploits` (34 wrong certificates and one rule probe), and corrects the text (`result.md`
second revision note, `FORMAT.md` "Header rules", `lemma.md` clause F users after M153's referee). I checked it on
cores 0-7.

**Reruns.**
1. `review/exploits.py` (my first 11) and `review/exploits2.py` (my 9 addendum probes) against the final
   `check.py`: all 20 FAIL, each at the intended rule (`review/exploits_final.txt`, `review/exploits2_final.txt`).
   - Addendum probes 1-3 now fail at the new rule "the chart gives $D(y)$ outright for $t,c,d,u$, so these must be
     field checks".
   - Probe 4 fails at the jet-shift rule, 5 at "hypothesis 0", 6 at `fix_constants`.
   - Probes 7-8 fail at "inverse pair: not a series coefficient", and 9 at the series inverse, as before.
2. All eleven certificates: ALL PASS in 3 min 42 s, with the same statistics as before (`review/check_all_final.txt`).
   Every PASS line now prints its assumptions, for example `[assuming nonzero: dl, hF; chart inverse pairs: none;
   fixed constants: none; numeric series coefficients: V[0] = 1]` for alt. 2. The full type-(ii) certificate
   assumes only `nonzero: dl` (with $V(0)=1$), as verdict 1 states.
3. The lane's controls, with the command in `NOTES.md` l. 67: CONTROLS OK in 9 min 56 s, all 83 lines `[ok]`. The eleven
   certificates PASS as given; 37 row and certificate perturbations, 34 exploit certificates and the rule probe each
   FAIL (`review/controls_final.txt`).

**Laurent probes of my own** (`review/laurent_probes.py`, `review/laurent_probes.txt`). They perturb the chart of
`curve_ii_alt2.json` and compute its field checks and its 88 declared residual coefficients with `check.py`'s own
classes. The field checks verify $D(t)-D_t$ through $p^8$, and $D(c)-D_c$, $D(d)-D_d$, $D(u)-D_u$ through $p^5$.

| Probe | Header | Declared coefficients changed |
|---|---|---|
| $t=-p^2/4+p^9$ (wrong ramification) | rejected (field check $t$) | – |
| $t=-p^2/4+p^K$, $K=10,11,12,14$ (error beyond the field check's precision) | accepted | **0 of 88** |
| $u=D(c)/c-\sigma+p^K$, $K=7..10$ (wrong, beyond precision) | accepted | **0 of 88** |
| $c=(V/p+x+w)/2+p^K$, $K=7,8$ (wrong, beyond precision) | accepted | **0 of 88** |
| alias `cc = c`, $u=D(cc)/cc-\sigma$ (correct) | accepted | 0 |
| alias, $u=D(cc)/cc-\sigma+1$ (wrong) | rejected (field check $c$) | – |
| $a=c$ (wrong normal form) | rejected (field check $t$) | – |
| $w_0=0$ (a restriction $c_0=d_0$) | accepted; **printed** in the PASS line (`w[0] = 0`) | – |
| $w$ replaced by $x$ (a restriction $d=V/(2p)$, not numeric) | accepted, **not printed** | 63 of 88 |

**The deviation** (coverage: "the lowest nonzero coefficient is declared", not "the range starts at the
valuation"): **accepted**.
- A declared coefficient below the valuation is the equation $0=0$. It is harmless, and the two curve certificates
  have such coefficients.
- The extra condition (the term $m_y(D(y)-D_y)$ has a nonzero declared coefficient) closes the case
  `R0_Xi + p^50*(D(e) - D_e)`.
- Coverage is in any case a completeness rule, not a soundness rule. A residual only adds equations, and dropping
  equations is sound for exclusions. What blocked my addendum probes 1-3 is the new field-check rule for
  $t,c,d,u$, not coverage.

**The two listed limits: accepted as stated.**
- **(a) Laurent field checks hold only through their precision.** In alt. 2's chart, ten wrong charts with
  errors just beyond that precision (in $t$, $u$ and $c$) left all 88 declared coefficients unchanged. So here the
  limit does not reach the data the proof uses. This is an observation for one certificate, not a theorem.
- **(b) The `D(y)` scan does not follow aliases.** This is harmless for $t,c,d,u$, which are always field checks: the
  wrong-alias probe fails at the field check of $c$. For $a,v,\eta$, an alias inside a definition is a claim about
  the normal form, which is a hand step anyway.

**What remains a hand step**, as `FORMAT.md` says: the chart's normal form, i.e. that every place of the given type
has this form. The field checks catch every wrong normal form I tried that breaks a field relation ($a=c$, wrong
$t$, wrong $u$). A *restriction* of the place that respects the field passes: numeric ones are printed (`w[0] = 0`),
but a relation between series is not ($w\to x$, the last probe). A referee must therefore still read the chart:
- the `define` list;
- that every series coefficient is a free symbol.

**Final grade of the checker (`check.py`, format M152/1): ACCEPTED.**
- **Statement.** A PASS proves the certificate's conclusion at every place whose chart has the given form,
  under the assumptions printed on the PASS line. `case_split`, the normal form (`ramification`, `D_form`, the
  definitions) and the `conclusion` text remain hand steps.
- **Evidence:**
  - 20 referee exploits FAIL;
  - 34 lane exploits and its rule probe FAIL;
  - 37 row and certificate perturbations FAIL;
  - the 11 certificates PASS;
  - 16 Laurent chart probes behave as above.
- **Not checked by me:** `check.py`'s new code line by line. I checked it by behaviour only.

**For candidate M152-a** (not fixes for this lane):
1. **A genericity check of Laurent and congruence charts.** Every declared series must enter the coordinates, and
   the leading Jacobian of the free coordinates ($c,d,a$) with respect to the series ($V,x,w$) must be invertible,
   as for static substitutions. This would turn the restriction in the last probe into a FAIL.
2. **Limit (a) as a check.** Recompute the residuals with the chart's exact data cut to an unknown tail at the
   field checks' verified precision, and require every declared coefficient to stay within precision.
3. **Limit (b).** Expand `define` aliases before the `D(y)` scan, or forbid `D(...)` of a defined name in a
   coordinate's definition.
4. **Clause R at true jets.** Certify X75's cubic for [a5f03b8f] (verdict 5), with the rows at the true jets.
5. **Type (ii) from the minimal hypothesis** (open question 1).

**Reproduction (second addendum).** All from the repository root.

| What | Command | Time | Transcript (in `review/`) |
|---|---|---|---|
| old exploits | `SW_CORES=0 swarm/sw run M152 swarm/M152/review/exploits.py swarm/M152/check.py swarm/M152/cert <dir>` | 5 s | `exploits_final.txt` |
| addendum probes | `SW_CORES=0 swarm/sw run M152 swarm/M152/review/exploits2.py swarm/M152/check.py swarm/M152/cert <dir>` (`<dir>/qwrong.txt` from `exploits2_qwrong.txt`) | 3 s | `exploits2_final.txt` |
| all eleven certificates | `SW_CORES=0-7 swarm/sw run M152 swarm/M152/check.py swarm/M152/cert/*.json` | 3 min 42 s | `check_all_final.txt` |
| the lane's controls | the command in `NOTES.md` l. 67, with `SW_CORES=0-7` | 10 min | `controls_final.txt` |
| Laurent probes | `SW_CORES=7 swarm/sw run M152 swarm/M152/review/laurent_probes.py swarm/M152/check.py swarm/M152/cert <dir> [case ...]` (the `w[0] = 0` run is described in the transcript) | 2.5 min | `laurent_probes.txt` |
