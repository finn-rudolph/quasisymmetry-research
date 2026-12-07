# The expansion conditions of orders 3 and 4 (Bishop-frame variables)

Exact polynomials over $\mathbb Q(i)$ in the variables of Section 3 of the statements. They were produced by one
exact engine and confirmed term by term by an independent derivation; they vanish identically on exact helically
symmetric vacuum fields.

**Conventions.** $|\mathbf B|=1$ on the axis; $s$ arclength; $(T,e_1,e_2)$ a positively oriented parallel (Bishop)
frame; $\mathbf x=\gamma(s)+y_1e_1+y_2e_2$, $\zeta=y_1+iy_2$; a normal vector $v_1e_1+v_2e_2$ is written $v_1+iv_2$;
$K=T'$ as a complex number; $\chi=s+\chi_2+\chi_3+\dots$, the harmonic part of $\chi_n$ is
$(c_n\bar\zeta^n+\bar c_n\zeta^n)/2$; $Q=c_2$, $C=c_3$, $O=c_4$; $g=K'+2\bar KQ$.

**Variables.** `K0` $=K$, `Kb0` $=\bar K$, `g0`, `gb0`, `u0` $=1/K$, `ub0` $=1/\bar K$, `Qj` $=d^jQ/ds^j$, `Qbj` its
conjugate, `I` $=i$. Derivative along the axis (level 2): $K'=g-2\bar KQ$, $g'=h_FK-2\bar gQ$, and conjugates.
Constants: `hF hFF hFFF` (derivatives of $h$ in $F$ at $(1,0)$), `omF omG` (first derivatives of $\log w$),
`lFF lFG lGG` (second derivatives). The other derivatives of $h$: $h_G=0$, $h_{FG}=h_F\omega_G$, $h_{GG}=\omega_F$,
$h_{FFG}=h_{FF}\omega_G+2h_F\ell_{FG}$, $h_{FGG}=\ell_{FF}+h_{FG}\omega_G+h_F\ell_{GG}$, $h_{GGG}=2\ell_{FG}+h_{GG}\omega_G$.
$w(F,G)=w_0\exp\big(\omega_F(F-1)+\omega_GG+\tfrac12\ell_{FF}(F-1)^2+\ell_{FG}(F-1)G+\tfrac12\ell_{GG}G^2+\dots\big)$.

**Files.** Subscripts are degrees in $(\zeta,\bar\zeta)$.
- `w0.txt`: $W$ on the axis, $2i(K\bar g-\bar Kg)$.
- `c.txt`: $\bar K^2C$ (from the $\bar\zeta$ coefficient of $(W-w(F,G))_1=0$).
- `C3.txt`: level 3. After $C$ is eliminated,
  $(H-h(F,G))_2=\mathcal C_3\,\big(\zeta^2/(2K^2)+\zeta\bar\zeta/(K\bar K)+\bar\zeta^2/(2\bar K^2)\big)$; $\mathcal C_3$ is real;
  level 3 $\iff\mathcal C_3=0$.
- `O.txt`: the octupole $O$ (from the $\bar\zeta^2$ coefficient of $(W-w(F,G))_2=0$, whose coefficient of $O$ is
  $-24i\bar K^2$).
- `w11.txt`: the $\zeta\bar\zeta$ coefficient of $(W-w(F,G))_2$.
- `e03.txt`, `e12.txt`: the $\bar\zeta^3$ and $\zeta\bar\zeta^2$ coefficients of $(H-h(F,G))_3$, with $C$ and $O$
  eliminated.

Levels $\le4$ hold iff level 2, $\mathcal C_3=0$, `w11` $=0$, `e03` $=0$, `e12` $=0$ (with conjugates).

**Loader.** From this directory: `Singular -q`, then `< "load.sing";`. It defines the polynomials, `proc dd(f)` (the
derivative along the axis by level 2 and $Q_j'=Q_{j+1}$) and `proc cj(f)` (formal conjugation), and checks that
$W$ on the axis is constant and $\mathcal C_3$ real (a few seconds).
