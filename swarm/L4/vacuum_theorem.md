# Vacuum theorems from the surface-free test (L4)

**Summary.** (V0) Locally, weak quasisymmetry of a vacuum field is exactly the one equation $T=0$; the higher
determinants are $B$-derivatives of $T$. (V1) At axisymmetric vacuum seeds the linearised test is rigid for every
toroidal mode (also non-integer) and in formal 3D jets: only rigid motions and symmetric directions (exact mod p).
(V2) P1's Theorem A holds for vacuum: a weakly QS vacuum field jet-close at one point to an axisymmetric or helical
vacuum seed is Euclidean-symmetric (exact certificates at six rational vacuum seeds). (Lemma 2) $C=u\cdot B\equiv0$
is impossible near a regular closed axis. (Lemma 3) No Euclidean-symmetric vacuum field has nested tori around a
closed axis. (V3) Hence a weakly QS vacuum field with nested tori around a regular closed axis exists only in
P1's class (b): every adapted 8-jet in the determinantal set $Z$. Open: class (b) itself.

Vacuum: $B=\nabla\chi$ on a connected open set $\Omega\subset\mathbb R^3$, $\Delta\chi=0$ ($\chi$ may be
multivalued, e.g. $a\varphi+$single-valued); $B$ is real-analytic. $F=|B|^2$, $G=B(F)$, $H=B(G)$,
$T=\det(\nabla F,\nabla G,\nabla H)$. Weak QS near a point: $u$ with $\operatorname{div}u=0$, $[u,B]=0$,
$u(F)=0$, $B\times u=\nabla\psi\ne0$. Euclidean-symmetric: a Killing field $\xi$ with $L_\xi B=0$.

## Theorem V0 (local problem; proved) — `lemma1_test_structure.md`
On the open set where $dF\wedge dG\ne0$ and $G\ne0$: weak QS near every point $\iff T=0$.
Hence the local vacuum QS problem is exactly $\{\Delta\chi=0,\ T(\chi)=0\}$ (one 4th-order equation), and the
"next determinants" $\det(\nabla F,\nabla G,\nabla(B^kF))$ are $B$-derivatives of $T$ (no new condition).

## Theorem V1 (linear rigidity at axisymmetric seeds, no flux label; exact mod p) — `mode2d.py`, `special_lambda.py`, `count3d.py`
Seeds $\chi_0=a\varphi+f(R,z)$, $f$ an axisymmetric harmonic polynomial, $a\ne0$; tested: 4 seeds (one with
$a=0$ in addition), base points with $G_0\ne0$, $\{F_0,G_0\}\ne0$.
(i) Per toroidal mode $\delta\chi=e^{\lambda\varphi}k(R,z)$, any $\lambda\in\mathbb C$: the linearised system
$\{\Delta_\lambda k=0,\ \delta T=0\}$ has no non-zero formal solution unless $\lambda\in\{0,\pm i\}$; at $\pm i$
exactly 2 (rigid motions). The system is of finite type (2-jet determines $k$), so this holds for local solutions
on the whole cross-section (analyticity).
(ii) All modes at once (formal 3D jets at a point, $N\le16$): the kernel on $d$-jets ($d\le N-3$) equals the span
of the symmetric directions (axisymmetric, $\varphi$, translations $x,y$, rotations about $x,y$, helical
$\varphi\,\partial_z\chi_0$): equal ranks of kernel / symmetric / union. For $a=0$ two more, from a longer Jordan
chain at $\lambda=0$ (polynomial in $\varphi$: multivalued fields, excluded on a torus).
Status: CLAIM (exact computation at specific rational seeds; not symbolic in the seed).

## Theorem V2 (nonlinear local rigidity near vacuum seeds; transfer of P1's Theorem A)
**Statement.** Let $B=\nabla\chi$ be weakly quasisymmetric near $x_1$, of class $C^9$ (automatic), with
$C:=u\cdot B$ equal to $c(\psi)$, $c\ne0$, near $x_1$ (hypothesis H2v). Normalise $u\to u/c(\psi)$ and build
P1's adapted coordinates. If the 8-jet at $x_1$ of $(E,F,b,w,C,p')$ lies in
$R=\{J:\operatorname{rank}M_6(J)=163\}$ — e.g. if it is close to the jet of one of the vacuum seeds V1–V3
(axisymmetric) or HV1–HV3 (helical) below — then $u$ is a Killing field near $x_1$, and $B$ is
Euclidean-symmetric on all of $\Omega$.

**Proof.**
1. $B(C)=B(u(\chi))=u(B(\chi))=u(F)=0$ ($[u,B]=0$, $B(\chi)=|B|^2$). So $C$ is a first integral; H2v asks
   that it be a flux function (automatic on every flux torus with dense field lines; it fails only where all
   lines are closed and $C$, $\psi$ are independent first integrals).
2. $\tilde u=u/c(\psi)$ is again a weak QS field: $\operatorname{div}\tilde u=-u(c)/c^2=0$ ($u(\psi)=0$),
   $[\tilde u,B]=-B(1/c)\,u=0$ ($B(\psi)=0$), $\tilde u(F)=0$, $B\times\tilde u=\nabla\tilde\psi$ with
   $\tilde\psi'=1/c$. Now $\tilde u\cdot B\equiv1$ and $L_{\tilde u}B^\flat=d(\tilde u(\chi))=0$.
3. Adapted coordinates $(\psi,s,t)$, $\tilde u=\partial_s$, $B=\partial_t$ (commuting, independent, tangent to
   the level sets of $\psi$), Jacobian 1 because $B\times\tilde u=\nabla\psi$ (C6, P1). In them
   $\beta:=B^\flat=d\chi=w\,d\psi+C\,ds+b\,dt$ with $b=|B|^2$, $C=1$, $w=\chi_\psi$; $L_{\tilde u}\beta=0$ makes
   $(w,b,C)$ independent of $s$; $d\beta=0$ gives $w_t=b_\psi$. This is P1's normal form with $p'\equiv0$ and
   $D=C'\equiv0$; $g=\beta^2/b+\gamma$, unknowns $y=(E,F)$, data $\pi=(b,w,1,0)$ independent of $s$.
4. Flatness $\Phi[y;\pi]=0$ contains no explicit $s$, so $v=\partial_sy$ solves the linearisation at $y$
   with $\delta\pi=0$ (P1's mechanism). Lemma S holds for every jet (its proof does not use $p'$). P1's
   semicontinuity argument: $J\in R$ at $x_1$ $\Rightarrow$ $v=0$ near $x_1$ $\Rightarrow$
   $L_{\tilde u}g=0$: $\tilde u$ is Killing, and $L_{\tilde u}B=0$.
5. Vacuum fields are analytic: $L_\xi B=0$ near $x_1$ for a Euclidean Killing field $\xi$ implies it on $\Omega$.
6. $R\ne\emptyset$ on vacuum jets, explicitly: exact mod $p$ ($=67108859$, P1's), rank $M_6=163$ (so $\ge163$
   over $\mathbb Q$, and $=163$ by Lemma S), kernel only in degree 6, also $N=7$ (rank 235/240):
   - V1–V3 (`vac_seeds_rational.py`, `vac_seeds_rational.txt`): $\Psi(R,Z)=\Phi(R^2,Z)$, $\Delta^*\Psi=0$, toroidal
     field $f_0/R$, integer Cauchy data at $Z=Z_0$ (L3's `gs_seed.py` with $p'=FF'=0$; the $p'$ series vanishes
     below the truncation degree).
   - HV1–HV3 (`vac_seeds_helical.py`, `vac_seeds_helical.txt`): P1's helical seeds H1–H3 with $p'=0$ (helical
     Grad–Shafranov with constant $C_h$, i.e. helical vacuum fields), one with generic phase.
   - random vacuum jets (`vac_theoremA.py`): same pattern; so $R$ is Zariski-dense in the vacuum jets. $\square$

Status: proof = P1's refereed Theorem A + steps 1–3 (new, short) + exact rank computations. Not refereed.

## What a non-symmetric weakly QS vacuum field must satisfy
(a) $C=u\cdot B\equiv0$ near the point ($u\perp B$; in Boozer terms $C\propto MG/(\iota M-N)$ for vacuum, so
    quasi-poloidal $M=0$, or no toroidal field);
(b) $C\ne0$ and every 8-jet in $Z=\{\operatorname{rank}M_6\le162\}$ (no point jet-close to a seed in $R$);
(c) $C$ not a flux function: all field lines closed on an open set;
(d) the degenerate stratum of the test, $dF\wedge dG\equiv0$ with $G\not\equiv0$ (for (V0) only), or
    $G\equiv0$ (C7: then symmetric, `swarm/C7/resonant_vacuum_lemma.md`).

## Lemma 3 (proved, by hand): no symmetric vacuum field has a closed axis
Let $B=\nabla\chi$ be a vacuum field on a neighbourhood $V$ of a closed curve $\Gamma$, with nested compact flux tori
shrinking to $\Gamma$, field lines dense on a dense set of these tori. Then $B$ has no Euclidean symmetry.

*Proof.* Let $\xi\ne0$ be Killing with $L_\xi B=0$. Its flow maps field lines to field lines; the image of a dense
line of a torus $T$ is a line whose closure is the 2-torus $e^{\tau\xi}T$, which for small $\tau$ lies in $V$, hence
on one torus $T'$ of the family, and must equal $T'$. So the flow permutes the tori, and the core $\Gamma$ is
invariant: a compact union of orbits of a 1-parameter Euclidean group. Screw motions and translations have no
compact orbits, and the zero set of a rotation is a line; so $\xi$ is a rotation and $\Gamma$ a circle around its
axis. Then $B=\nabla\Psi\times\nabla\varphi+F\nabla\varphi$ with $F$ constant and $\Delta^*\Psi=\Psi_{RR}-\Psi_R/R+\Psi_{zz}=0$.
Each dense line lies in a level set of $\Psi$, so $\Psi$ is constant on the tori: $\Psi=g(\psi)$. If $g$ is
constant near $0$ the field is $F\nabla\varphi$ (all lines closed: excluded). Otherwise $\Psi$ has a strict local
extremum on the meridional section of $\Gamma$ (closed level curves around it), which the strong maximum principle
for $\Delta^*$ (elliptic, no zeroth-order term) forbids. $\square$

## Theorem V3 (global, modulo class (b)): weakly QS vacuum fields with a closed axis
Let $B=\nabla\chi$ be weakly quasisymmetric on a solid torus with nested flux tori around a regular closed magnetic
axis $\Gamma$ (Lemma 2's regularity), field lines dense on a dense set of tori. Then $C=u\cdot B=c(\psi)$, $c\not\equiv0$
near $\Gamma$, and on every shell where $c\ne0$ the adapted 8-jet of $(E,F,b,w,C,p')$ lies in the determinantal set
$Z=\{\operatorname{rank}M_6\le162\}$ at every point. In other words: such a field exists only in class (b); one point
with jet in $R$ (for instance any point whose jet is close to one of the seeds V1–V3, HV1–HV3) rules it out.

*Proof.* $C$ is a first integral (V2 step 1), constant on each torus with dense lines, so $c(\psi)$ by density
and continuity. $c\equiv0$ near $\Gamma$ contradicts Lemma 2. Where $c\ne0$, a point with jet in $R$ makes $B$
Euclidean-symmetric (V2), contradicting Lemma 3. $\square$

Note the contrast with $\nabla p\ne0$: there axisymmetric tokamak equilibria exist, so Theorem A gives "symmetric
or class (b)"; for vacuum the symmetric alternative is empty, so the statement is "class (b) or nothing".

## Evidence for the remaining step (class (b) near a closed axis)
P1's rank at helical vacuum jets approaching a critical line of the helical flux ($\partial_r\psi=\varepsilon=10^{-1},10^{-3},10^{-5}$,
O- and X-type): rank $M_6=163$ throughout (`near_axis_rank.py`, `.txt`, exact mod p). Nearness to an axis does not by
itself force $Z$. Route to close V3 (not done): expand $\operatorname{rank}M_6(J(r))$ at distance $r$ from a closed axis
in near-axis data; a non-zero leading minor in data of order $\le2$ (which exist for any axis) would make every
weakly QS vacuum field with a regular closed axis symmetric near the axis, contradicting Lemma 3.
Nonlinear Cartesian jet search (brief step 3): solver-limited at $N=13$ even next to exact solutions; no conclusion
(`jetsearch2.py`, `jetsearch2_N13*.txt`).

## Files
`lemma1_test_structure.md`, `check_identity.py` (V0); `modp.py`, `mode2d.py`, `special_lambda.py/.txt`,
`count3d.py/.txt` (V1); `vac_theoremA.py`, `vac_seeds_rational.py/.txt`, `vac_seeds_helical.py/.txt` (V2);
`lemma2_class_a_axis.md` (Lemma 2); this file (Lemma 3, V3); `near_axis_rank.py/.txt`; `jetsearch*.py/.txt`.
