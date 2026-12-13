# Infinite transverse order

**Evidence levels are given per item.** Notation as in [proof.md](proof.md). By Lemma 3 there, $j=\infty$ requires $A(0)\ne0$.

## 1. Isodynamic rotational shells are one field up to a flux factor

**Scaling symmetry (exact, elementary).** Let $B$ be an MHS field with $B\cdot\nabla\psi=0$ and $|B|^2=\Phi(\psi)$ on an open set. For any smooth positive $\lambda(\psi)$, $\lambda B$ is again an MHS field with the same surfaces and
$$
 p_\lambda'=\lambda^2p'-\lambda\lambda'\Phi .
$$
Indeed $\operatorname{curl}(\lambda B)=\lambda J+\lambda'\nabla\psi\times B$ and $(\nabla\psi\times B)\times B=-|B|^2\nabla\psi$. No symmetry is used.

So the "one free profile" in the brief's [first test](BRIEF_NOTES.md#first-test) is this symmetry, not a family of different surfaces. In the profile equations (E0)–(E2) of [isodynamic_jets.py](brief/isodynamic_jets.py) it acts by $\Phi\to\lambda^2\Phi$, $a\to\lambda^2a$, $P\to\lambda P$, $\mathcal K\to\lambda\mathcal K$, $d\psi\to\lambda\,d\psi$ ([defect.py](defect.py), part 3, exact). One may normalize $|B|\equiv1$. Then $P'=\tfrac32P^2$ and (E0), (E1) are two ODEs for $(a,\mathcal K)$: a finite-parameter family. This agrees with the literature as far as a search shows: Bishop and Taylor (1986) find one configuration of toroidal surfaces carrying more than one equilibrium, the isodynamic one of Palumbo (1968). I did not read the papers.

**Local existence, and closure of the neighbouring curves (CLAIM).** With $\Phi\equiv1$ the profiles are analytic. Let $\gamma_0$ be one closed curve of the reduced system at $\psi_0$:
$$
 \psi_\rho=f=\rho(\mathcal K-\rho^2P/2),\qquad \psi_Z^2=c(\rho^2),\qquad \oint\text{ closes iff } I=\mathcal KE_0-\tfrac P2E_1=0 .
$$
The brief's script finds such curves by a sign change of $I$ (numerical, 25 digits; for example $\mathcal K=1.9$, $P=1.0627$, $\rho^2\in[2.19,5.27]$, with $f\ne0$ at both turning points). $\gamma_0$ is analytic through the turning points, since $\rho(Z)$ solves $\rho_{ZZ}=\tfrac12\partial_\rho(c/f^2)$ there. Cauchy–Kovalevskaya for Grad–Shafranov with data $\psi=\psi_0$, $|\nabla\psi|=\sqrt{f^2+c}$ on $\gamma_0$ gives an analytic solution near all of $\gamma_0$. Near a point with $\psi_Z\ne0$ the quadrature solution of the integrable system has the same Cauchy data, so the two agree there. Hence $|B|^2-\Phi(\psi)$ vanishes on an open set and, being analytic on a connected collar, everywhere. The level curves near $\gamma_0$ are closed because $\gamma_0$ is a compact regular level set.

So closure of one meridian gives a local axisymmetric isodynamic shell. This replaces the brief's proposed propagation of the closing integral and its turning-point analysis. It bears on the local version of [5057053f](../../knowledge/graph/5057053f.md) (yes, subject to an interval-arithmetic proof of the sign change, or to the literature).

## 2. Jets of a rotational side at $j=\infty$

If the rotational side is isodynamic to infinite order at $T_0$, its profile jets at $\psi_0$ solve (E0)–(E2) formally and the meridian of $T_0$ is a closed curve $\gamma_0$ as in §1 (the first integral $\psi_\rho/\rho+\rho^2P/2=\mathcal K$ needs only $j\ge2$, see Lemma 3 of proof.md). So **the jets of $B$ on $T_0$ are those of $\lambda(\psi)B_1$**, $B_1$ a unit-strength shell of §1 and $\lambda$ a formal series. In particular the meridian is one of a finite-parameter family of curves.

## 3. A rotational side that is isodynamic to all orders at $T_0$ and angular inside

**Answer: yes (existence CLAIM; angular on every inner torus heuristic).**

*Construction.* Take a shell of §1 with profiles $(p,a)$, $a=A^2$. Keep $p$ and replace $a$ by $a+\delta(\psi)$ with $\delta$ smooth, flat at $\psi_0$, zero for $\psi\ge\psi_0$ and of one sign for $\psi<\psi_0$. Solve Grad–Shafranov inward from $\gamma_0$ with the old Cauchy data. In the coordinates $(\psi,\vartheta)$ along the normal flow, with unknowns the position, the tangent angle, $\log|\partial_\vartheta x|$ and $\log|\nabla\psi|$, this is a first-order system
$$
 \partial_\psi U=\mathcal F\big(\psi,U,\partial_\vartheta U\big),
$$
analytic in $(U,\partial_\vartheta U)$ and smooth in $\psi$, because the profiles enter only as functions of the evolution variable. The Cauchy–Kovalevskaya theorem in the form of Nirenberg and Nishida needs exactly this. It gives a solution on a one-sided collar, analytic along the curves and smooth across. Its jets at $T_0$ are unchanged, hence isodynamic to all orders. I did not write out the scale of Banach spaces.

*Why the strength varies on every inner torus.* For any Grad–Shafranov solution and any function $\Phi(\psi)$ put $\Theta=|\nabla\psi|^2+a(\psi)-\rho^2\Phi(\psi)$, so $|B|^2=\Phi(\psi)+\Theta/\rho^2$, and $P=p'+\Phi'/2$. Then (exact, [defect.py](defect.py) part 1)
$$
 N\Theta=2(k+z)\Theta+2\mathcal Q,\qquad \mathcal Q=\rho^2\Phi k-a(k+z)-\rho^2P|\nabla\psi| .
$$
The derivative $a'$ has dropped out. On the unperturbed shell $\Theta=\mathcal Q=0$. With $a\to a+\delta$ the explicit change of $\mathcal Q$ is $-\delta(k+z)+\rho^2P\delta/(2|\nabla\psi|)$; the changes through the displacement of the level curves are of the size of $\Delta_1=\int_{\psi_0}^\psi\delta$, which is $O(|\xi|\,|\delta|)$ for monotone $\delta$. Integrating along the normal flow,
$$
 |B|^2\big|_{T_\psi}=\Phi(\psi)-\Delta_1(\psi)\,\frac{2\Phi\mathcal K-aP}{(\rho^2\Phi-a)^2}+\dots
$$
(defect.py part 2, exact for the coefficient). The coefficient is not constant on a meridian when $2\Phi\mathcal K\ne aP$; in the brief's example $2\Phi\mathcal K-aP=2.74$. The remainder should be $O(|\xi|\Delta_1)$ in a slightly smaller analytic norm by Duhamel's formula in the Nirenberg–Nishida scale. That estimate is not written; until it is, accumulation of other isodynamic tori at $T_0$ is not excluded for a given $\delta$.

So the case $j=\infty$ of the brief is not empty on the rotational side.

## 4. What is open at $j=\infty$

Both questions, and nothing in the present methods reaches them.

* **(L).** No Fourier coefficient of $|B|^2$ has a finite order at $T_0$, so the persistence argument has no input. If the outer line differs from that of $R$, the outer generator $K_+$ is a smooth field across $T_0$ with $K_+|B|^2$ flat on $T_0$ from both sides. With $R|B|^2=0$ inside this only repeats that $d_S|B|^2$ is flat. No contradiction is visible.
* **(R) with a common line.**
  * *Carleman (S6).* The binormal is tangent to infinite order: by Lemma 1 of proof.md its transversality is $F_*$, flat.
  * *High modes.* $a_{21}$ is flat at the join. On an exactly isodynamic reference $H\equiv0$, the slow block of determinant §4 observes only $(s,h)$ through $Js$, and $(w,r)$ are unobservable, so $a_{21}\equiv0$.
  * *Low modes.* In (B6) of proof.md the coefficient of $s_0$ is flat, so (B5) has no power of $\xi$ to offer.

**A concrete next test for the high modes.** $\mathcal D(in)=\sum a_i(in)^i$ has real coefficients, so its real and imaginary parts are separate polynomials in $n$: the odd one with top coefficient $a_{21}$ and the even one with top coefficient $a_{20}$. The high-mode estimate of X155 continuation §4 works with either part: if $a_{20}$ has finite order at the join, then $n^{-20}\operatorname{Re}\mathcal D(in)\to\pm a_{20}$ in $C^{J_0}$ uniformly on the collar, whatever $a_{21}$ does, at the cost of one more power of $n$, which further angular derivatives of the errors pay. So **at $j=\infty$ the high modes are controlled if $a_{20}$ is not flat on the jets of §2.** This is a finite computation on the explicit differential field of §1 ($\rho,a,P,\mathcal K$, $\sqrt{\rho^2\Phi-a}$, $\sqrt{c}$). See [NOTES](NOTES.md) for the attempt in this lane.

The fixed modes would then need their own argument. On an isodynamic reference the linear system (3) of X155 in a mode $n\ne0$ says: a marginal perturbation of the equilibrium that keeps $|B|$ constant on the perturbed surfaces to first order. The equilibrium part alone is an ODE in $\psi$ for the poloidal harmonics, regular off the resonances of that $n$.

**Relation to the interior-shell question.** By Theorems 1 and 2 and [22ddbfcd](../../knowledge/graph/22ddbfcd.md), in a regular foliation whose tori are angular except for isolated isodynamic tori of finite order, a rotation on one open shell holds everywhere. A flat departure from a rotation at a single torus between angular tori can therefore happen only at a torus whose jets are those of $\lambda(\psi)B_1$ (§2). A counterexample is an angular shell $0<s<\epsilon$ that is not rotational, with either line, whose inner boundary carries these jets: the question [3899a3d5](../../knowledge/graph/3899a3d5.md) with a prescribed, formally isodynamic and rotational inner boundary. The other places left are accumulating isodynamic tori and isodynamic intervals.

Sources: [Bishop and Taylor, abstract](https://www.microsoft.com/en-us/research/?p=232195) · [Schief, Nested toroidal flux surfaces in magnetohydrostatics](https://ui.adsabs.harvard.edu/abs/10.1017/S0022377803002472) · [a 2026 preprint noting gaps in the Palumbo–Balzano axisymmetry claim](https://arxiv.org/pdf/2606.13462).
