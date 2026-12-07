# The derivation and the eight rows: files and conventions

## Files

| File | Content |
|---|---|
| `field.txt` | `D_t, D_c, D_d, D_a, D_u, D_v, D_e`: the seven components of $D$; `A` (34 terms), with $Du=A+\eta-u^2$, $Dv=A-\eta-v^2$. `D_e` has 142 terms. |
| `rows_chart.txt` | the eight rows $R_0,\dots,R_7$ on the chart (jets substituted): 768, 2902, 2895, 9424, 9382, 8720, 9409, 9443 terms |
| `rows_jet.txt` | the same rows before substituting the jets $r_2..r_6,s_2..s_6$: 331 to 2235 terms |
| `laurent.py` | a loader in plain Python (standard library, exact `Fraction`s): parse, evaluate, $D$, substitute; `python3 laurent.py .` runs a self-check (5 s) |
| `load.sing` | a Singular loader: `< "load.sing";` from this directory defines the ring, the field, `A`, the rows `R0_Xi..R7_H40` (chart form), their jet forms `J0..J7`, the ideal `ROWS`, `TOR` $=(t\,ti-1,c\,ci-1,d\,di-1)$ and `proc Dx(poly f)` |

Every entry is one line `poly NAME = ...;` in Singular syntax with rational coefficients.

## Names

- Chart: `t c d a u v e` ($e=\eta$). Negative powers of $t,c,d$ are written with `ti ci di` ($t\,ti=1$, ...).
- Constants: `dl` $=\delta$, and `hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`.
- Jets (only in `rows_jet.txt`): `r2..r6`, `s2..s6`; $r_1=u$, $s_1=v$.
- Rows: `R0_Xi` $=\Xi_4-h_{FFF}$, then `R1_W12 R2_W21 R3_H04 R4_H13 R5_H22 R6_H31 R7_H40`.

## Facts about the files (each checked by a script)

- $R_0=\Xi_4-h_{FFF}$ with $\Xi_4$ free of $h_{FFF}$; $R_0$ has degree 2 in $\eta$ and its $\eta^2$ coefficient is
  exactly $-16\,cdt^2$. $\Xi_4$ is **not** a first integral of $D$: $DR_0\neq0$ in $\mathcal O$. On a $D$-invariant
  $S$ with $R_0\in I(S)$, all $D^kR_0$ lie in $I(S)$.
- `A` and `D_e` contain none of $h_{FFF},h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$. Each of $R_1..R_7$ is affine in
  the five level-5 constants $h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$.
- Degrees in $\eta$: $R_0,R_1,R_2,R_5$: 2; $R_3,R_4,R_6,R_7$: 3. `D_e` is affine in $\eta$.
- $R_1,\dots,R_7$ have *charges* $m=1,-1,4,2,0,-2,-4$; $R_0$ is a scalar (charge 0). The charge matters only for the
  *charged derivative* $f\mapsto Df+m(a-2c)f$ used in the known boundary results of the brief; it does not change
  which subvarieties the rows and their derivatives vanish on.

## Where the polynomials come from, and how far they are checked

They are the reduction of the near-axis expansion of a vacuum field $B=\nabla\chi$ with an exact hidden symmetry,
written in the frame-invariant coordinates of the brief, from the source polynomials (the conditions at orders 3, 4
and 5 of the expansion). Checks:
- exact equality, coefficient by coefficient over $\mathbb Q$ with every constant symbolic, with a second, independent
  reduction from the same source polynomials (another section of the frame, its own solution for $A$ and $D\eta$);
- jet form and chart form agree (in Python and in Singular);
- at random rational stationary points of $D$ (the constant solutions, which are the symmetric fields) the seven
  rows $R_1..R_7$ are consistent in the five level-5 constants (rank 3, augmented rank 3), as they must be;
- the source polynomials of orders 3 and 4 agree term by term with an independent derivation; those of order 5 agree
  with an independent engine in an exact identity test at seven random rational points (not yet symbolically).
