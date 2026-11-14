# Lemma A: the strain of the symmetry field on a regular magnetic axis (M1)

**Setting** (as in L4's Lemma 2 and Theorem V3). $B=\nabla\chi$ a vacuum field near a regular magnetic axis $\Gamma$
($B\ne0$ on $\Gamma$); a weak quasisymmetry $u$ of class $C^2$ up to $\Gamma$: $\operatorname{div}u=0$, $[u,B]=0$,
$u(|B|^2)=0$, $B\times u=\nabla\tilde\psi$, $\tilde\psi\in C^3$, $\tilde\psi|_\Gamma=0$, $\nabla\tilde\psi|_\Gamma=0$, with
non-degenerate transverse Hessian $Q$ on $\Gamma$; $C=u\cdot B=c(\tilde\psi)$ (true on tori with dense lines, V3).
Notation on $\Gamma$: arclength $\ell$, $t=B/|B|$, $J$ = rotation by $+90^\circ$ in the normal plane ($t\times a=Ja$),
$k$ = curvature vector of $\Gamma$, $G=(\nabla B)_{\perp\perp}$ (symmetric: $\nabla B=\nabla\nabla\chi$),
$Q=q_0I+P$ with $P$ traceless, $S=\operatorname{sym}\nabla u$.

**Lemma A.**
0. If $\Gamma$ is closed, $c(0)\ne0$; so after $u\to u/c(\tilde\psi)$ (V2, step 2) we may assume $u\cdot B\equiv1$, and then
   $|B|=B_0$ is constant on $\Gamma$ and $u=t/B_0$ there.
1. On $\Gamma$: $S\,t=0$ and $S|_\perp=(G-B_0JP)/B_0^2$.
2. In any orthonormal normal frame along $\Gamma$ turning with rate $\omega$ relative to parallel transport,
   $$\dot k+B_0\,S\,k+(q_0+\omega)\,J\,k=0,\qquad q_0=\tfrac12\operatorname{tr}Q=-\tfrac{B_0}2\,t\cdot\operatorname{curl}u .$$
   In the Frenet frame ($\omega=\tau$, $k=\kappa n$):
   $$S|_\perp=-\frac1{B_0}\begin{pmatrix}\dot\kappa/\kappa & q_0+\tau\\ q_0+\tau & -\dot\kappa/\kappa\end{pmatrix}.$$
   Also $\dot q_0=-B_0\operatorname{tr}(PS)$ and $\dot P=-2(q_0+\omega)JP-2B_0q_0S$.
3. (a) $\kappa>0$ everywhere on $\Gamma$ unless $\Gamma$ is straight. (b) If $\Gamma$ is closed, $S|_\Gamma\not\equiv0$:
   the symmetry field is not even infinitesimally Killing along a closed axis.

**Proof.** 0. If $c(0)=0$ then $C=O(r^2)$ near $\Gamma$ (as $\tilde\psi=O(r^2)$), and Lemma 2 (ii)-(iii) of L4 applies verbatim
(it uses $C\equiv0$ only through $u_0\cdot B=0$ and the first-order term of $C$): $\Gamma$ is straight. Lemma 2 (i) and its
remark give $u\parallel t$ on $\Gamma$ and $\partial_\ell|B|=0$; with $u\cdot B=1$, $u=t/B_0$.

1. $S\,B=0$ holds everywhere: $(L_ug)(B,\cdot)=L_uB^\flat-g([u,B],\cdot)=d(u\cdot B)+i_u\,dB^\flat=0$. For $r$ normal at
$x\in\Gamma$ expand $B\times u=\nabla\tilde\psi$ to first order: $B_0\,t\times(\nabla u\,r)+(\nabla B\,r)\times t/B_0=Qr+O(r^2)$,
i.e. $J\,[B_0(\nabla u)_{\perp\perp}-G/B_0]\,r=Qr$, so $(\nabla u)_{\perp\perp}=-JQ/B_0+G/B_0^2$. Its symmetric part is
$-JP/B_0+G/B_0^2$ ($\operatorname{sym}(JQ)=JP$ since $JP=-PJ$).

2. Field lines near $\Gamma$: $r'=Ar+O(r^2)$ with $A=G/B_0-\omega J$. $\tilde\psi=\tfrac12r^TQr+O(r^3)$ is conserved,
so $\dot Q=-(A^TQ+QA)$; with $G=B_0^2S+B_0JP$ this gives the stated $\dot q_0,\dot P$ (`lemma_A_check.py` (1)).
Vacuum gives $\nabla_\perp|B|^2=2B_0^2k$ on $\Gamma$ (L4 Lemma 2 (iii)), so $|B|^2=B_0^2(1+2k\cdot r)+O(r^2)$. Write
$u=B/B_0^2+W$ ($B_0$ constant), $W|_\Gamma=0$, $(\nabla W)_{\perp\perp}=-JQ/B_0$. Then to first order
$B(|B|^2)/B_0^2=2B_0\,\tfrac{d}{d\ell}(k\cdot r)=2B_0(\dot k\cdot r+k\cdot Ar)$ and $W(|B|^2)=-2B_0\,k\cdot JQr$, so
$u(|B|^2)=0$ gives $\dot k+(A^T+QJ)k=0$, and $A^T+QJ=B_0S+(q_0+\omega)J$. Finally
$\operatorname{tr}Q=\Delta\tilde\psi|_\Gamma=\operatorname{div}(B\times u)=u\cdot\operatorname{curl}B-B\cdot\operatorname{curl}u$, and
$\operatorname{curl}B=0$. In the Frenet frame $k$ has components $(\kappa,0)$, so $\dot k=(\dot\kappa,0)$ and
$B_0\kappa\,Sn=-\dot\kappa\, n-(q_0+\tau)\kappa\, b$; $S|_\perp$ is symmetric and traceless.

3. (a) The equation for $k$ in a parallel frame is linear, $\dot k=-(B_0S+q_0J)k$: one zero of $k$ forces $k\equiv0$.
(b) If $S\equiv0$ on $\Gamma$: $\dot q_0=0$, $\dot\kappa=0$, $\tau=-q_0$ constant. A curve with constant $\kappa>0$ and
constant $\tau$ is a circular helix, closed only if $\tau=0$; then $q_0=0$, but $Q$ is definite (nested tori), so
$q_0\ne0$. $\square$

**Checks** (`lemma_A_check.py`, output `lemma_A_check.txt`, exact sympy):
(1) the matrix identities; (2) for the first-order near-axis QS solution of Landreman-Sengupta-Plunk
(`refs/near_axis_quasisymmetry.tex` l. 245-256, any helicity $N$, vacuum), $S$ computed from the Boozer map
$\tilde u=G_0^{-1}\partial_\varphi$ equals the Frenet formula once $\sigma'$ is eliminated with the $\sigma$ equation
(diagonal $-\dot\kappa/\kappa$ and off-diagonal $\sigma'\kappa^2/(2\bar\eta^2)=-(q_0+\tau)$); (3) helical vacuum fields
(screw Killing $u$): on the helical axis $\tau=k/(1+k^2R_a^2)=-q_0$, as $S=0$ requires.

**Remarks.**
- Symmetric cases. Axisymmetric vacuum: a circle has $\tau=0$, so $S=0$ needs $q_0=0$, i.e. a traceless Hessian of the
  poloidal flux at the critical point, which is $\Delta^*\Psi=\Psi_{RR}+\Psi_{ZZ}=0$ there: the local form of L4's Lemma 3
  (no O-point). With pressure $p(\psi)$ the same computation gives $q_0\to q_0-j/(2B_0)$, $j=t\cdot\operatorname{curl}B$
  (now $G$ has the antisymmetric part $\tfrac j2J$), so $S=0$ on a circle is possible when $q_0=j/(2B_0)$: tokamaks.
- $q_0+\tau=-\tfrac12\kappa^2\sigma'/\bar\eta^2$ and $\dot\kappa/\kappa$ are the two first-order "non-symmetry" quantities of the
  near-axis theory; Lemma A identifies them with the strain of $u$ on the axis, without Boozer coordinates and for weak QS.
- 3(a) is the known requirement $\kappa\ne0$ of QS near-axis expansions, here for the weak (local) definition.
- Consequence for P1's criterion: at every axis point with $S\ne0$ (a non-empty open arc of $\Gamma$ by 3(b) and
  continuity) the jet of $u$ is a formal kernel vector with non-zero 0-jet, so such points and
  their neighbours have jets in $Z$ for the trivial reason. See `theorem.md` for what this implies for the near-axis route.
