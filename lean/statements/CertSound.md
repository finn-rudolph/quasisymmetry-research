# Soundness of the polynomial certificate checker

**Exact source.** M167's pilot, `result.md` §7, "What a reusable library needs", and its referee's `REVIEW.md`,
Errors 1. [M167 result](../../swarm/M167/result.md) · [M167 review](../../swarm/M167/REVIEW.md)

> **Soundness lemma** ("checker true ⇒ the identity in the Laurent ring"). It needs: […] `eval (addP xs ys) = eval
> xs + eval ys`, which holds with no hypotheses: the merge only regroups terms; no-carry lemmas: `decode (m₁ + m₂) =
> decode m₁ + decode m₂` when every field of m₁ + m₂ is below 256 […]; a no-borrow lemma for `m − 2^{8i}` when field i
> is at least 1, and ∂ and D as derivations; `valid ⇒` field bounds, with the bounds tracked through products.

> **Errors 1.** […] Correct statement: `checkLin = true` implies the identity when every field of every cofactor plus
> the matching field of its operand stays below 256. […] The same applies to every polynomial that enters a code
> addition or subtraction (`mulP`, `shiftP` by a nonzero code, `derivP`).

The design that fixes the format, and why, is [M169's design note](../../swarm/M169/design.md). This file states what
the checker's answer `true` means. Three kinds of certificate are covered: a vanishing sum of products (ideal
membership with stored cofactors, equality of two polynomials, a sum of stored intermediates), a derivation step,
and the translation of a table in the format of the frozen data of $(T^*_4)$.

## Objects

**Codes and monomials.** A *code* is a natural number $m$. Its base-256 digits
$m_i=\lfloor m/256^i\rfloor \bmod 256$ ($i=0,1,2,\dots$) are the exponents of a monomial in the variables
$x_0,x_1,x_2,\dots$: for a commutative ring $A$ and values $x:\mathbb N\to A$,
$$\operatorname{mono}_x(m)=\prod_{i\ge0}x_i^{\,m_i},$$
a finite product, since $m_i=0$ for $i\ge m$. Every code is a monomial; there is no range of valid codes.

**Polynomials.** A *certificate polynomial* is a finite list $p=((c_1,m_1),\dots,(c_n,m_n))$ of integers $c_j$ and
codes $m_j$. Its value at $x$ is
$$\operatorname{eval}_x(p)=\sum_{j=1}^n c_j\operatorname{mono}_x(m_j)\in A .$$
Repeated codes, zero coefficients and any order are allowed; the value is the plain sum. So $p$ denotes the integer
polynomial $\sum_j c_jx^{m_j}$ in infinitely many variables, and $\operatorname{eval}_x$ is its evaluation. Laurent
polynomials are not a separate kind: a Laurent polynomial $f$ is stored as $\beta^k f$ for a monomial $\beta$ in the
variables that are units, and a statement about $f$ follows from one about $\beta^kf$ by dividing by the unit
$\beta^k$.

**The checker.** Three Boolean functions, computed by Lean's kernel: `checkSum`, `checkDeriv`, `checkTable`. Their
definitions are in `QS/Defs/CertCheck.lean` and `QS/Defs/CertTable.lean`. The statements below say what their value
`true` implies, whatever the input. Every condition needed for that (no carry between digits in a product of codes,
no borrow in a derivative, the letters of a table) is part of what the function checks; nothing is assumed of the
program that wrote the input.

**Tables of $(T^*_4)$.** A table is X91's `TermTable` [(T*_4) data format](TStar4.md): integer coefficients, each
with a word in a 24-letter alphabet, coded in bijective base 24; its numerator at letter values $z_0,\dots,z_{23}$ is
$\sum c\prod_{\text{letters }\ell\text{ of the word}}z_\ell$ (`TermTable.numerator`). An *alphabet map* assigns to
letters $\ell$ a pair (variable $j_\ell$, flag): the letter stands for $x_{j_\ell}$, or, if flagged, for its inverse.

**Removing one factor.** For a code $B$ and a variable $j$, $B\ominus j$ is the code $B-256^j$ of
$\operatorname{mono}(B)/x_j$ if the digit $B_j$ is at least 1, and $B$ itself if $B_j=0$.

## Statements

**1. Sums (`QS.CertSumSound`).** Let $(q_1,X_1),\dots,(q_r,X_r)$ be pairs of certificate polynomials on which
`checkSum` returns `true`. Then for every commutative ring $A$ and every $x:\mathbb N\to A$,
$$\sum_{i=1}^r\operatorname{eval}_x(q_i)\operatorname{eval}_x(X_i)=0 .$$
Taking $A$ the polynomial ring over $\mathbb Z$ in the $x_i$ and $x$ the variables, this is the identity
$\sum_iq_iX_i=0$ of integer polynomials.

**2. Derivation steps (`QS.CertDerivSound`).** Let $B,k$ be natural numbers, $(j_1,F_1),\dots,(j_s,F_s)$ a list of
variables with certificate polynomials, and $P$, $Q$ certificate polynomials, on which `checkDeriv` returns `true`.
Let $A$ be a commutative ring, $x:\mathbb N\to A$, and $\delta$ a derivation of $A$ (additive, with
$\delta(ab)=a\,\delta b+b\,\delta a$) such that

- $\operatorname{eval}_x(F_l)=\operatorname{mono}_x(B\ominus j_l)\,\delta(x_{j_l})$ for every $l$, and
- $\delta(x_j)=0$ for every variable $j$ not among $j_1,\dots,j_s$.

Then, with $\beta=\operatorname{mono}_x(B)$,
$$\operatorname{eval}_x(Q)=\beta\,\delta\big(\operatorname{eval}_x P\big)-k\,\operatorname{eval}_x(P)\,\delta(\beta).$$
If $\beta$ is a unit and $f=\beta^{-k}\operatorname{eval}_x(P)$, the right side is $\beta^{k+1}\delta(f)$: $Q$ stores the
derivative of the Laurent polynomial stored by $P$ at depth $k$, one depth higher.

**3. Tables (`QS.CertTableSound`).** Let an alphabet map, a code $s$, an integer $c$, a table $T$ and a certificate
polynomial $P$ be given, on which `checkTable` returns `true`. Let $A$ be a commutative ring, $x:\mathbb N\to A$ and
$z:\{0,\dots,23\}\to A$ such that for every letter $\ell$ that the map assigns to $(j,\text{unflagged})$,
$z_\ell=x_j$, and for every letter it assigns to $(j,\text{flagged})$, $x_jz_\ell=1$. Then
$$\operatorname{eval}_x(P)=c\cdot\operatorname{mono}_x(s)\cdot\operatorname{numerator}_z(T).$$

In all three, the conclusion holds in every commutative ring at every point, so it is the identity of polynomials
itself, not a consequence of it. Statement 3 with the ring of the chart and $z$ the symbols of X91's `specialize`
turns a row of the frozen data into a certificate polynomial; statement 2 with $\delta$ a multiple of X91's
derivation turns a checked derivation step into one about $D$.

## Witnesses

- **`QS.CertSum_witness_accept`.** `checkSum` returns `true` on a real certificate: M167's `A1L2`, Theorem A's
  identity A1, $R_4=\tfrac4tR_3+tc\,R_1-\tau_1R_0$, after the ring map that sets sixteen of the eighteen polynomial
  variables to 0 (89 terms), in the format above with $\beta=(tcd)^{16}$. So statement 1 is not true merely because
  its hypothesis cannot be met. [M163, Theorem A](../../swarm/M163/lane/result.md#theorem-a-the-eight-rows-are-four)
- **`QS.CertSum_witness_control`.** `checkSum` returns `false` on the same certificate with one coefficient changed
  by 1.
- **`QS.CertSum_witness_carry`.** `checkSum` returns `false` on the carry control: $q=x_0^{250}$, $X=x_0^{10}$,
  $r=-1$, $Y=x_0^{4}x_1$. The codes satisfy $250+10=260=4+1\cdot256$, so adding codes would give $qX+rY=0$, while
  $qX+rY=x_0^{260}-x_0^4x_1\neq0$. This is the construction of M167's `ctl_carry`, which the pilot's kernel
  accepted.
- **`QS.CertSum_witness_ctl_carry`.** `checkSum` returns `false` on M167's `ctl_carry` with its own codes
  ([M167 controls](../../swarm/M167/review/controls.py), l. 46-49): $t,c,d$ stored with exponent $+16$,
  $q=t^{234}$, $X=t^{-6}$, $r=-t^{-15}$, $Y=t^{-13}c$. The codes of $qX$ and $rY$ coincide (the digit of $t$
  carries into that of $c$: $250+10=260=4+256$), so adding codes would give $qX+rY=0$, while $qX+rY\neq0$.
- **`QS.CertDeriv_witness_accept`** and **`QS.CertDeriv_witness_control`.** `checkDeriv` returns `true` on a real
  derivation step (the derivative under $D$ of the first thirty terms of $R_1$, at $\beta=(tcd)^{16}$, $k=1$, with
  $\delta=512\,D$, the components $512\,D_j\beta/x_j$ ($j=t,c,d$) and $512\,D_j\beta$ ($j=a,u,v,\eta$) agreeing
  with X91's frozen tables $D_t,\dots,D_\eta$), and `false` when one coefficient of the stored result is changed.
- **`QS.CertDeriv_witness_chart`.** At all complex constants $k$, the components of the accepted derivation step
  meet the two hypotheses of statement 2 for $\delta=512\,D_k$ (X91's derivation, over $\mathbb Z$) at
  $x=$ `chartVal k`: the accepted step is a step of $D$, and statement 2 is not true merely because its hypotheses
  on $\delta$ cannot be met.
- **`QS.CertDeriv_witness_carry`** and **`QS.CertDeriv_witness_repeat`.** `checkDeriv` returns `false` when a
  component and $P$ carry ($B=0$, $k=0$, component $x_0^{250}$ for $j=0$, $P=x_0^{11}$, $Q=11x_0^{260}$; the code
  $260$ is $x_0^4x_1$), and when the same index $j$ is given twice (component $1$ for $j=0$ twice, $P=x_0$, $Q=2$).
- **`QS.CertTable_witness_accept`** and **`QS.CertTable_witness_control`.** `checkTable` returns `true` on the
  frozen row $R_0$ of $(T^*_4)$ with X91's alphabet and its stored copy, and `false` on the copy with one coefficient
  changed.
- **`QS.CertTable_witness_chart`.** At all complex constants $k$, the chart values (`chartVal k`: $t,c,d,a,u,v,\eta$
  and the fourteen constants) and X91's letters at the chart (`chartSymbols k`) meet the two hypotheses of
  statement 3 under X91's alphabet: statement 3 applies in `ChartRing`.
- **`QS.CertTable_witness_borrow`.** `checkTable` returns `false` when an inverse letter meets a zero digit: the
  alphabet $[(x_0,\text{inverse})]$, $s=x_1$ (code 256), the table with one term, the letter $x_0^{-1}$, and the
  copy $x_0^{255}$ (code 255 = 256 - 1, a borrow).
