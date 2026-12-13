# M179 result: which equations survive at a fast curvature pole

**Main new finding (exact, internally checked; CLAIM pending a referee).** On X28's Theorem B branch (pressure, current,
particular $\phi$-independent $\beta$, $I_0=0$, $B_0=\eta=1$, $\nu\ne0$), consider a fast pole with bounded $x,z$ and
$L(0)=J/(2\nu)$. Through normalized order 7 it must satisfy

$$L_1=0,\qquad X_0^2=-\tfrac12,\qquad \Omega_7=0,$$

together with three earlier equations. Q2_2 fixes $b_{20}$ by a constant pivot, realC_2 fixes $c_{30}$ by a constant pivot, and realC_3 fixes $w=c_{21}-c_{03}$
by the pivot $\tfrac38\nu^{-1}(X_0^2+1)$. Here $L_1=0$ comes from C43[6], which is $\equiv\tfrac\nu2L_1$ modulo Q2_2 and realC_2. The equation
$1+2X_0^2=0$ comes from C43[7]$-\tfrac89J\nu\,$C42[7], which is $\equiv-\tfrac15J\nu^2(1+2X_0^2)$ after the pivot factor. The guard locus
$X_0^2=-1$ is excluded at order 7, because $C_{43}[7]\pm\frac29\nu^2C_{42}[7]=\mp\nu^3/20$. So every exceptional residue the brief names is
excluded through order 7: $X_0=0$ (this includes S6's quartic control, whose $C_{43}[7]=-J/5$ is reproduced) and $X_0^2=2$, as well as
$X_0^2=-1$. Only $X_0=\pm J/\sqrt2$ survives. These are exact identities over $\mathbb Q$ on X87's table and on M179's
independently computed table; the two transcripts are byte-identical. Files: `system.md`, `system.json`, `reduce7.txt`,
`reduce7_own_exact.txt`.

## Results

1. **Arclength lemma, independently derived** (`lemma.md`). Evidence: exact computations plus a written argument, internally checked.
   - Precision. The weights are $\kappa:1$, $P_j:j+1$, $T_j:j$, and $N(D_sf)=\nu L(wN+EN)$ with $E=-t\,d/dt$, so $[t^j]$ of a normalized row
     depends only on jets $\le j$. Truncation is therefore exact, and differentiation loses no order.
   - First variations at $d=1..8$, interpolated in $d$ with an a-priori degree bound (`variation.txt`). Ric $(-dJ/2\nu,0,0)$;
     $Q_2$ $(0,-J\nu(d-2)(d-1)/3,0)$; $C_r$ $(0,-Z_0(d-2)(d^2-8d+4)/(32\nu),-Jd(d-3)(d-2)/(128\nu^2))$. All agree with
     X87. New: $C_i$ has $(0,J(d-1)(d-2)(d-6)/(128\nu^2),0)$.
   - Speed resonances are 1 and 2; spin resonances are 2 and 3 (and 0). Both signed denominators have constant term $L_0=J/(2\nu)$.
   - The weight-8 Euler component of $R^3C_{32}^{\rm red}$ vanishes for $C_r$ identically in independent Euler symbols
     (`topweight.txt`). So $t^7C_r$ is regular for Puiseux data, and the first-nonintegral-exponent argument goes through:
     the series are integral, the place is unramified, and $s-s_0=2Jt+O(t^2)$.
   - **The $t^2$ identity holds exactly after Ric1 and Ric2 alone:**
     $-\frac6{\nu^2}[t^2](t^4Q_2)=(8-4X^2)K-12b_{11}X+12b_{20}-4L_1^2-18L_1X+6\mathrm{pp}-12X^2-1$.
2. **X87's table is verified through order 7 for general data.** I rebuilt it from the equations: M23's recurrence on the general jet ring,
   my own weighted pullback, my own signed reduction by a differential ring map, and my own pivots. Results:
   - **Exact over $\mathbb Q$, all 18 profile constants symbolic** (`exact_all.txt`; also `exact_low.txt`, `exact_q3.txt`).
     All six raw rows (Q2, C32, Q3, C42, C43, Q4) and both signed rows (C32r, C32i) agree at $[0..7]$, zero entries included. So do the
     residual constraints Q2_2 (11 terms), realC_2 (49) and realC_3 (103), and all 17 solved jets ($X_1..X_7$, $L_3..L_7$,
     $Z_1,Z_4..Z_7$). All are **identical as polynomials** to X87's, and the pivot sequence is identical. Term counts at order 7: C32 565,
     Q3 703, C42 738, C43 753, Q4 778, C32i 1238.
   - Also mod three primes ($2^{31}-1$, $10^9+7$, $998244353$) at independent random profile constants
     (`modp_1.txt`–`modp_3.txt`, `keep7.txt`). This is a consistency check of the second arithmetic path.
   - The table agrees as polynomials in the free variables after the common jet substitutions. No residual constraint
     was used in the comparison. Before the Ric pivots the two constructions differ by design: I use true series
     derivatives of $x$, X87 uses Riccati.
   - Formal weights in M23 jets exceed X87's for Q3 (+1), C42 (+1), C43 (+1), Q4 (+2) and the signed rows (+1). The extra leading
     coefficients vanish identically, so X87's weights are the true ones. My series run deeper (depth 8–9) to cover this.
     This is the precision trap the brief warned about, and here it is harmless.
3. **The system for elimination** (`system.md`, `system.json`). It lists the variables, free resonant jets, normalizations, pivots, guards
   and information content. Orders 0–1 are empty. Order 2 gives Q2_2 and realC_2, order 3 gives realC_3, orders 4–5 give nothing, order 6 gives only
   $L_1=0$, and order 7 gives exactly two equations ($\Omega_7$ and $1+2X_0^2$). The resonant jets $L_2,Z_2,Z_3$ and all level-4 profile
   constants drop out through order 7. In $(K,b_{20})$ coordinates the quadratic has the constant $b_{20}$ pivot $-2\nu^2$, as proposed.

## What this says about the structure (heuristic, graded)

The fast pole is rigid in its residues but not yet excluded. Each pole order beyond the resonances fixes one more of the low data
($L_1$ at order 6, $X_0^2$ at order 7). The profile freedom is absorbed by the constant pivots ($b_{20}$, $c_{30}$, $w$). The
pattern suggests that order 8 will fix $Z_0$ or $K$ and could still reach a contradiction. The resonant jets $L_2,Z_2,Z_3$ have not
yet been seen, so a contradiction may need orders where they enter. $X_0^2=-1/2$ is not real, but fast poles sit at non-real places
anyway ($L(0)$ is imaginary), so no reality argument closes the case.

## What failed, with scope

- The sandbox of this session hides the project interpreter: `.venv/bin/python` points into `~/.local/share/uv`, which is not
  readable here. So `swarm/sw run` fails ("No such file or directory"). I wrote a pure-Python stand-in for the python-flint API
  subset that M23's engine uses (`shim/flint.py`). It passes M23's own controls (`test_shim.py`). I ran with the same caps as `sw run`'s
  fallback (`run.sh`: cores 8–11, `ulimit -v` 2 GB, timeout). Consequence: every result here also comes from a second
  arithmetic engine, not from python-flint. **The orchestrator should know that lanes in this sandbox configuration cannot use
  `swarm/sw run`.**
- No mathematical check failed. There is no discrepancy with X87 anywhere.

## Unfinished runs, pending requests

- None, apart from the order-8 run reported below (if it finished). No cluster requests.

## Next steps (not done)

- Order 8. Run `build.py --depth 8 --modp p --keep b20,b02,c30,c21,c03`, then `reduce8.py`. This reduces the order-8 entries modulo
  E1–E6, about 15 minutes at 1.5 GB. It is the natural next test of whether the surviving family $X_0^2=-1/2$ dies.
- Level-5 rows (C52–C54, Q5) at the fast pole. They need M23's level 5 (engine_g0_5's $\beta_4$ source) and depth 10.
- A referee's independent re-derivation of E3 and E6 from the exact table. These are short identities.
