# M281 · Quasisymmetric shells near axisymmetry: the linear problem

Notation as in the brief. $g$ is the Euclidean metric, $\sigma(W)=L_Wg=\nabla W+\nabla W^{T}$ the strain of a vector
field $W$, $b=B/|B|$. A *shell* is a region $\psi_1<\psi<\psi_2$ filled by regular flux tori.

## 1. The exact transport principle

**Lemma 1 (proved).** Let $(B,p)$ be a smooth MHS equilibrium on $U\subset\mathbb R^3$ ($i_B\,dB^\flat=dp$, which is
$J\times B=\nabla p$ since $dB^\flat=i_J\mathrm{vol}$; $\operatorname{div}B=0$) and $\Phi:U\to\mathbb R^3$ a smooth embedding with
$$\det D\Phi=1,\qquad (\Phi^*g)(B,\cdot)=g(B,\cdot).$$
Then $B'=\Phi_*B$, $p'=p\circ\Phi^{-1}$ is an MHS equilibrium on $\Phi(U)$, $|B'|=|B|\circ\Phi^{-1}$, its flux tori are the
images of those of $B$, and $\Phi$ carries Boozer coordinates of $B$ to Boozer coordinates of $B'$ with the same data
$(G,I,\iota,K,p,|B|)$. In particular QS of helicity $(M,N)$ is preserved.

*Proof.* Pull everything back by $\Phi$: $B'$ becomes $B$, the metric becomes $\tilde g=\Phi^*g$, the volume form is
unchanged. $B'^\flat$ pulls back to $\tilde g(B,\cdot)=B^\flat$, so $dB'^\flat$ pulls back to $dB^\flat$, and
$i_{B'}dB'^\flat=dp'$ is the push-forward of $i_BdB^\flat=dp$. $\operatorname{div}B'=0$ since the volume form is
preserved. $|B'|^2\circ\Phi=\tilde g(B,B)=B^\flat(B)=|B|^2$. In Boozer coordinates $B=V/\sqrt g$ with
$V=\partial_\varphi+\iota\partial_\theta$ and $B^\flat=G\,d\varphi+I\,d\theta+K\,d\psi$; both expressions and $\sqrt g$
are preserved. ∎

Conversely two QS equilibria with the same Boozer data are related by $\Phi=x'\circ x^{-1}$ ($x,x'$ the Boozer
embeddings), which satisfies both conditions. So the QS equilibria with given Boozer data are the flat metrics on the
Boozer box with $g(V,\cdot)=\sqrt g\,\beta$, $\det g=(\sqrt g)^2$, modulo isometries (the Burby–Kallinikos–MacKay picture).
For QA or QH the data are functions of $(\psi,M\vartheta-N\varphi)$; $K$ is too, by radial force balance on irrational
tori.

## 2. First variations about a symmetric shell

**Proposition 2 (proved).** Let $(B_\varepsilon,p_\varepsilon)$ be a $C^1$ family of QS equilibria on a closed shell, one
primitive helicity, with $2\pi$-periodic QS generators $\tilde u_\varepsilon$ ($L_{\tilde u}B=0$, $L_{\tilde u}B^\flat=0$,
$L_{\tilde u}\mathrm{vol}=0$, $\tilde u\ne0$) depending $C^1$ on $\varepsilon$, and suppose $K_0=\tilde u_0$ is a
Euclidean Killing field (for QA about a tokamak: the rotation $\partial_\phi$). Put
$$W=\frac1{2\pi}\int_0^{2\pi}s\,(\mathrm{Fl}^{K_0}_s)^*\dot u\,ds,\qquad \dot u=\partial_\varepsilon\tilde u_\varepsilon|_0 .$$
Then $[K_0,W]=\dot u$, and for every Fourier mode $W_n$ of $W$ under $K_0$ with $n\ne0$
$$\boxed{\operatorname{div}W_n=0,\qquad \sigma(W_n)\,B_0=0}\qquad(R_n)$$
and $\dot B_n=[B_0,W_n]$, $\dot p_n=-W_n\cdot\nabla p_0$. Conversely every solution of $(R_n)$ is the first variation
$(\mathrm{Fl}^{W_n}_\varepsilon)_*B_0$ of a family that is QS, MHS and divergence free to first order (Lemma 1 to first
order).

*Proof.* Periodicity of all $\tilde u_\varepsilon$ gives $\int_0^{2\pi}(\mathrm{Fl}_s)^*\dot u\,ds=0$ (differentiate
$\mathrm{Fl}^{\tilde u_\varepsilon}_{2\pi}=\mathrm{id}$), and then $L_{K_0}W=\dot u$ by integrating by parts in $s$. With
$\Phi_\varepsilon=\mathrm{Fl}^W_\varepsilon$, $\Phi_\varepsilon^*\tilde u_\varepsilon=K_0+O(\varepsilon^2)$. Pull back:
$\tilde B_\varepsilon=\Phi^*_\varepsilon B_\varepsilon$, $\tilde g_\varepsilon=g+\varepsilon\sigma(W)+O(\varepsilon^2)$.
The three invariances of $\tilde u_\varepsilon$ become, at first order, $[K_0,\dot{\tilde B}]=0$,
$L_{K_0}\big(\sigma(W)(B_0,\cdot)+g(\dot{\tilde B},\cdot)\big)=0$, $L_{K_0}\operatorname{div}W=0$. Since $g$ and $B_0$
are $K_0$-invariant and $\dot{\tilde B}$ is too, the $n\ne0$ modes give $(R_n)$. Finally
$\dot B=\dot{\tilde B}-L_WB_0$. ∎

Remarks.
- With $dp\ne0$ the hypothesis on $\tilde u_\varepsilon$ holds when the QS profile $C_\varepsilon(p)$ is $C^1$:
  $u=(CB+\nabla p\times B)/B^2$ is $C^1$ and $\tilde u=(T/2\pi)u$ with $T$ the (smooth) period of its orbits.
- No Boozer coordinates of the perturbed field are needed, so no small divisors enter.
- Rigid motions solve $(R_n)$; their modes are $n=0$ (rotation about and translation along the axis) and $n=\pm1$
  (one complex translation and one complex rotation each).
- Only the *direction* $b$ of $B_0$ enters $(R_n)$; the pressure enters only through the background.

**Equivalent forms.** $\sigma(W)B=2\nabla_BW+B\times\operatorname{curl}W$, so $(R_n)$ is
$2\nabla_bW+b\times\operatorname{curl}W=0$, $\operatorname{div}W=0$; equivalently
$\operatorname{curl}(W\times B)=W\times J-\nabla(W\cdot B)$. That is, $\delta(B^\flat)=(\delta B)^\flat$ under the flow
of $W$: transporting $B$ as a vector field and $B^\flat$ as a 1-form gives the same result, i.e. the metric does not
change in the direction of $B$ ($\delta B=-L_WB$, $\delta B^\flat=-L_WB^\flat$, and
$L_WB^\flat=d(W\cdot B)+(J\times W)^\flat$).

**Higher orders (proved in outline, as in C7's induction; not written in full).** If for the background shell $(R_n)$
has only rigid solutions for every $n\ne0$, then every $C^\infty$ family as in Proposition 2 is, after a smooth family
of rigid motions, axisymmetric to infinite order in $\varepsilon$. Use the exact conjugacy $\Phi_\varepsilon$
($\Phi_\varepsilon^*\tilde u_\varepsilon=K_0$; free circle actions, smooth in $\varepsilon$). At the first order $k$ where
$\Phi_\varepsilon$ fails to commute with
$K_0$, its $n\ne0$ part $W_k$ solves $(R_n)$ about the *same* background (all lower-order terms are $K_0$-invariant, so
their products are mode $0$), hence is a rigid motion of modes $\pm1$, which is removed. A family analytic in
$\varepsilon$ is then axisymmetric.

## 3. Two exactly solvable models

**Sheared slab (proved).** $b=(0,\sin a(x),\cos a(x))$, $W=(u,v,w)(x)e^{i(ly+mz)}$, $k_\parallel=l\sin a+m\cos a$. The
$y,z$ components of $2\nabla_bW+b\times\operatorname{curl}W=0$ contain no $x$-derivative:
$(2l\sin a+m\cos a)v+l\cos a\,w=0$, $m\sin a\,v+(l\sin a+2m\cos a)w=0$, determinant $2k_\parallel^2$. Off resonance
$v=w=0$; then $\operatorname{div}W=u'=0$ and the $x$ component $ik_\parallel u=0$ give $W=0$. With shear $a'\ne0$ every
mode $(l,m)\ne0$ is rigid.

**Screw pinch (proved by hand; checked to 40 digits, `cylinder_check.py`).** $b=\sin a(r)\,e_\theta+\cos a(r)\,e_z$,
$W=(u,v,w)(r)e^{i(m\theta+kz)}$, $\mu=m/r$, $S=\sin a$, $C=\cos a$, $k_\parallel=\mu S+kC$. The tangential equations
are again algebraic with determinant $2k_\parallel^2$:
$$v=\frac{iS(\mu S+2kC)}{rk_\parallel^2}u,\qquad w=-\frac{ikS^2}{rk_\parallel^2}u .$$
Then $\operatorname{div}W=0$ gives $u'=\alpha u$, $\alpha=-k^2/(rk_\parallel^2)$, and the radial component gives a second
first-order equation $u'=\beta u$ (all $a'$ terms cancel). They agree iff, with $\rho=kr\cot a$,
$$(m+\rho)^4=(m+2\rho)^2+(kr)^2 .\qquad(\ast)$$
On a periodic cylinder of length $2\pi R$, $k=n/R$ and $\rho=nq(r)$, $q=rb_z/(Rb_\theta)$. So a mode $(m,n)$ has a
nonzero solution on an interval free of resonances ($k_\parallel\ne0$) iff the pitch profile satisfies $(\ast)$
identically there; otherwise $u=0$ wherever $(\ast)$ fails, hence on the whole resonance-free interval by uniqueness
for $u'=\alpha u$. $(\ast)$ holds for the translations ($m=\pm1$, $k=0$)
and never at resonance ($m+\rho=0$). For each $(m,k)$ with $k\ne0$ the exceptional profile exists (a real root
$\rho(r)$), and the explicit $W$ is a non-rigid solution: residuals $<10^{-39}$ for $(m,k)=(0,2),(2,1),(3,1)$
(`cylinder_check.py`). A generic profile violates $(\ast)$ by $O(1)$.

So in the symmetric model the first-order obstruction is exactly **one real condition per surface per mode**, and one
profile function can meet it for one mode. (The screw pinch is isodynamic, so this is a model of the operator only.)

## 4. Toroidal shells: numerics

`linqa.py`, `linqa2.py`, `linqa3.py`: Solov'ev background $\psi=R^2Z^2/E^2+(R^2-1)^2/4$, $F=F_0$
($p'=-(2+2/E^2)\ne0$), exact flux coordinates $(\psi,\theta)$, $W$ in Chebyshev($\psi$) × Fourier($\theta$) × $e^{in\phi}$,
the four equations collocated with oversampling; generalized singular values $\min\|AW\|/\|W\|_{L^2}$.

| shell, $E$, $F_0$ | $\iota$ | $n$ | smallest values at $K=M=12/16/20/24$ |
|---|---|---|---|
| [0.02,0.06], 1.3, 1.0 | 1.42–1.19 | 0 | $4\cdot10^{-15}$, $5.9\cdot10^{-5}\to5.1\cdot10^{-6}$ (rigid, spectral), then 0.030 |
| same | | 1 | $10^{-14}$, $8.8\cdot10^{-5}\to8.6\cdot10^{-6}$ (rigid), then 0.102 |
| same | | 2 | 0.0716, 0.0715 (12, 16) |
| same | | 3 | 0.0597, 0.0596 (12, 16) |
| [0.01,0.08], 1.3, 1.3 | 1.14–0.82 (crosses $\iota=1$) | 2 | 0.158, 0.136, 0.134 |
| [0.01,0.08], 1.3, 1.8 | 0.82–0.59 (crosses 2/3) | 2 | 0.102, 0.102, 0.076, 0.075 |
| same | | 4 | 0.134 (16), 0.072 (20), 0.065 (24) |
| same | | 7 | 0.126 (16), 0.114 (20), 0.062 (24) |
| same | | 12 | 0.72 (16), 0.58 (20), 0.149 (24) (under-resolved) |

The rigid motions appear exactly where predicted (two per $n=0,\pm1$, converging spectrally to 0) and nothing else
converges to 0. For $n\ge4$ new small values appear as resolution grows (their origin was not examined); $n=2$ has
converged, $n=4,7$ not yet. The per-torus test of §5 does not need this convergence. Evidence: numerical (float64;
CLAIM).

## 5. The local obstruction about one torus: normal order 2

Expand $W_n=\sum_iW_i(\theta)t^i$, $t=(\psi-\psi_0)/\delta$, about one torus $\Sigma_{\psi_0}$. The tangential
components $\sigma(b,b)$, $\sigma(b,e)$ ($e=\nu\times b$, $\nu=\nabla\psi/|\nabla\psi|$) contain no normal derivative; the
normal component $\sigma(b,\nu)$ and $\operatorname{div}$ contain $\partial_\nu W_b$ and $\partial_\nu W_\nu$, and
**$\partial_\nu W_e$ appears in no equation**. The $j$-jet system $\mathcal J^j_{\psi_0}$: unknowns $W_0,\dots,W_j$,
equations the tangential rows to order $j$ and the normal rows to order $j-1$; it has $3(j+1)$ unknown and $4j+2$
equation functions of $\theta$: underdetermined at $j=0$ (Plunk's single-surface solutions), square at $j=1$,
overdetermined from $j=2$.

**Criterion (proved, trivially).** The Taylor coefficients of a solution are a kernel vector of $\mathcal J^j$. If
$\mathcal J^2_{\psi}$ has trivial kernel for $\psi$ in a dense subset of the shell, $(R_n)$ has only the zero solution.

Numerics (`jetk.py`; `jet_scan.txt`, `jet_highn.txt`, `jet1_plateau.txt`, `jet2_param.txt`, resonant torus
`jet_resonant.py`): Taylor coefficients by Chebyshev fits in $\psi$ (16–24 nodes), Fourier $|m|\le M$, collocation with
2× oversampling, plain SVD. The rigid motions ($n=1$) give singular values $10^{-13}$–$10^{-14}$ at every $M$: this is
the floor of an exact kernel in this normalization.
- $j=2$: **no kernel** for $n\ge2$. Smallest value $3\cdot10^{-3}$–$0.57$ (the low end near the axis), stable or
  growing with $M$ (32, 48, 56, 80),
  on every case run: Solov'ev $(E,F_0)=(1.3,1.8),(1.0,1.0),(1.8,2.6)$ at $\psi_0=0.01,0.03,0.06$, $n=2,3,4,6$
  (44 of the 45 planned lines; the last, $n=6$ at $(1.8,2.6,0.06)$, was not reached); $n=10,16$ at
  $(1.3,1.8,0.03)$ ($\mathcal J^2$: 0.34→0.44 for $n=10$ at $M=48\to80$; 0.56 for $n=16$ at $M=48$, the $M=80$
  run was killed for memory); the resonant torus $\iota=2/3$ for $n=2$; the up-down asymmetric $\delta=0.3$, $0.6$; and along
  $F_0\in[0.6,4]$ at $E=1.0$ ($\iota$ from 3.0 to 0.44; minimum $8.7\cdot10^{-3}$) and at $E=1.6$ ($\iota$ from 1.85
  to 0.28; minimum $1.06\cdot10^{-2}$ near $\iota=0.40$, then rising), $M=40$, with no dip; the same lines with the
  up-down asymmetric $\delta=0.3$ ($E=1.0$: $\iota$ 2.7→0.40, minimum $2.5\cdot10^{-2}$; $E=1.6$: first 7 of 18
  points, $\iota$ 1.22→0.41, minimum 0.125; the run stopped at its 2400 s cap), no dip. For $n=1$:
  exactly the two rigid motions.
- $j=1$: **injective but nearly singular** for small $\iota/n$. At $(1.3,1.8,0.03)$, $n=2$ the smallest value
  is $3.0$–$4.5\cdot10^{-8}$, unchanged from $M=64$ to $96$, scaling with the oversampling as a true residual
  (`jet1_plateau.txt`), six orders above the rigid-motion floor. Along $F_0$ at $E=1$ it falls smoothly from $0.34$
  ($\iota=3$) to $3\cdot10^{-9}$ ($\iota=0.74$) and then rises with an avoided crossing near $\iota\approx0.49$. Where
  it is $O(10^{-2})$ (e.g. $(1.0,1.0)$, $\iota\approx1.5$–$1.9$) the obstruction is already at first normal order.

- **Across the shell** (`jet2_psi.py`, `jet2_psi.txt`; $(1.3,1.8)$, $n=2$, $M=40$, checked at $M=56$): the
  $\mathcal J^2$ gap rises from $3.1\cdot10^{-3}$ at $\psi_0=0.005$ (minor radius about 0.07) to $0.18$ at
  $\psi_0=0.0325$ and about $0.28$ from $\psi_0=0.055$ to the edge (31 tori, $\psi_0=0.005$–$0.0775$, including the
  resonant torus $\iota=2/3$ near $\psi_0=0.058$, with no dip), and grows with $M$. For $n=3$ only $\psi_0=0.005$ was
  reached ($8.7\cdot10^{-3}\to1.0\cdot10^{-2}$) before the 3000 s cap. It shrinks toward the axis. That is the expected behaviour if the small-torus
  limit approaches the near-axis expansion, where QS can be met to a finite order in $r$ (Garren–Boozer); heuristic.
- **Force-free background** (`jet_ff.py`, `jet_ff.txt`): $\psi=RJ_1(\alpha R)\cos\beta Z$, $F=\lambda\psi$,
  $\lambda^2=\alpha^2+\beta^2$, $\beta=1$, torus $s=\psi_{\max}-\psi=0.02$, $\iota=0.93$. For $n=1$, exactly the two
  rigid motions. For $n=2$, $\mathcal J^1$: $0.049\to0.060$ ($M=32\to48$), and $\mathcal J^2$: $0.063\to0.077$, both
  injective. The obstruction does not need pressure.
- The near-solution of $\mathcal J^1$ (`jet1_vector.py`, `jet1_vector.txt`) is localized on the **outboard** side:
  $|W_0|$ falls from 1 at $\theta=0$ to $0.01$ at $\theta=\pi/2$ and stays there on the inboard side, with dominant
  poloidal harmonics $|m|=4$–$10$, at $(1.3,1.8)$ and $(1.0,2.4)$, $n=2$. A WKB quasi-mode in $\theta$ with an
  exponentially small tunnelling residual fits all three observations: the outboard localization, the growth of the
  harmonics with $n/\iota$, and the exponentially small value. (Plunk's and Sengupta et al.'s single-surface
  solutions localize on the inboard side; they are a different object, order 0 only.)

**Reading.** On one torus, the first-order QA deformations of a mode form a space of one free function (order 0,
Plunk's single-surface problem). At first normal order one *approximate* solution survives, with a residual that is
exponentially small in $n/\iota$ in the range tested. At **second normal order** nothing survives, with an $O(10^{-1})$
gap. The obstruction is torus by torus and uses neither shear nor irrationality (it holds on the resonant torus
tested). Evidence: numerical (float64, spectral convergence checked; CLAIM).

Heuristic, not shown: unlike the screw pinch, where the obstruction is one number per surface and a profile can
remove it, the $j=2$ condition on the approximate $j=1$ solution is a whole function of $\theta$ (four equation
functions for three unknown ones). So one profile function should not be able to remove it; the parameter lines
above, with no dip, agree.
