# Closing data for row 1, bounded spin (X75 alt. 1, R = 1 and R = 2, w0 free, coefficients through t^3)

Fork of M155, 7 Dec, 09:25-10:45. Exact over Q throughout; no modular step. Internally checked.

## Files

| File | What |
|---|---|
| `closing_R2.json` | steps for `brief/fin_R2w_N3.txt` (R = 2): 263 KB |
| `closing_R1.json` | steps for `brief/fin_R1w_N3.txt` (R = 1): 383 KB; extra ring variable `iq` |
| `elim.py` | the generator's eliminator: M152's step semantics re-implemented (no import of `check.py`), Markowitz unit pivots, Groebner-guided derived pivots, Singular lifts |
| `gen_R2.py`, `gen_R1.py` | the generators (`--in EQS.txt --out OUT.json` to rerun on the checker's own equation dump); transcripts `gen_R2.txt`, `gen_R1.txt` |
| `validate.py`, `validate.txt` | replay with M152's unchanged `run_steps` on the parsed equations: both VALID |

Each JSON is `{"vars_extra": [...], "steps": [...]}`. Ring variables: x1..x3, l1..l3, w0..w3, the 14 constants,
`idl`, then `vars_extra`. Hypothesis: `dl` with inverse `idl` (generator `nonzero:dl`). Commands (repository root):

    SW_CORES=9-11 swarm/sw run M155 swarm/M155/gen/closing/gen_R2.py      # 3 s
    SW_CORES=9-11 swarm/sw run M155 swarm/M155/gen/closing/gen_R1.py      # 2 s (+ Singular), deterministic (rerun gave a byte-identical file)
    SW_CORES=9-11 swarm/sw run M155 swarm/M155/gen/closing/validate.py 2 1

## R = 2 (`closing_R2.json`; replay 0.5 s)

1. `Da[1]` $=w_0\delta$: `divide` by `dl`, `pivot` $w_0$ ($w_0=0$ follows; no separate case).
2. 14 unit pivots, Markowitz order, slopes rational or a power of `dl` (`unit`): $h_F,x_3,x_2,h_{FF},l_1,h_{FFFF},
   h_{FFF},l_2,l_3,m_{FFF},w_1,m_{FFG},w_2,w_3$. 21 equations, 8305 terms in $\delta,\ell_{FF},\ell_{FG},\ell_{GG},
   m_{FGG},m_{GGG},\omega_F,\omega_G,x_1$ remain.
3. `keep` 8 equations, `unit`: exact Singular lift of 1 over Q (5.4 s), 9 cofactors, 5887 terms, 262 KB.
   It uses only `R0_Xi`, `R5_H22`, `R6_H31`, `R7_H40` at $t^1,t^2$ (and `nonzero:dl`); the $t^3$ equations serve only as
   pivots for $x_3,l_3,w_3$, which occur nowhere else, so **R = 2 should close with coefficients through $t^2$** (reasoned from the step list, not rerun with N = 2).

## R = 1 (`closing_R1.json`; replay 0.7 s)

1. 13 unit pivots (rational or `dl`-power slopes), every equation stripped of its `dl` power (`strip_units`).
   25 equations, 6676 terms remain (the brief's 13 pivots without unit slopes left 907k terms).
2. Four derived pivots on the $t^1$ equations: a Groebner basis (Singular std over Q with $\delta i_\delta-1$) has
   elements linear in one variable with a `dl`-power slope; each is derived by `lincomb` (stored multipliers from a
   Singular lift, $i_\delta$ cleared by $\delta^K$), `divide` by $\delta^K$, `pivot`: $\ell_{FF}$ (1.3 KB),
   $\ell_{FG}$ (308 KB, the bulk of the file), $\ell_{GG}$ (14 KB), $\omega_F$ (0.3 KB). Afterwards **every $t^1$
   equation is a multiple of $q=48w_0^2+13w_0\delta-246$**.
3. `split` $q=0$ / $q\ne0$ (inverse `iq`).
   - $q\ne0$: the $t^1$ equations `divide`d by $q$ and by `dl` powers; `unit` with 4 cofactors (136 characters):
     $W_{11}[1]/q\propto(2w_0-1)(2w_0+1)$, $R_0[1]/q\propto 24300w_0+41\delta+4050$, ...
   - $q=0$: all equations `reduce`d mod $q$ in $w_0$ (stored remainders, 838 terms), `dl` powers divided out. Then
     recomputations only: `resultant` in $\omega_G$ (with `W11[2]`), $x_2$, $w_0$ (with $q$) gives
     $U(\delta)=P_8\,(\delta-36)^2(\delta+36)^2$ from `R0_Xi[2]`, `R3_H04[2]` ($P_8$ an irreducible octic); `resultant`
     in $m_{FFG}$, $m_{FGG}$ of `R1_W12[2]`, `R2_W21[2]`, `W11[3]` ($m_{GGG}$ leaves with them), then $\omega_G,x_2,
     w_0$, gives $V(\delta)$ of degree 24; `gcd`$(U,V)=(\delta-36)^2(\delta+36)^2$. `split factors`: in each branch
     ($\delta=\pm36$) `keep` the branch equations and the factor, `unit` by a Singular lift (6 cofactors, 4.2 KB).
   - 11 recomputations (9 resultants, 1 gcd; resultants with `reduce` steps in between), 3 identities.

## Equations zero or dropped

No input equation is identically zero. `drop_zero` removes equations that a pivot made zero; `keep` before each
`unit` lists what the identity uses (R = 2: 8 equations; R = 1: four $t^1$ equations in $q\ne0$, the 16 branch
equations plus $q$ and the factor in each $\delta=\pm36$ branch, of which the lift uses `R0_Xi[2]`, `R6_H31[2]`,
`R7_H40[2]`, `W11[2]`). Note `R1_W12[k]`/`R2_W21[k]` at $t^0$ have the same length (314/329 terms) but are not used.

## Dead ends (scope)

- Singular `lift` of 1 on the whole R = 1 system after unit pivots (25 equations, 6676 terms): killed at 300 s even
  mod 32003; after the four derived pivots (1606 terms): killed at 500 s; on the $q=0$ branch: killed (240 s, then
  1.8 GB). Lifts of the GB elements on $t^2$ inside $q=0$ (Groebner-guided pivots of $x_2,\omega_G,m_{FFG}$) work but
  their multipliers are 2-8 MB each (17.6 MB in total): replaced by the resultant chain above. A lift on the branch
  $P_8=0$ works but gives 213 MB of cofactors: replaced by gcd$(U,V)$.
- `--best` (try four candidates per derived pivot, keep the smallest multipliers) gives level-1 data of 6.6 KB
  instead of 324 KB, but then other variables remain ($\ell_{GG}$ instead of $m_{FFG}$) and the hard-coded $q=0$
  resultant chain degenerates ($V$ constant); not finished. A generic chain (eliminate whatever linear variables
  remain, by resultants) would make R = 1 about 30 KB.

## For the parent

- The steps refer to equations by the brief's names (`R1_W12[2]`, `C3[0]`, `W11[1]`, `Da[3]`) and assume the
  brief's polynomials exactly (stored remainders and cofactors). If the checker's equations differ (scaling, sign,
  normalization), rerun `gen_R2.py --in DUMP --out ...` / `gen_R1.py --in DUMP --out ...` on the checker's dump in the
  same `NAME :: poly` format and replay with `validate.py R DUMP OUT.json`. The R = 1 chain hard-codes
  $q=48w_0^2+13w_0\delta-246$ and the names `W11[2]`, `R0_Xi[2]`, `R3_H04[2]`, `R1_W12[2]`, `R2_W21[2]`, `W11[3]`
  (it asserts that $q$ divides every $t^1$ equation and that $U,V$ are univariate; it fails loudly otherwise).
- Ops used: `pivot` (with `unit`, `strip_units`), `divide` (monomial and `by_nonzero`), `drop_zero`, `keep`,
  `lincomb`, `reduce`, `resultant`, `gcd`, `split` (`zero_nonzero`, `factors`), `unit`. All exist in M152's checker.
