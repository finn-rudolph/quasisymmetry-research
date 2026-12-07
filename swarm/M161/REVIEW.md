Last updated 2026-12-07 by the referee of M161's first test (Claude Opus 5.5, cores 12-15)

# M161 (S3-4 / M149-b screening), first test: review

**Headline.** The brief writer's negative claim holds, and it is now exact. At the constants of one real level-4 helix
there is no identity $Df+\sum_j\lambda_jD^jR_0=w\,Da\,D(a+\delta t)$ with coefficients regular at the helix and
$w\ne0$ there, of any degree. The lemma is proved below under weaker hypotheses than the notes state. The helix
($h_F=-1.7974$, $\beta=0$ exactly, a transversal zero) is certified by interval Krawczyk in my own engine, built from
the q-form rows and sharing no code or chart files with the brief writer. The scope is narrower than "close M149-b".
The test excludes S3's form (weight $w\equiv1$, or any weight with $w(P_0)\neq0$) at level 4. It does not exclude
weights or right-hand sides that vanish at stationary points, coefficients singular on the stationary set, or level 5.
The level-5 reading in the notes is only partly justified: existence follows from (T) by the Nullstellensatz, but only
with a weight that vanishes on the stationary set; the rest is heuristic.

## Reruns and own checks

All runs went through `swarm/sw run M161`, on cores 12-15, each under 1 GB.
- Brief writer's scripts. `brief/helix_bracket.py` (8 s) and `brief/check_example.py` (1 s) reproduce
  `helix_bracket.txt` and `check_example.txt` byte for byte (diff empty). `beta_fd.py`, `helix_walk.py`,
  `helix_zero.py` and `support.py` were not rerun.
- **Second engine** (`review/qeng.py`, my own). It starts from `swarm/M149/attach/rows/rows_q.txt` (the statement's
  q-form: item 1, `C3`, `W11`, `R0_Xi`) with my own parser, and touches neither the chart files nor `chartnum.py`. The
  unknowns are $t(s)$ and $q(s)$, with $\bar q=\operatorname{conj}q$, the jets $q_{j+1}=q_j'-\sigma q_j$ and $a$ from
  $t'$. I expand to order $\varepsilon^2$ in harmonics: order 1 is the mode, given by the kernel of the 3x3 matrix
  $M(i\nu)$ of the linearised E1, C3, W11; at order 2 the harmonic-0 part is solved with $M(0)$. Then $\beta$ is the
  harmonic-0 $\varepsilon^2$ coefficient of `R0_Xi`, and $g_2=\langle|a_1'|^2\rangle$. The code is generic in the
  scalar type (mpmath at 40 digits, or interval arithmetic with forward AD).
  - $\beta$ agrees with the chart's $\beta$. The difference q-form $R_0$ minus chart $R_0$ is a combination of `C3`,
    `W11` and their derivatives (Hadamard, pivots $cd\neq0$). Along the formal curve these are $\varepsilon^2\times$
    (harmonics $\pm2$) $+O(\varepsilon^3)$, so they have no harmonic-0 part at $\varepsilon^2$. $g_2/\beta$ does not
    depend on how the mode is normalised.
  - `review/check1.py` (23 s, `check1.txt`). At M149's example: the solved constants $h_F,h_{FF},\ell_{FF},h_{FFF}$
    agree to all printed digits; $\det M(\lambda)$ has degree 7 and the same seven roots as the chart $J$;
    $\Lambda=g_2/\beta=-0.0211698503$, against the lane's chart value $-2.1170\cdot10^{-2}$. At the lane's zero:
    $\beta/g_2=1\cdot10^{-6}$, i.e. zero to the 10 digits of its parameters (compare $\pm14$ at $\pm0.03$, below).
  - `review/zero2.py` (230 s, `zero2.txt`). This is a Newton solve at 40 digits of the square system in
    $u=(t_0,\operatorname{Re}q_0,\operatorname{Im}q_0,\omega_F,\nu)$, with $(\omega_G,\ell_{FG},\ell_{GG})$ fixed at
    the lane's decimals:
    - $\det M(i\nu)=0$ (complex);
    - $dR_0\cdot v=0$ (complex), $v$ the kernel vector;
    - $\operatorname{Re}\beta=0$.

    It converges to within $2\cdot10^{-10}$ of the lane's point, with residual $10^{-33}$. Along the family
    ($\omega_F=\omega_F^*\pm h$, the four family equations re-solved) $\beta/g_2$ is:

    | $h$ | $+h$ | $-h$ |
    |---|---|---|
    | 0.001 | $+0.4736$ | $-0.4731$ |
    | 0.01 | $+4.756$ | $-4.711$ |
    | 0.03 | $+14.41$ | $-14.00$ |
    | 0.1 | $+49.7$ | $-45.2$ |

    $\operatorname{Im}\beta/g_2\le10^{-28}$ and $h_F\in[-1.8022,-1.7927]$ throughout. So the sign change is linear,
    as the lane says.
  - **`review/krawczyk.py` (19 s, `krawczyk.txt`): exact.** Krawczyk test in mpmath interval arithmetic (40 digits,
    outward rounding), Jacobian enclosure by forward AD over intervals, on the same 5x5 system (with
    $\operatorname{Re}\beta$ scaled by a fixed rational). Box half-width $10^{-20}$; $K\subset\operatorname{int}X$,
    with widths of $K$ at most $5\cdot10^{-28}$. Hence a unique zero, and it is regular. The point:
    - the fixed constants $\omega=1$, $\omega_G=-8.572711979$, $\ell_{FG}=1.2144280255$, $\ell_{GG}=-1.5558272885$
      (exact decimals);
    - $t_0=1.5940950059295108486811952955$, $q_0=-1.4556631848372915561431454579-1.2126094255398921142506064621\,i$,
      $\omega_F=5.3265814155171736374281599295$, $\nu=0.86391100771204788146395906464$;
    - $h_F=-1.7973761747516001$, $h_{FF}=-195.03777261718423$, $\ell_{FF}=-151.79010253882093$,
      $h_{FFF}=16038.300130049082$ (enclosures in `krawczyk.txt`).

    Over the box: $\det M(0)\in725418.81\pm10^{-9}$, so $0$ is not a root and $J$ is invertible; $|v|^2>1.5\cdot10^6$;
    $g_2>1.8\cdot10^6$.

    The solved constants are exactly real: $h_F$ by direct algebra; $h_{FF}$ and $\ell_{FF}$ because $\iota$ sends
    `C3` to `C3` and `W11` to `-W11` (symbolic, M149 `check_real.sing`); $h_{FFF}$ enters only the constant term of
    $R_0$, so it does not affect $F$. Dropping their imaginary enclosures is therefore sound. On the exact zero
    $\operatorname{Im}\beta=0$ by the real structure. A regular zero of the 5x5 system means that the four family
    equations cut out a smooth curve on which $\beta$ changes sign.

## Verdicts

**1. The obstruction lemma** (BRIEF_NOTES l. 34-45). **ACCEPTED.** The derivation is correct as written: order 1
gives $J^T\nabla f=-\Lambda\nabla R_0$, the order-2 average gives $\Lambda(P_0)\beta=w(P_0)\langle g_2\rangle$, and
the formula for $\beta$ is right. As stated, integration by parts needs $\lambda_j\in C^{j+1}$, not "$C^2$". A version
with weaker hypotheses and no integration by parts:

> Let $D$ and $R$ be smooth near $P_0$, with $D(P_0)=0$, $R(P_0)=0$, $J=dD(P_0)$ invertible, $JV=i\nu V$ ($\nu>0$,
> $V\neq0$) and $dR(P_0)V=0$. Let $x_1=\operatorname{Re}(Ve^{i\nu s})$, $x_2=-J^{-1}\langle\frac12D''(x_1,x_1)\rangle$
> and $\beta=dR\cdot x_2+\langle\frac12R''(x_1,x_1)\rangle$. Suppose that near $P_0$
> $Df+\sum_{j\le m}\lambda_jD^jR=\sigma$, with $f\in C^1$, $\lambda_j$ and $\sigma$ continuous, and
> $\sigma(P_0+\varepsilon x_1+\varepsilon^2x_2)=\varepsilon^2\sigma_2(s)+o(\varepsilon^2)$. Then
> $\lambda_0(P_0)\,\beta=\langle\sigma_2\rangle$.

*Proof.* Put $c=P_0+\varepsilon x_1+\varepsilon^2x_2$. Then $E=c'-D(c)=\varepsilon^2h+O(\varepsilon^3)$, where $h$
has harmonics $\pm2$ only.
- $\langle Df(c)\rangle=\langle(f\circ c)'\rangle-\langle\nabla f(c)\cdot E\rangle=o(\varepsilon^2)$.
- By induction, $(d/ds)^jR(c)=D^jR(c)+\varepsilon^2L_j[h]+O(\varepsilon^3)$, with $L_j$ linear with constant
  coefficients, so $\langle L_j[h]\rangle=0$. Moreover $R(c)=\varepsilon^2r_2+O(\varepsilon^3)$ with
  $\langle r_2\rangle=\beta$. Hence $D^jR(c)=O(\varepsilon^2)$, with mean $\varepsilon^2\beta$ for $j=0$ and
  $o(\varepsilon^2)$ for $j\ge1$.
- By continuity, $\lambda_j(c)=\lambda_j(P_0)+o(1)$.

Average the identity, divide by $\varepsilon^2$ and let $\varepsilon\to0$. ∎

(Here $\Lambda(P_0)=\lambda_0(P_0)$, since $D(P_0)=0$.) For S3's right side, on real points
$\sigma=w|Da|^2$, and $\langle\sigma_2\rangle=w(P_0)\langle|dDa\cdot x_1|^2\rangle$. So if $\beta=0$ and $g_2>0$,
then $w(P_0)=0$. The sign of $w$ plays no role.

Answers to the questions:
- *Invisible to $R_0$* means $dR_0(P_0)V=0$ for a centre eigenvector, i.e. the level-4 Hautus test of M149 Prop. 8
  fails at $i\nu$.
- No simplicity of $i\nu$ and no non-resonance at $2i\nu$ are needed. $J$ invertible is needed (to solve for $x_2$).
- $\Lambda(P_0)$ is forced finite exactly when $\lambda_0$ is continuous at $P_0$. Laurent polynomials in the chart,
  and polynomials in the q-form jets (pulled back, which kills `C3` and `W11`), are regular at every helix with
  $tq\neq0$.

**2. A real degenerate level-4 helix with $\beta=0$, transversal; $h_F=-1.797$, $J$ invertible, $g_2>0$**
(BRIEF_NOTES l. 47-57). **ACCEPTED (exact).** Evidence:
- the lane's chart computation, reproduced;
- my second engine, from the q-form on, which agrees to 10 digits;
- the interval Krawczyk certificate above.

"One centre pair" is numerical (the spectra of both engines agree), and the lemma does not need it. The lane's
finite-difference check (`beta_fd.py`) uses the same chart files and the same model code. It tests only the Hessian
code, and its error at the zero ($2.7\cdot10^{-5}$ relative) is 13% of the bracket values. It is not a second
derivation; my engine replaces it.

**3. Conclusion: no level-4 identity of S3's form, at any degree** (l. 43-45, 59-61). **ACCEPTED, with this exact
scope:**
- *Excluded.* Identities $Df+\sum_{j\le m}\lambda_jD^jR_0=\sigma$ that hold near the certified $P_0$, at its
  constants, with:
  - $f\in C^1$, $\lambda_j$ continuous at $P_0$ (any polynomial, Laurent or analytic coefficients regular there),
    any $m$, any degree;
  - $\langle\sigma_2\rangle\neq0$ on the mode, in particular $\sigma=w\,Da\,D(a+\delta t)$ with $w(P_0)\neq0$
    (S3's $w\equiv1$, any $w>0$).

  The same holds at every helix of the local 3-dimensional $\beta=0$ hypersurface of the 4-dimensional family (regular
  zero). An identity whose coefficients are continuous in the constants through those constants ("uniform") is
  therefore excluded.
- *Not excluded:*
  - (a) right-hand sides that vanish to third order or higher on the mode, e.g. $w=|Da|^{2k}w'$ ($k\ge1$),
    $\sigma=|Da|^4$, or any $w\ge0$ with $w(P_0)=0$. Such identities would still prove (P), since
    $\int w|a'|^2=0$ forces $a'\equiv0$ when $w\not\equiv0$ on the orbit;
  - (b) coefficients singular on the stationary set (Dulac-type). This is legitimate for (P), because a non-constant
    orbit never meets a stationary point;
  - (c) identities at other constants, or over the function field of the constants with poles at the $\beta=0$
    constants;
  - (d) any identity that also uses $R_1,\dots,R_7$ (level 5).

  The $\beta=0$ helices reach the constants only on a set of dimension at most 3 in the 8-dimensional real level-4
  constant space ($\omega=1$).

**4. Premise corrections** (l. 21-31). Both are right in substance.
- (i) The literal degree search could not reach a meaningful degree. **CLAIM**: `support.txt` was not rerun, and the
  $10^7$ count is a heuristic.
- (ii) A positive result at random constants would be an emptiness certificate.
  - At level 5 this is close to rigorous. By (T) [a282cf5c] and the curve half [c398917b], the level-5 invariant
    variety at fixed complex constants with $w_0h_F\neq0$ consists of stationary points. These satisfy
    $R_0=\Xi_4-h_{FFF}=0$ only for special $h_{FFF}$, assuming the stationary set of $D$ at fixed level-4 constants is
    finite (not checked). Hence $1\in I_\infty$ at generic constants.
  - At level 4 it is **heuristic**, as the lane says.

  S3's statement (strategy.tex l. 329-335) that the helix test "cannot show that no identity exists" is wrong at level
  4 for S3's form. It holds only where the bracket is a vector (all rows).

**5. Level-5 reading** (l. 29-31, 67-69). **Heuristic, partly justified.**
- *Justified.* At fixed complex constants with $w_0h_F\ne0$, (T) and the curve half make $Da$, and hence
  $g=Da\,D(a+\delta t)$, vanish on the complex invariant variety of the eight rows. By Hilbert's Nullstellensatz in
  the chart's Laurent ring, $g^N\in I_\infty$. So an identity with $f=0$ and $w=g^{N-1}=|Da|^{2N-2}\ge0$ exists. Such
  identities, whose weight vanishes on the stationary set, cannot be killed by any local test: their existence is a
  theorem, given (T).
- *Not justified:*
  - For S3's $w\equiv1$, existence needs $g\in I_\infty$ (ideal membership; $N=1$). That is unknown, and
    "nothing kills it" is not shown. The only thing shown is that the second-order test is silent wherever the 4-row
    bracket is nonzero, and that is a CLAIM (M149 verdict 9 at six helices, plus a dimension count).
  - "Only a high-degree certificate of (T)": logically a level-5 identity certifies (P), which is weaker than (T),
    and its existence is inherited from (T). "High degree" is a support-growth heuristic, and a low-degree identity
    uniform in the constants with $f\ne0$ is not excluded by anything here.

**6. Incidental claims.** CLAIM, not rerun: $\beta<0$ at 108 walk points (`helix_walk_s2.txt`), and the support
counts. `helix_bracket.txt`'s "zero 1" is a failed Newton run ("converged: False"). It is not cited in the notes and is
harmless.

## Errors and overstatements

- BRIEF_NOTES l. 36, "$C^2$ coefficients". The integration-by-parts route needs $\lambda_j\in C^{j+1}$. Correct and
  stronger: $f\in C^1$ with $\lambda_j$ and $w$ continuous (verdict 1).
- l. 44, 59, "any positive weight". The exclusion needs $w(P_0)\neq0$ at the $\beta=0$ helices and regular
  coefficients. Verdict 3 (a)-(c) lists what survives.
- l. 60-61, "no identity uniform in the constants". This holds for coefficients continuous in the constants at the
  $\beta=0$ constants. It does not cover identities over the function field of the constants, and those exist
  trivially wherever $I_\infty=(1)$.
- l. 67-69 and Recommendation, "Level 5: nothing kills it; existence inherited". This is true only for weights that
  vanish on the stationary set. For $w\equiv1$ it is open (verdict 5).
- l. 73, "close M149-b". Closed in S3's form at level 4 (proved). Variants (a) and (b) are not closed. Level 5 is
  dropped on heuristic grounds.
- Task framing, "confirmed by finite differences". The finite differences check the same model code, not the
  equations (verdict 2).

## Relation to the graph

New. It belongs beside [43a6f663] (M140) and [4334e3e6] (X67) as a negative fact. Proposed text:

> **No level-4 first-power identity with nonvanishing weight (M161) [new]: proved.** There are real level-4 constants
> with $\omega=1$, $h_F=-1.79738$, $\omega_G,\ell_{FG},\ell_{GG}$ the decimals $-8.572711979$, $1.2144280255$,
> $-1.5558272885$, and $\omega_F,h_{FF},\ell_{FF},h_{FFF}$ as enclosed. At these constants no identity
> $Df+\sum_{j\le m}\lambda_jD^jR_0=w\,Da\,D(a+\delta t)$ holds near the real helix $P_0$ ($t_0=1.59410$,
> $q_0=-1.45566-1.21261i$) with $f\in C^1$, $\lambda_j$ and $w$ continuous at $P_0$, and $w(P_0)\neq0$. Here $m$ and
> the degree are arbitrary, and the coefficients may be Laurent in the chart or polynomial in the q-form jets. The
> same holds for any right side whose $\varepsilon^2$-mean on the mode is nonzero.
>
> The reason: $P_0$ is a degenerate helix ($J$ invertible, centre mode with $dR_0V=0$, $\langle|a_1'|^2\rangle>0$) at
> which the harmonic-0 second-order term $\beta$ of $R_0$ vanishes, transversally on the family. The lemma gives
> $\lambda_0(P_0)\beta=w(P_0)\langle|a_1'|^2\rangle$. Hence no such identity exists uniformly in the level-4 constants.
>
> Not covered: weights or right sides vanishing at $P_0$ (e.g. $|a'|^4$), coefficients singular on the stationary
> set, level 5.
>
> Evidence: M161 REVIEW (lemma with proof; interval Krawczyk certificate in the referee's q-form engine,
> `swarm/M161/review/krawczyk.py`, 19 s; Newton and bracket `zero2.py`); the brief writer's chart computation
> (`swarm/M161/brief/`), which agrees to 10 digits. Grade: ACCEPTED (exact).

Evidence files: `swarm/M161/review/{qeng.py,check1.py,check1.txt,zero2.py,zero2.txt,zero2_point.txt,krawczyk.py,
krawczyk.txt}` are not in git (referees do not commit). The merge must commit them. The brief writer's files are in
git.

## Open questions

1. At the certified constants, does the level-4 system have non-constant real periodic solutions near $P_0$? $\beta=0$
   removes the mean obstruction. Does the second-harmonic $\varepsilon^2$ term of $R_0$ obstruct? (This is a Q8
   [4b1dee36] / M149 open question 3 type question.)
2. What does the averaged test at order $\varepsilon^4$ give at a $\beta=0$ helix, for right sides such as $|Da|^4$,
   i.e. for variant (a)?
3. Level 5: is $g=Da\,D(a+\delta t)\in I_\infty$ (first power) at fixed constants with $w_0h_F\neq0$? Locally: are
   there real level-5 degenerate helices (mode invisible to $R_0,R_1,R_2,R_5$) at which the whole harmonic-0 bracket
   vanishes? If there are, S3's form dies at level 5 too.

## What it answers

M161 was a screening of M149-b with a kill criterion. The kill criterion is met at level 4, by a proof rather than by
a degree bound. S3's form of identity (first power of $|a'|^2$ with a weight that does not vanish at helices, regular
coefficients) cannot exist at level 4 at constants where a $\beta=0$ degenerate helix exists. Such constants exist,
with $h_F<0$ (certified). So no identity uniform in the constants exists.

Premise check: the brief writer is right that S3's literal test was the wrong test. A random-constant positive would
mean nothing, and a negative would say nothing.

**What remains of M149-b.**
- Level 4: only variants (a) and (b) (verdict 3). Nothing suggests them, and their existence at all constants with
  $h_F<0$ would need level-4 (P), which is itself open (open question 1).
- Level 5: identities exist with a weight vanishing on the stationary set, but only as Nullstellensatz consequences of
  (T). Whether a short identity uniform in the constants, with $f\neq0$, exists is open and has no evidence either
  way. The brief writer's level-5 reading is a reasonable heuristic, not a result.

For R18's aim (a more conceptual proof of (N)) I agree with the recommendation: no lane. The result is worth a graph
fact, because it closes the door the user cared about with a reason.

## Tools and techniques

- **The helix test as an existence test.** With one row the bracket is the scalar $\beta$. The lemma above is
  degree-free, needs only continuity, and applies to any ODE with a single scalar side condition. It turns M149's
  "filter" into a proof of non-existence wherever $\beta$ changes sign on a family of degenerate stationary points.
- **A q-form harmonic engine with interval Krawczyk** (`review/qeng.py`, `krawczyk.py`). It is generic in the scalar
  type: mpmath, mpmath intervals, or forward AD over intervals. It certifies a 5-unknown second-order condition in 19
  s. It can be reused to certify M149's A, B, C and Prop. 9 items (M149 REVIEW, next steps 2), and for M161-a, which
  this review makes unnecessary.

## Important

- The proposed graph fact above, and the evidence files to commit.
- S3's strategy text (strategy.tex l. 329-335, "It cannot show that no identity exists") is wrong at level 4. It
  should be read with this review.
- Nothing accepted in the graph is affected.

## Next steps

No lane on M149-b in R18. M161-a is done here: certificate and lemma. If ever wanted, open question 1 is a small
centre-manifold computation at the certified helix (Opus, 1 h, reusing `qeng.py` with harmonics $\pm2$ added). It
would say whether variant (a) can survive there.
