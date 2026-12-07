# The level-5 system: files and conventions

## Files

| File | Content |
|---|---|
| `rows_q.txt` | the ten rows of the system (S) in the q-form: `C3`, `W11`, `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`, `R5_H22`, `R6_H31`, `R7_H40` (36, 108, 331, 840, 818, 2235, 2151, 2044, 2019, 2097 terms); polynomial in `q0..q6`, `qb0..qb6`, `a`, `dl` and the constants, Laurent in `t` (`ti` = 1/t) |
| `qform.py` | plain-Python loader for `rows_q.txt` (exact; `Fraction`s and Gaussian rationals `GQ`): parse, evaluate, the derivation `D` of the q-form; `python3 qform.py .` checks it against the chart files (3 s) |
| `field.txt` | the chart form: `D_t, D_c, D_d, D_a, D_u, D_v, D_e`, the seven components of the vector field $D$ on the chart; `A` (34 terms), with $Du=A+\eta-u^2$, $Dv=A-\eta-v^2$; `D_e` has 142 terms |
| `rows_chart.txt` | the eight rows $R_0,\dots,R_7$ on the chart: 768, 2902, 2895, 9424, 9382, 8720, 9409, 9443 terms |
| `rows_jet.txt` | the same eight rows before substituting the jets $r_j=Q^{(j)}/Q$, $s_j=\bar Q^{(j)}/\bar Q$ ($j=2..6$) |
| `laurent.py` | plain-Python loader for the chart files: parse, evaluate, $D$, substitute; `python3 laurent.py .` (5 s) |
| `load.sing` | Singular loader for the chart files: `< "load.sing";` defines the ring, the field, `A`, the chart rows `R0_Xi..R7_H40`, their jet forms `J0..J7`, the ideal `ROWS`, `TOR` $=(t\,ti-1,c\,ci-1,d\,di-1)$ and `proc Dx(poly f)` |

Every entry is one line `poly NAME = ...;` in Singular syntax with rational coefficients. For `rows_q.txt` in
Singular, a ring such as `ring RQ = 0, (t,ti,a,q0,q1,q2,q3,q4,q5,q6,qb0,qb1,qb2,qb3,qb4,qb5,qb6,dl,hF,hFF,hFFF,hFFFF,
omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG), dp;` followed by `execute(read("rows_q.txt"));` works; reduce modulo
`t*ti-1`.

## Names

- q-form: `t` (`ti` = 1/t), `a`, `q0..q6`, `qb0..qb6`. Chart: `t c d a u v e` ($e=\eta$; `ti ci di` the inverses).
- Constants: `dl` $=\delta$, and `hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`.

## The two forms

- **q-form** (the statement's form). $D t=t(2(q_0+\bar q_0-a)-\delta t)$, $Da=h_F-a^2-2\delta t q_0$,
  $Dq_j=q_{j+1}+\sigma q_j$, $D\bar q_j=\bar q_{j+1}-\sigma\bar q_j$, $\sigma=\delta t+2(q_0-\bar q_0)$. Nothing is
  divided by $q_0$ or $\bar q_0$: every row has terms free of $q_0,\bar q_0$.
- **Chart form**, valid where $q_0\bar q_0\neq0$: $(t,c,d,a,u,v,\eta)=(t,q_0,\bar q_0,a,q_1/q_0,\bar q_1/\bar q_0,
  (q_2/q_0-\bar q_2/\bar q_0)/2)$. There `C3` and `W11` have been solved: `C3` is $16\,t^{-1}cd\,((r_2+s_2)/2-A)$
  and, given `C3`, `W11` $=0$ is equivalent to $D\eta=$ `D_e` (pivot $32cd$); so `C3` and `W11` vanish identically
  at every chart point, and the q-form `R0_Xi..R7_H40` equal the chart rows of the same names.

## Facts about the files (each checked by a script)

- `R0_Xi` $=\Xi_4-h_{FFF}$, with $h_{FFF}$ only in the term $-h_{FFF}$. On the chart $R_0$ has degree 2 in $\eta$ with
  $\eta^2$-coefficient exactly $-16\,cdt^2$. $\Xi_4$ is **not** a first integral of $D$ ($DR_0\neq0$).
- `C3` contains $h_{FF}$ only in $-h_{FF}t^{-2}$; `W11` contains $\ell_{FF}$ only in $-2\delta\ell_{FF}t^{-1}$.
  $D$ (both forms) contains none of $h_{FFF},h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$. Each of $R_1..R_7$ is affine in
  the five level-5 constants $h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$.
- **Real data.** Complex conjugation acts as the involution $\iota$: $q_j\leftrightarrow\bar q_j$ ($c\leftrightarrow
  d$, $u\leftrightarrow v$, $\eta\mapsto-\eta$), $a\mapsto a+\delta t$, $\delta\mapsto-\delta$, $t$ and the thirteen
  constants fixed. $\iota$ commutes with $D$. On the chart $\iota R_0=R_0$, $\iota R_5=R_5$, $\iota R_1=-t R_2$,
  $\iota R_3=t^4R_7$, $\iota R_4=t^2R_6$; in the q-form $\iota$`C3`$=$`C3`, $\iota$`W11`$=-$`W11` and the same for
  $R_1..R_7$; the q-form $R_0$ equals $\iota R_0$ only modulo `C3`, `W11` and their derivatives.
- The rows hold at the stationary real solutions: for real $\omega,t>0,q$ with $\tau=\omega t-2\operatorname{Im}q$ and
  $q_j=(2i\tau)^jq$, $a=2\operatorname{Re}q+i\omega t$, the constants $h_F=4|q|^2-\tau^2$ and $h_{FF},\ell_{FF},
  h_{FFF}$ (solved from `C3`, `W11`, `R0_Xi`) are real, and the seven level-5 rows have a real solution in the five
  level-5 constants (a two-parameter family).

## Where the polynomials come from, and how far they are checked

They are the reduction of the near-axis expansion of a vacuum field $B=\nabla\chi$ with an exact hidden symmetry, at
orders 3, 4 and 5, in frame-invariant variables ($q_j=Q^{(j)}\bar K/K$, $\bar q_j=\bar Q^{(j)}K/\bar K$, $t=1/(K\bar K)$,
$a=g/K$, with $K$ the complex curvature and $Q$ the complex normal Hessian of $\chi$ in a parallel frame, $g=K'+2\bar KQ$,
and $\delta=K\bar g-\bar Kg$ constant). Checks:
- the chart field and rows: exact equality, coefficient by coefficient over $\mathbb Q$ with every constant symbolic,
  with a second, independent reduction from the same source polynomials;
- the q-form against the chart form, the real structure and the stationary solutions: exact (the facts above);
- the source polynomials of orders 3 and 4 agree term by term with an independent derivation; those of order 5 agree
  with an independent engine in an exact identity test at seven random rational points (not yet symbolically).
