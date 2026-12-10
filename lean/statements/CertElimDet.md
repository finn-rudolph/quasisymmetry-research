# Soundness of the resultant, gcd and integer determinant checkers (kinds 7 and 8)

**Exact source.** S5's inventory, kinds 7 and 8 and "Requirements"
([certificates.md](../../rounds/R19/formalization_plan/certificates.md)):

> 7 · **resultants and gcds**: stored eliminant, checked as det Sylvester at deg+1 integer points; gcd mod p with
> leading and trailing coefficients as guards; exact degrees and orders stored […] ℤ[x, y] (2-3 variables), big
> integers.

> 8 · **integer determinants and ranks**: a nonzero minor mod one prime (sound lower bound); rank upper bounds by
> stored kernel vectors; small exact determinants […] ℤ, 𝔽_p.

The stored forms are M173's ([result.md §3](../../swarm/M173/result.md)) with its referee's additions
([REVIEW.md](../../swarm/M173/REVIEW.md), verdicts 3, 4, 6, 7; E4, E5):

> **Kind 7 (resultants and gcds): eliminant stored, checked at points by Euclid mod M.** […] The input polynomials
> as dense integer arrays `B[i][e]` (U-degree i, W0-degree e). The formal U-degrees m, n are the array lengths, as
> in Mathlib's `Polynomial.resultant f g m n` […] The eliminant R as a dense ascending integer list […] The exponent
> K of M = 2^K − 1 […] For the closing: the prime p and the orders L_i. The points are implicit: w = 1..D+1, with D
> the row-max bound n·deg_W f + m·deg_W g […] Then check `C·base ≡ R(w)·F (mod M)` […] (i) `N!·c^N + |R(w)| < M`
> […] (ii) `gcd(F, M) = 1` […] (iii) For the closing: the L_i dropped coefficients are exactly 0; `p ∤ lc(S1)`;
> […] `Nat.Prime p`.

> **Kind 8 (nonzero minors mod p): salted packed rows, segments above order about 300.** […] The minor as M160
> stores it (row indices and omitted columns) […] The prime p in (2^15, 2^16). For orders above about 300,
> checkpoints: the packed rows after chosen steps […] Small exact determinants (orders ≤ 10) can use exact Bareiss
> or Leibniz.

> (referee, verdict 7) kind 7: a kernel check `length R ≤ D + 1` […]; forms for bivariate eliminants and for
> nontrivial gcds (verdict 6) […]; optional: store eliminants primitive, with their content separate […];
> kind 8: the soundness proof must treat the salt as an extra column, never pivoted.

> (referee, verdict 6) *C8's "gcd g²".* A nontrivial gcd needs a stored factorization R_i = g²·S_i (kind 2) and
> then coprimality of the S_i.

Polynomials and their values are those of [CertSound.md, Objects](CertSound.md): a *certificate polynomial* is a
finite list of terms (integer, code), the base-256 digits of the code being the exponents of the variables
$x_0,x_1,\dots$; its value at $x:\mathbb N\to A$ in a commutative ring $A$ is $\operatorname{eval}_x$.

## Objects

**Polynomials in one variable from a list.** For integers $a_0,\dots,a_k$, the list $(a_0,\dots,a_k)$ stands for
$a_0+a_1X+\dots+a_kX^k\in\mathbb Z[X]$. A list of certificate polynomials $(f_0,\dots,f_m)$ stands, at values $x$
in $A$, for $\sum_i\operatorname{eval}_x(f_i)\,U^i\in A[U]$; its *formal degree* is $m$, one less than its length,
whether or not $\operatorname{eval}_x(f_m)$ vanishes.

**Eliminants.** An *eliminant* is a finite list of terms (integer $c$, list of exponents $(e_0,\dots,e_{s-1})$);
a term stands for $c\,x_0^{e_0}\cdots x_{s-1}^{e_{s-1}}$ and the eliminant for the sum of its terms. Exponents are
natural numbers of any size (the eliminants of M152 have degree 516; a code's digit stops at 255).

**Resultant.** For polynomials $F,G\in A[U]$ and natural numbers $m\ge\deg F$, $n\ge\deg G$, the resultant with
formal degrees $\operatorname{Res}_{m,n}(F,G)$ is the determinant of the Sylvester matrix of order $m+n$ whose first
$m$ columns hold shifted copies of the coefficients $G_0,\dots,G_n$ and whose last $n$ columns hold shifted copies of
$F_0,\dots,F_m$ (Mathlib's `Polynomial.resultant F G m n`). With this convention
$\operatorname{Res}_{1,1}(U-a,U-b)=a-b$; a common root of $F$ and $G$ in a field makes it $0$, whether or not the
leading coefficients vanish.

**Matrices.** An integer matrix is stored as sparse rows: row $i$ is a list of pairs (column, integer), and its
entry $(i,j)$ is the sum of the integers paired with column $j$ in row $i$ ($0$ if there is none). A *minor* is
given by a list of row indices and a list of omitted columns; its columns are the columns below $n_c$ that are not
omitted, ascending; when there are $N$ of each, it is the $N\times N$ matrix of the entries at those rows (in the
listed order) and columns. A small matrix is stored densely, as a list of rows.
The *rank* of an integer matrix is the rank over $\mathbb Q$.

## Stored forms

**7a · Resultant with stored eliminant.** Data: $r$ (the number of eliminant variables $x_0,\dots,x_{r-1}$); two
lists of certificate polynomials $f=(f_0,\dots,f_m)$, $g=(g_0,\dots,g_n)$ (the coefficients in the eliminated
variable $U$, ascending); an integer *content* $\kappa$ and an eliminant $R$ (the claim:
$\operatorname{Res}_U(f,g)=\kappa R$; storing $R$ primitive keeps big powers of 2 out of the kernel's literals);
the exponent $K$ of the modulus $M=2^K-1$. The checker computes the degree bounds
$D_j=n\deg_{x_j}f+m\deg_{x_j}g$ ($\deg_{x_j}f$ the largest digit $j$ of a code in any $f_i$) and checks:
- *head:* $f$, $g$ not empty; every code of every $f_i$, $g_i$ is below $256^r$ (only $x_0,\dots,x_{r-1}$ occur);
  every term of $R$ has at most $r$ exponents, the $j$-th at most $D_j$ (the referee's `length R ≤ D + 1`);
- *at each point* $w$ of the grid $\prod_{j<r}\{1,\dots,D_j+1\}$ (a single empty point if $r=0$): with $f(w)$,
  $g(w)$ the integer polynomials in $U$ at $x_j=w_j$ and $c$ the largest absolute value of their coefficients,
  $N!\,c^N+|\kappa R(w)|<M$ ($N=m+n$); M173's Euclidean loop on $f(w),g(w)$ modulo $M$ (pseudo-remainders with
  formal degrees, each step one of Mathlib's resultant lemmas; a head of $g(w)$ that is 0 mod $M$ is dropped and $C$
  multiplied by the head of $f$) returns a multiplier $F$ and a value $V$ with
  $\gcd(F,M)=1$ and $V\equiv\kappa R(w)\,F\pmod M$.
Each point is a separate Boolean check, so that a certificate theorem can check each point in a theorem of its own.

**7b · Coprimality mod p, with stored factors.** Data: a natural number $p$; two eliminants $P_1,P_2$ in one
variable (the two polynomials; an eliminant of a form 7a with $r=1$ can be used as it is); integer lists $G_1,G_2$
(stored factors) and $S_1,S_2$ (stored cofactors). The checker checks: $p$ is prime (trial division); every term of
$P_i$ has at most one exponent, the exponents strictly ascending, and $P_i=G_iS_i$ as dense lists (product computed
exactly over $\mathbb Z$); $S_1$ is not empty and $p$ does not divide its last entry (the leading coefficient as
stored); the reductions of $S_1,S_2$ mod $p$ are coprime in $\mathbb F_p[X]$ (Euclid). $G_i=X^{L_i}$ is M173's closing (the $L_i$ dropped coefficients exactly zero);
$G_1=G_2=g^2$ is the referee's "gcd $g^2$".

**8a · Nonzero minor mod p.** Data: a natural number $p$; the number of columns $n_c$; the sparse rows of an integer
matrix $A$; a minor as M160 stores it, the row indices and the omitted columns (the minor's columns are the others,
ascending); checkpoints, a list of (number of steps, packed rows). The checker checks:
- *head:* $2^{15}<p<2^{16}$ and $p$ prime; the row indices strictly ascending and below the number of rows; the
  omitted columns strictly ascending and below $n_c$; as many row indices as kept columns ($N$); the steps of the
  checkpoints sum to at most $N$;
- *segment $k$* ($0\le k\le$ the number of checkpoints): M173's salted packed elimination mod $p$ (each selected row
  one natural number in 72-bit slots, the minor's column $j$ in slot $N-j$, a salt in slot 0 that is combined like
  a column and never pivoted; a pivot is a row whose head is nonzero mod $p$). Segment 0 starts from the selected
  rows packed by the kernel (one walk through the rows and the row indices, and through each row and the omitted
  columns; columns of a row strictly ascending and below $n_c$), segment $k>0$ from checkpoint $k$ (counted from 1); segment $k$ runs the
  steps of checkpoint $k+1$ and must give exactly its packed rows; the last segment must eliminate every remaining
  column, a pivot found at every step.

**8b · Small exact determinant.** Data: a dense square integer matrix of order $N$, an integer $d$, the exponent
$K$ of $M=2^K-1$. The checker checks: every row has length $N$; $N!\,c^N+|d|<M$ ($c$ the largest absolute value of
an entry); fraction-free elimination modulo $M$ with pivot search (a pivot is a row whose head is prime to $M$; its
position gives the sign) returns $(V,F)$ with $\gcd(F,M)=1$ and $V\equiv dF\pmod M$.

## Statements

**1. Resultants (`QS.CertResultantSound`).** If a stored form 7a passes the head check and the check at every point
of its grid, then for every commutative ring $A$ and every $x:\mathbb N\to A$,
$$\operatorname{Res}_{m,n}\Big(\sum_i\operatorname{eval}_x(f_i)U^i,\ \sum_i\operatorname{eval}_x(g_i)U^i\Big)=\kappa\,R(x),$$
with $m,n$ the formal degrees ($R(x)$ the value of the eliminant at $x_j$). Taking $A=\mathbb Z[x_0,\dots,x_{r-1}]$
this is the identity of polynomials $\operatorname{Res}_U(f,g)=\kappa R$.

**2. Coprimality (`QS.CertCoprimeSound`).** If a stored form 7b passes, then $P_1=G_1S_1$ and $P_2=G_2S_2$ in
$\mathbb Z[X]$ ($P_i$ the eliminants at $x_0=X$), and $S_1$, $S_2$ are coprime in $\mathbb Q[X]$ (there are $a,b\in\mathbb Q[X]$ with
$aS_1+bS_2=1$). In particular, if $G_1=G_2=G$, then $G$ is a greatest common divisor of $P_1$ and $P_2$ in
$\mathbb Q[X]$. The orders of $P_i$ at 0 are not claimed (no guard on $S_i(0)$).

**3. Nonzero minors (`QS.CertMinorSound`).** If a stored form 8a passes the head check and every segment, then the
minor has nonzero determinant (over $\mathbb Z$), and the rank of $A$ (over $\mathbb Q$) is at least $N$. $A$ is the
stored matrix; that it is the Macaulay matrix of given polynomials is not part of this statement.

**4. Exact determinants (`QS.CertDetSound`).** If a stored form 8b passes, the determinant of the matrix is $d$.

Rank upper bounds (stored kernel vectors) are kind 2 (M169's frozen `checkSum`) together with statement 3 for the
independence of the vectors; they get no form of their own here.

## Witnesses

Each from real data of the inventory's list, written by `lean/gen/cert_elim_det.py`, which records the sha256 of
its sources and emulates every kernel check before it writes.

- **`QS.CertResultant_witness_accept`.** Statement 1's hypotheses hold for N = 0's C8 (X89's
  `collision_certificate.txt`, position (1,3,5)): $\operatorname{Res}_Y(P,Q)$ of $P$ (degree 4 in $Y$) and $Q$
  (degree 3) with coefficients in $\mathbb Z[g]$, eliminant of degree 12 in $g$ (the printed primitive part) and its
  content; 25 points.
- **`QS.CertResultant_witness_control`.** The same with one coefficient of the eliminant changed by 1 fails.
- **`QS.CertResultant_witness_const`.** An eliminant with no variables ($r=0$, one point): [90f798f4]'s constant
  resultant (X73's `constant_curvature_certificate.py` l. 25-27). The top parts are $f=2(3v^3+26v^2+8v+152)$ and
  $gk^2=-h/24$ with $h=v^4-57v^3-1362v^2-52v+552$; X73's $\operatorname{Res}_v(f,gk^2)=398856092112$ gives
  $\operatorname{Res}_v(f,h)=(-24)^3\cdot398856092112$, which passes; the constant changed by 1 fails.
- **`QS.CertCoprime_witness_accept`.** Statement 2's hypothesis holds for C8's closing: the two full guards
  (primitive resultant times $P(0,g)$, positions (1,3,5) and (1,2,3)), $G_1=G_2=g^2$, $p=65521$, so their gcd over
  $\mathbb Q$ is $g^2$ as X89 prints.
- **`QS.CertCoprime_witness_control`.** It fails with one coefficient of $S_2$ changed (at the exact product
  $P_2=G_2S_2$; the coprimality mod $p$ alone would pass), and with the second pair replaced by the first (at the
  coprimality mod $p$: not coprime).
- **`QS.CertMinor_witness_accept`.** Statement 3's hypotheses hold for N = 0's C3 minor of order 161, direction
  (1,3,5) (M173's export of M160's minor, residue 1036 mod 65521), in two segments (a checkpoint after 80 steps).
- **`QS.CertMinor_witness_control`.** It fails when one entry is changed so that the minor becomes singular mod
  $p$ (one segment), and when one checkpoint datum is changed.
- **`QS.CertDet_witness_accept`.** Statement 4's hypothesis holds for C6, the $3\times3$ matrix with determinant
  $-90720$ (M165 `n0.tex` l. 258).
- **`QS.CertDet_witness_control`.** It fails with the claimed determinant $-90721$.

The conclusions hold in every commutative ring at every point (statement 1) or are statements about fixed integer
data (2-4), so no further hypothesis needs a witness.
