# Lemma 2: the class C = u.B = 0 cannot contain a regular magnetic axis (L4)

**Setting.** $B$ a $C^2$ field, $\operatorname{div}B=0$, near a segment $\Gamma$ of a regular magnetic axis:
$B\ne0$ on $\Gamma$, a $C^3$ flux function $\psi$ with $\psi|_\Gamma=0$, $\nabla\psi|_\Gamma=0$ and positive-definite
transverse Hessian $Q(x)$ on $\Gamma$. Weak QS: a $C^2$ field $u$ with $B\times u=\nabla\psi$, $\operatorname{div}u=0$,
$[u,B]=0$, $u(F)=0$, $F=|B|^2$. Let $C=u\cdot B$.

**Lemma 2.** (i) On $\Gamma$, $u$ is tangent to $\Gamma$. (ii) If $C\equiv0$ near $\Gamma$, then $u=0$ on
$\Gamma$, the transverse part of $\nabla u$ there is $L_\perp=-JQ/|B|$ ($J$ = rotation by $+90^\circ$ in the
normal plane, oriented by $B$), invertible, and $\nabla_\perp F=0$ on $\Gamma$. (iii) If moreover the curvature
vector of $\Gamma$ satisfies $\kappa=\nabla_\perp\ln|B|$ on $\Gamma$ — true for every vacuum field and every
equilibrium $(\nabla\times B)\times B=\nabla p$ with $p=p(\psi)$ — then $\kappa\equiv0$: $\Gamma$ is straight. Hence a
weakly QS vacuum field (or equilibrium) with nested surfaces around a regular **closed** magnetic axis has
$C\not\equiv0$ near the axis.

**Proof.** Fix $x\in\Gamma$, coordinates $r\in\mathbb R^2$ in the normal plane, $e_\parallel=B/|B|$.
Write $u(x+r)=u_0+Lr+O(r^2)$, $\nabla\psi(x+r)=Qr+O(r^2)$ (the axial component of $\nabla\psi$ is $O(r^2)$ as
$\psi=O(r^2)$ along $\Gamma$).
(i) $u\cdot\nabla\psi=0$ at first order gives $(u_0)_\perp\cdot Qr=0$ for all $r$, so $(u_0)_\perp=0$.
(ii) $C\equiv0$: at zeroth order $u_0\cdot B=0$ with $u_0\parallel B$, so $u_0=0$. Then $B\times u=\nabla\psi$ at
first order has no $(\nabla_rB)\times u_0$ term: $B(x)\times(Lr)=|B|\,J(L_\perp r)=Qr$, so $L_\perp=-JQ/|B|$
(for $C\ne0$ this formula is false: e.g. $u=\partial_\varphi$ at an axisymmetric axis has $L_\perp=0$). At first order
$(Lr)\cdot B(x)=|B|\,\ell\cdot r=0$, where $\ell\cdot r$ is the axial component of $Lr$: $\ell=0$, $L=L_\perp$.
Then $u(F)(x+r)=(L_\perp r)\cdot\nabla_\perp F(x)+O(r^2)=0$ for all $r$ gives $L_\perp^{T}\nabla_\perp F(x)=0$, so
$\nabla_\perp F(x)=0$ since $L_\perp$ is invertible.
(iii) Vacuum: $(B\cdot\nabla)B=\nabla(B^2/2)$, and $(B\cdot\nabla)B=|B|(e_\parallel\cdot\nabla|B|)\,e_\parallel+|B|^2\kappa$,
so $\kappa=\nabla_\perp|B|/|B|$ everywhere. Equilibrium: $(B\cdot\nabla)B=\nabla(B^2/2)+\nabla p$ and
$\nabla p=p'(\psi)\nabla\psi=0$ on $\Gamma$, so the same holds on $\Gamma$. With (ii), $\kappa=0$ on $\Gamma$. A closed
curve has $\kappa\ne0$ somewhere. $\square$

**Remarks.**
- No analyticity, no compactness of the surfaces, no force balance beyond (iii). Only the first-order jets of
  $u$ and $F$ on the axis are used.
- In Boozer terms for vacuum, $C\propto MG/(\iota M-N)$ with $G\ne0$ (a single-valued potential is impossible on
  compact invariant tori), so $C\equiv0$ is quasi-poloidal symmetry ($M=0$); the lemma is the exact form of
  "QP is impossible near the axis because $|B|$ varies across the axis like its curvature".
- For equilibria with $\nabla p\ne0$, $C\equiv0$ is P1's class (a) ($J\cdot B\equiv0$); C2/A05 excluded a regular
  closed axis there by another route. Lemma 2 gives it in one line from (i)-(ii).
- Fact (i) also gives, for $C\ne0$: $u_0=(C/|B|)e_\parallel\ne0$, so $\partial_\parallel F=0$ on $\Gamma$:
  $|B|$ is constant along a regular axis of any weakly QS field with $C\ne0$ (QA/QH).
