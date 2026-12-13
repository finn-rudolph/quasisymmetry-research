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

**(L) is open, and nothing in the present methods reaches it.** No Fourier coefficient of $|B|^2$ has a finite order at $T_0$, so the persistence argument has no input. If the outer line differs from that of $R$, the outer generator $K_+$ is a smooth field across $T_0$ with $K_+|B|^2$ flat on $T_0$ from both sides. With $R|B|^2=0$ inside this only repeats that $d_S|B|^2$ is flat. In joint Boozer angles every combination $N\partial_\vartheta+M\partial_\varphi$ satisfies all the angular identities to infinite order on $T_0$. No contradiction is visible.

**(R) with a common line is open only in a band of high modes.** Here $A(\psi_0)\ne0$ by Lemma 3.

* *Zero mode:* $o(F)$, X155 continuation §1, unchanged.
* *Every fixed mode $n\ne0$:* $O(F^{3/2-\tau})$ by **Proposition B of proof.md, which holds for $j=\infty$** (CLAIM, internally checked). Its only input from the order is the two-point condition (T), and Lemma 4(b) there gets (T) on every meridian from the maximum and the minimum of $H$. There is no resonance condition. An earlier version of this note listed the resonant modes $n=\pm1$ as part of the gap. They are not.
* *High modes:* open in general. Closed below under a bound on the tangential derivatives of the normalized strength profile (Theorem D, CLAIM in outline): what remains is a band of modes on tori whose normalized strength profile has large tangential derivatives. The three known tools fail as follows.
  * *Carleman (S6).* The binormal is tangent to infinite order: by Lemma 1 of proof.md its transversality is $F_*$, flat.
  * *X155's polynomial.* It vanishes identically on isodynamic jets (below), so all its coefficients are flat at the join.
  * *Summing Proposition B over $n$.* Its constants on a meridian are polynomial in $n$, which is harmless: the modes $|n|>F^{-\sigma}$ are $o(F)$ by smoothness for any $\sigma>0$, and a polynomial loss on the rest costs a small power of $F$. The transverse Gronwall factor $\exp(Cn^a\xi)$ is not harmless, and it is the obstruction.

**The polynomial on isodynamic jets (exact, [poly_jets.py](poly_jets.py), block I).** I evaluated X155's determinant $\mathcal D(n)$ of determinant (16) in exact rational arithmetic on the unit-strength isodynamic field of §1, at three rational points of the family. One of them is close to the brief's closed meridian ($\mathcal K=19/10$, $P=1.0612$ against $1.0627$).

* $\mathcal D(n)\equiv0$ as a polynomial in $n$. So at $j=\infty$ every coefficient $a_i$ is flat at the join, not only $a_{21}$. Before the computation I had hoped to use the top even coefficient $a_{20}$, since the real and imaginary parts of $\mathcal D(in)$ are separate polynomials in $n$. That is dead.
* The rows $\mathsf C_0,\dots,\mathsf C_9$ have rank 6 for $n=2,3,7$ and rank 4 for $n=1$. The columns of $w$ and $r$ vanish identically.
* The six-variable determinant $\mathcal D_6(n)=\det(\mathsf C_0,\dots,\mathsf C_5$ on the six columns $y,d,u,e,s,h)$ has degree 16 with nonzero top coefficient at the first and the third point, and $\mathcal D_6(0)=\mathcal D_6(\pm i)=0$.

**Where $w$ and $r$ enter (exact, for every reference, [wr_columns.py](wr_columns.py)).** The six fields $Z^{(6)}=(y,d,u,e,s,h)$ form a closed $P$-system. $Pw=p_uw+DI'r+\dots$ and $Pr$ contain no other $w,r$. The constraint row contains $w$ with coefficient exactly $H$ and does not contain $r$. With $\mathsf C_{i+1}=T\mathsf C_i+\mathsf C_iM$ this gives the two columns in closed form:
$$
 (\mathsf C_i)_w=(T+p_u)^iH,\qquad (\mathsf C_{i+1})_r=T(\mathsf C_i)_r+D\,I'\,(\mathsf C_i)_w,\quad(\mathsf C_0)_r=0 .
$$
So both columns are combinations of $H,TH,\dots,T^iH$ along the meridian. Expanding the determinant along them, **$\mathcal D(D)$ is exactly a bilinear expression in the tangential jets of $H$ of order at most 7, whose coefficients are the $6\times6$ minors of the six-column block.** This explains the vanishing on isodynamic jets and the order $2j$ of Proposition A.

*Consistency check of the quadratic scaling (exact rational arithmetic, [bilinear_check.py](bilinear_check.py), [bilinear_check.txt](bilinear_check.txt)).* On the reference J of poly_jets.py with $j=1$, where $H=O(\xi)$ (a regular profile, not an equilibrium), $\mathcal D(n)\equiv0$ at $\xi=0$, and for every $i=3,\dots,21$ the ratio $a_i(\xi)/a_i(\xi/2)$ at $\xi=1/80$ lies between $3.99$ and $4.16$ and approaches 4 along $\xi=1/20,1/40,1/80$. So every coefficient is $O(\xi^2)$, as the bilinear formula says, and $a_i/a_{21}$ stays bounded as $\xi\to0$. The bounds are large at this reference (up to $1.8\cdot10^{19}$ for $i=4$ at $\xi=1/160$), which only affects the constant $C_1$ of Lemma 8 below. This is one reference with one profile; it is a check of the formula, not of Lemma 8.

**Lemma 6 (degree and top coefficient of $\mathcal D_6$; proved from X155's exact rows, checked exactly in [n6.py](n6.py)).** For every rotational reference, $\mathcal D_6$ has degree at most 16 in $D$, and
$$
 a^{(6)}_{16}=J^2\,I'\,\det(\mathrm{fast})\;\mathsf K ,
$$
where $\mathrm{fast}$ is the $4\times4$ block of determinant §2, $\det(\mathrm{fast})=(\beta J-A^2\chi^2B_0)/\rho^2$, and $\mathsf K$ is the Krylov determinant of the fast row, that is the **first factor of $a_{21}$** in determinant §3.

*Proof.* Use $D=\lambda^2$ and the column weights $(0,1,1,2,3,5,1,3)$. Every $P$-row has order at most one plus its weight and the constraint row has order at most 5 (asserted in check_rows.py and again in n6.py). Its part of order 5 is $\mathsf C^5=Js+Hw$, and $\mathsf C^5M_1=0$ because the rows $s,w$ of the principal matrix $M_1$ vanish. So $\mathsf C_1=T\mathsf C_0+\mathsf C_0M$ has order at most 5 and $\mathsf C_i$ has order at most $4+i$ for $i\ge1$. The six columns have total weight 8. Hence the degree in $\lambda$ of $\mathcal D_6$ is at most $5+(5+6+7+8+9)-8=32$.

The coefficient of $\lambda^{32}$ is the determinant of the top parts: $\mathsf C^5$, $\mathsf R_1=T\mathsf C^5+\mathsf C^5M_0+\mathsf C^4M_1$, and $\mathsf R_1M_1^k$, $k=1,\dots,4$, on the six columns. The column $h$ of $M_1$ vanishes, so only $\mathsf R_1$ has an entry there, and it is $J\,I'$. The row $\mathsf C^5$ has the single entry $J$ in the column $s$. What remains is $\det\big(\mathsf L\,\mathrm{fast}^k\big)_{k=1..4}=\det(\mathrm{fast})\,\mathsf K$ with $\mathsf L$ the fast part of $\mathsf R_1$, which is the row of determinant §3. $\square$

n6.py confirms the symbolic statements, and at three base points (Solov'ev, two isodynamic) the top coefficient found by interpolation equals both $\det(\text{top parts})$ and the closed form, with ratio exactly 1. [d6_general.py](d6_general.py) finds degree 16 also on the test reference J and with a flux factor $\lambda(\psi)$, $\lambda'\ne0$ (block L: $\mathcal D\equiv0$ again, $\mathcal D_6$ unchanged).

**Consequence: (N6) holds.** By determinant §3 the first factor is nonzero where $\beta\ne0$ and $(m,\widehat S)\ne(0,0)$. On an isodynamic join $\widehat S=-2t(1+\eta)$ (proof.md §3), $\det(\mathrm{fast})=\beta J/\rho^2$ and $J=(1+\eta)\beta$. So on the join $a^{(6)}_{16}$ is analytic and nonzero wherever $\beta\ne0$ and $t=T\log\rho\ne0$. For $j\ge2$, $\beta\ne0$ on the whole join. Hence:

> **(N6)** On a collar of the join $\mathcal D_6$ has degree at most 16 in $D$, and on the join its coefficient $a^{(6)}_{16}$ has finite order at every point.

### Proposition C: a departure from the rotation is beyond all orders in the strength variation

**Proposition C (CLAIM, internally checked).** Let the line be common and $A(\psi_0)\ne0$; $j$ is arbitrary. Put $\mathfrak h_\epsilon=\sup_{D_\epsilon}|H|$, where $H=\rho\,T|B_*|^2/(2b^2)$ measures the variation of the strength of the rotational reference along its tori. Then for every $N$ there is $C_N$ with
$$
 \sup_{D_\epsilon}|K-R|\le C_N\,\mathfrak h_\epsilon^{\,N}\qquad\text{for all small }\epsilon .
$$
In particular $K=R$ on $D_\epsilon$ if the reference is isodynamic on $D_\epsilon$. Since $|B|^2-|B_*|^2=O(F^{1-\tau})$, the same holds with the tangential variation of the actual strength in place of $\mathfrak h_\epsilon$.

*Proof.* Let $F=F_\epsilon>0$. The rows $\mathsf C_i$, $i\le5$, give
$$
 \mathsf C^{(6)}_i(D)\,Z^{(6)}=-(\mathsf C_i)_w\,w-(\mathsf C_i)_r\,r+\mathcal E .
$$
Multiply by the adjugate of the $6\times6$ block: $\mathcal D_6(D)\,(y,d,u)=\sum_{k\le5}T^kH\cdot\mathcal Q_k(D)(w,r)+\mathcal E$ with polynomials $\mathcal Q_k$ in $D$ with smooth coefficients. By interpolation along the closed meridians $|T^kH|\le C_\tau\mathfrak h_\epsilon^{1-\tau}$ on $D_\epsilon$. The fields $w=A\,Xs+Xh$ and $r=A\,Xh$ and their angular derivatives are $O(F^{1-\tau})$ by (1) of continuation §1. So the mode $n$ of the right side is at most $C_m|n|^{-m}(\mathfrak h_\epsilon^{1-\tau}F^{1-\tau}+F^{2-\tau})$ for every $m$. Now run continuation §4 with $p_n=(in)^{-16}\mathcal D_6(in)$, $J_0$ the largest local order of $a^{(6)}_{16}$ and steps $d_*=F^\delta$: for $|n|\ge n_0$
$$
 |f_n|\le C|n|^{-2}\Big(F^{-\delta J_0}\big(\mathfrak h_\epsilon^{1-\tau}F^{1-\tau}+F^{2-\tau}\big)+F^{1-\tau+\delta}\Big),\qquad f=y,d,u .
$$
Take $\tau=\delta/2$ and $\delta J_0<1/2$. The zero mode is $o(F)$ and the modes $0<|n|<n_0$ are $O(F^{5/4})$ by Proposition B. At a point where $|K-R|\ge F/2$ the sum gives $F\le o(F)+C\,\mathfrak h_\epsilon^{1-\tau}F^{1-\tau-\delta J_0}$, that is
$$
 F^{\delta(J_0+1/2)}\le C\,\mathfrak h_\epsilon^{1-\delta/2}.
$$
$\delta>0$ is arbitrary. $\square$

For $j<\infty$ this is weaker than Theorem 2 and says nothing new. Its use is at $j=\infty$.

### A first closure: relative finite type

By Proposition C a counterexample to (R) at $j=\infty$ must have $F_\epsilon\le C_N\mathfrak h_\epsilon^N$: the strength variation of the reference is enormous against the departure. Then the eight-variable polynomial is the natural tool, because it needs only a lower bound by a power of $\mathfrak h$. Continuation §4 closes the argument under the following condition on the rotational reference alone. Theorem D below needs less: one good point on each meridian instead of one near every point.

> **(RFT), relative finite type.** There are integers $J,M$ and $n_0$ such that for all small $\epsilon$, every point $x$ of the meridian $\xi=\epsilon$ and every $|n|\ge n_0$, some tangential derivative $T^kp_n(x)$, $k\le J$, of $p_n=(in)^{-21}\mathcal D(in)$ has modulus at least $\mathfrak h_\epsilon^M$.

*(RFT) gives $K=R$ (CLAIM, same status as Proposition C).* Suppose not, and let $\epsilon$ be such that $F_\epsilon$ is attained on the meridian $\xi=\epsilon$. Steps of length $d_*=F^\delta\le\mathfrak h_\epsilon^{N\delta}$ along the meridian from a maximum point reach a point with $|p_n|\ge c\,\mathfrak h_\epsilon^Md_*^J\ge cF^{M/N+\delta J}$. There $|f_n|\le C|n|^{-2}F^{2-\tau-M/N-\delta J}$, and moving back costs $F^{1-\tau+\delta}$. Both exponents exceed one for small $\delta$, $\tau<\delta$ and large $N$. With the zero mode and Proposition B this contradicts the choice of the point.

What is known about (RFT):

* By the bilinear formula above it is a statement about a quadratic differential expression in the profile $\ell\mapsto H(\epsilon,\ell)$ on single meridians. The top coefficient is exactly $-\mathcal G^2\,(2\dot\Lambda-\Lambda^2+2\Lambda\nu+4\mu\mathcal G)$ times the first factor (part B of [second_factor.py](second_factor.py)).
* Every meridian has *some* good point for the second factor of $a_{21}$, with a pure constant (Lemma 5 below, proved).
* (RFT) asks more: a good point near *every* point, also for the first factor, and for $p_n$ in place of $a_{21}$.
* The lower coefficients of $\mathcal D$ compete with $a_{21}$ for $n$ between $n_0$ and a negative power of $\mathfrak h_\epsilon$. For $j<\infty$ Taylor's formula at the join settles all of this. For $j=\infty$ the normalized profile $H(\epsilon,\cdot)/\mathfrak h_0(\epsilon)$ has tangential derivatives bounded only by $\mathfrak h^{-\tau}$, and no limit as $\epsilon\to0$.
* (RFT) holds, with $M$ slightly above 2, when the departure has a regular shape, $H(\xi,\ell)=\Delta(\xi)\,(\chi(\ell)+o(1))$ in $C^J$ with $\chi$ analytic and not zero, as for the rotational sides built in §3 with monotone $\delta$, provided the leading quadratic expression in $\chi$ is not identically zero (heuristic).

**Lemma 5 (a good point on every meridian; proved, elementary).** Let $\mathcal G$ and $q$ be smooth and periodic with period $\ell_0$, $|q|\le Q$, and $\min\mathcal G\le0\le\max\mathcal G$. Then
$$
 \sup\big|3\dot{\mathcal G}^2-2\mathcal G\ddot{\mathcal G}-q\,\mathcal G^2\big|\ \ge\ c_0\,\sup|\mathcal G|^2,\qquad c_0=c_0(Q,\ell_0)>0 .
$$
*Proof.* The expression is even in $\mathcal G$, so let $\mathcal G(x_1)=\mathfrak g=\sup|\mathcal G|>0$. On the largest open arc around $x_1$ with $\mathcal G>0$ put $\Gamma=(\mathcal G/\mathfrak g)^{-1/2}$. Then $\Gamma(x_1)=1$, $\dot\Gamma(x_1)=0$ and the expression equals $\mathfrak g^2\,\Gamma^{-5}(4\ddot\Gamma-q\Gamma)$. If it is at most $\eta\,\mathfrak g^2$ everywhere, $|4\ddot\Gamma-q\Gamma|\le\eta\Gamma^5$. For $E=\Gamma^2+\dot\Gamma^2$ this gives $|\dot E|\le(1+Q/4)E+\tfrac\eta2E^3$. Let $E_*=2e^{(1+Q/4)\ell_0}$. For $\eta E_*^2\ell_0<\log 2$ a continuity argument gives $E<E_*$ within distance $\ell_0$ of $x_1$ on the arc. So $\mathcal G\ge\mathfrak g/E_*$ there, the arc has no end point, and $\mathcal G>0$ on the whole period. This contradicts $\min\mathcal G\le0$. $\square$

It applies to $\mathcal G=\dot F_*+\mu F_*^2$ on every meridian near the join on which $H\not\equiv0$: $F_*=H/J$ takes both signs because $\oint T|B_*|^2d\ell=0$ and $J$ has a fixed sign, and at a zero of $F_*$ crossed downwards $\mathcal G=\dot F_*\le0$, at one crossed upwards $\mathcal G\ge0$. The exact second factor of part B of second_factor.py differs from the expression of the lemma by terms that change the linear equation for $\Gamma$ by bounded coefficients and by $4\mu\mathfrak g\,\Gamma^{-1}$, and the same proof applies.

### The high modes: one good point of the polynomial and transport along the meridian

**Evidence level of this subsection: CLAIM in outline.** The steps are written with their estimates, but not line by line, and nothing here is checked independently. It uses X155's scaled system (determinant §2), Lemmas 5 and 6, Proposition B and Proposition C.

Notation on one meridian $\xi$: $\mathfrak h_0=\sup_\ell|H|$, $\mathfrak h^{(7)}=\sum_{k\le7}\sup_\ell|T^kH|$, and
$$
 \mathsf R(\xi)=\mathfrak h^{(7)}/\mathfrak h_0\ \ge1,
$$
the size of seven tangential derivatives of the normalized strength profile. It is not a frequency: for a profile of one frequency $\nu$ it is about $\nu^7$. Interpolation gives $\mathsf R\le C_\tau\mathfrak h_0^{-\tau}$, and nothing better in general. Scaled variables: $D=\lambda^2$, $\tilde Z_j=\lambda^{-\text{weight}_j}Z_j$.

**Assumption (G).** $a^{(6)}_{16}$ has no zero on the join. By Lemma 6 this means $m\ne0$ at the points of the join where $T\rho=0$. It excludes finitely many values of $A'(\psi_0)/A(\psi_0)$ and is used only to avoid crossing zeros in Lemma 7.

**Lemma 7 (the pair $(w,r)$ is transported).** Under (G) there are $n_0$ and $C$ such that for $|n|\ge n_0$, on every meridian near the join and for any two of its points,
$$
 |\tilde w|+|\tilde r|\ \text{at }\ell\ \le\ C\big(|\tilde w|+|\tilde r|\big)\ \text{at }\ell'+C\sup|\tilde{\mathcal E}|,\qquad
 |\tilde Z^{(6)}|\le C\,\mathfrak h^{(5)}\big(|\tilde w|+|\tilde r|\big)+C|\tilde{\mathcal E}| .
$$
*Proof.* The scaled six-column block of the rows $\mathsf C_0,\dots,\mathsf C_5$ is the matrix of top parts of Lemma 6 plus $O(|\lambda|^{-1})$, and its determinant is $a^{(6)}_{16}\ne0$. So its inverse is bounded for $|n|\ge n_0$. The scaled columns of $w$ and $r$ are $\lambda^{5-\mathrm{ord}_i}(T+p_u)^iH$ and $\lambda^{3-\mathrm{ord}_i}(\mathsf C_i)_r$, bounded by $C\mathfrak h^{(5)}$ ([wr_columns.py](wr_columns.py)). This is the second bound. The rows $w,r$ of $M_1$ vanish and the $P$-rows have order at most one plus their weight (n6.py), so $P(\tilde w,\tilde r)=\mathfrak M(\tilde w,\tilde r)+O(1)\tilde Z^{(6)}+\tilde{\mathcal E}$ with $\mathfrak M$ bounded uniformly in $n$. Insert the second bound and integrate along the meridian; $P=T+in\omega$ and the term $in\omega$ does not change moduli. $\square$

**Lemma 8 (a good point for $p_n$).** Under (G) there are $c,C_1>0$ such that on every meridian near the join with $H\not\equiv0$ and for every $|n|\ge C_1\mathsf R(\xi)^2$ there is a point with
$$
 |\mathcal D(in)|\ge c\,|n|^{21}\,\mathfrak h_0^2 .
$$
*Proof.* By determinant §§2–4 and Lemma 6,
$$
 a_{21}=\pm\,a^{(6)}_{16}\;\det(M_f)^2J^2I'^5\;\mathfrak d,\qquad \mathfrak d=-\mathcal G^2\big(2\dot\Lambda-\Lambda^2+2\Lambda\nu+4\mu\mathcal G\big),
$$
with $\mathcal G,\Lambda,\nu,\mu$ as in proof.md §3. ([factor_check.py](factor_check.py) confirms $a_{21}=\det(M_f)^3\,\mathsf K\,\det{}_{\rm slow}$, $\det{}_{\rm slow}=\pm J^4I'^6\,\mathfrak d$ and (19) of determinant §4 in exact arithmetic on two references that are not isodynamic.) Expanded, $\mathfrak d=3\dot{\mathcal G}^2-2\mathcal G\ddot{\mathcal G}+4F_*\mu\,\dot{\mathcal G}\mathcal G-\hat q\,\mathcal G^2-4\mu\mathcal G^3$ with $\hat q$ bounded. In the proof of Lemma 5 this changes the equation to $4\ddot\Gamma-8F_*\mu\dot\Gamma-\hat q\Gamma\mp4\mu\mathfrak g\Gamma^{-1}=O(\eta\Gamma^5)$, and the same energy argument applies since $\Gamma\ge1$. So $\sup|\mathfrak d|\ge c_0\sup|\mathcal G|^2$ on the meridian, and $\sup|\mathcal G|\ge c\sup|F_*|\ge c'\mathfrak h_0$ because $F_*$ has a zero. Under (G) and $\beta\ne0$ the other factors are bounded below. All coefficients $a_i$ are bilinear in the jets $T^kH$, $k\le7$, with bounded coefficients (see above; the quadratic scaling is confirmed on one reference by [bilinear_check.py](bilinear_check.py)), so $|a_i|\le C(\mathfrak h^{(7)})^2$ and
$$
 \big|(in)^{-21}\mathcal D(in)-a_{21}\big|\le C(\mathfrak h^{(7)})^2/|n|=C\,\mathsf R^2\,\mathfrak h_0^2/|n| .\qquad\square
$$

**Proposition D.** Assume (G), a common line and $A(\psi_0)\ne0$. On every meridian $\xi$ near the join with $H\not\equiv0$, for every $|n|\ge C_1\mathsf R(\xi)^2$ and every $m$,
$$
 \sup_\ell|f_n|\le C_m|n|^{-m}\,F^{2-\tau}\,\mathfrak h_0(\xi)^{-2},\qquad f=y,d,u .
$$
*Proof.* At the point of Lemma 8 solve the eight rows $\mathsf C_0,\dots,\mathsf C_7$: $|\tilde Z|\le C|n|^{3/2}|\tilde{\mathcal E}|/\mathfrak h_0^2$ (the scaled determinant is $\lambda^{-3}$ times $(in)^{-21}\mathcal D(in)$ up to a constant, by the degree count of determinant §2). Lemma 7 carries $(\tilde w,\tilde r)$ to every point of the meridian and then bounds $\tilde Z^{(6)}$ there. The errors of the mode $n$ are $O_m(|n|^{-m}F^{2-\tau})$. $\square$

**Theorem D ((R) at $j=\infty$ when the normalized profile has moderate tangential derivatives).** Let $j=\infty$, the line common, and (G). Suppose that for some $\kappa>0$
$$
 \mathsf R(\xi)\le C\,\xi^{-1/3+\kappa}\qquad\text{for all small }\xi>0\text{ with }H(\xi,\cdot)\not\equiv0 .
$$
Then $K=R$ on a collar $0\le\xi<\epsilon_1$. In particular this holds under

> **(RS)** $\sup_\ell|T^kH(\xi,\ell)|\le C\sup_\ell|H(\xi,\ell)|$ for $k\le7$ and all small $\xi>0$,

for example when $H=\Delta(\xi)(\chi(\ell)+o(1))$ in $C^7$ with $\chi\not\equiv0$.

*Proof.* Suppose $F_\epsilon>0$ for arbitrarily small $\epsilon$, and choose $\epsilon$ so that $F=F_\epsilon$ is attained at a point $x_*$ of the meridian $\xi=\epsilon$.

1. *The profile at $x_*$ is not small.* Under (G) the proof of Proposition C needs no steps ($J_0=0$) and uses the jets of $H$ on the meridian $\epsilon$ only. It gives $F^{\tau}\le C\,\mathfrak h^{(5)}(\epsilon)\le C\mathfrak h_0(\epsilon)^{1-\tau}$. So $H(\epsilon,\cdot)\not\equiv0$ and $\mathfrak h_0(\epsilon)^{-2}\le CF^{-3\tau}$.
2. *Modes $|n|\ge C_1\mathsf R(\epsilon)^2$:* by Proposition D and step 1 they sum to $O(F^{2-4\tau})$.
3. *Modes $0<|n|<C_1\mathsf R(\epsilon)^2\le C\epsilon^{-2/3+2\kappa}$:* Proposition B with its dependence on $n$ (proof.md §4, last remark). With the weighted norm $\tilde Y=\sup_\ell(|y|+\lambda^{-1}|d|+\lambda^{-2}|e|+\lambda^{-3}|Pe|)$, $\lambda=|n|^{1/2}$, (M1)–(M4) hold on one meridian with constants polynomial in $n$: $U+h\le Cn\tilde Y+CE_1$. The weighted rows for $X\tilde Y$ have coefficients at most $Cn$ on $\tilde Y$ and $Cn^{1/2}$ on $U+h$ (rows.txt), so Gronwall gives $\tilde Y_\epsilon\le Cn^{1/2}\epsilon\,E_1\exp(Cn^{3/2}\epsilon)$, and $n^{3/2}\epsilon\le C\epsilon^{3\kappa}$ is bounded. These modes are $O(n^bF^{3/2-\tau})$ each. Their number and $n^b$ are bounded by a power of $1/\epsilon$, which is smaller than $F^{-\tau}$ by flatness.
4. *Zero mode:* $o(F)$.

So $|K-R|(x_*)=o(F)$, a contradiction. $\square$

**What stays open** is exactly the band
$$
 c\,\epsilon^{-2/3}\ \le\ |n|\ \le\ C_1\,\mathsf R(\epsilon)^2\qquad(\mathsf R\le C_\tau\mathfrak h_0^{-\tau}),
$$
which is nonempty only on meridians with $\mathsf R(\epsilon)\ge c\,\epsilon^{-1/3}$: the seven tangential derivatives of the normalized profile $H(\epsilon,\cdot)/\mathfrak h_0(\epsilon)$ grow like a power of $1/\epsilon$. A counterexample to (R) at $j=\infty$, if there is one, has to live there, on the meridians where $F_\epsilon$ is attained, with $K-R$ smaller than every power of that profile (Proposition C).

Both ends of the band are crude. *Upper end:* $\mathsf R^2$ comes from the bound $|a_i|\le C(\mathfrak h^{(7)})^2$ for all $i$. In the scaled columns of $w$ and $r$ every tangential derivative of $H$ beyond the first comes with a factor $\lambda^{-1}$ (Lemma 7), so $a_{21-q}$ contains products $T^aH\cdot T^bH$ only with $(a-1)^++b\le3+2q$. With the frequency $\mathsf N=\max_{1\le k\le7}(\sup|T^kH|/\mathfrak h_0)^{1/k}$ this gives $|a_{21-q}|\,|n|^{-q}\le C\mathfrak h_0^2\,\mathsf N^{4}(\mathsf N^2/|n|)^q$ and the threshold $|n|\ge C\,\mathsf N^6$ in Lemma 8, against the lower bound $c\,\mathfrak h_0^2$ for $a_{21}$ at the good point. Theorem D then holds also under $\mathsf N(\xi)\le C\xi^{-1/9+\kappa}$. (The count uses only the closed form of the two columns in wr_columns.txt and the row orders $5,5,6,\dots,11$ of Lemma 6; it is done by hand and not checked.) If the lower bound of Lemma 5 improves to $c\,\mathfrak h_0^2\mathsf N^4$, as it does for a profile of one frequency, the threshold is $|n|\ge C\mathsf N^2$: a profile with tangential scale $|n|^{-1/2}$, which is the scale of the fast exponents $\sqrt n\,(\beta J/\rho^2)^{1/4}\{\pm1,\pm i\}$ of the $P$-system (heuristic). *Lower end:* see the first remark.

Remarks.

* Why the fixed-mode argument does not reach the band: on the fast variables $X$ acts like $(c/\beta)P^2$, a heat operator whose sign is opposite on the two pairs of fast exponents. So the exponential factor is real and neither direction in $\xi$ is stable. The heat operator suggests the true rate $\exp(Cn\xi)$; the proof of Proposition B reaches $\exp(Cn^{3/2}\xi)$ with weighted sup norms, and $\exp(Cn\xi)$ would move the lower end of the band to $c\,\epsilon^{-1}$ and the hypothesis of Theorem D to $\mathsf R\le C\xi^{-1/2+\kappa}$ (heuristic, needs the fast block in diagonal form).
* Why the polynomial does not reach it: below $\mathsf R^2$ the lower coefficients of $\mathcal D$, which carry more tangential derivatives of $H$, are not small against $a_{21}$.
* A weak form may remove the derivative loss: the two relations that the rows $\mathsf C_6,\mathsf C_7$ impose on the transported pair $(w,r)$ are linear in the jets of $H$; integrated against test functions along the meridian they involve $H$ itself. The band then becomes a question about the join alone: for which $n$ does a linear differential operator of order at most 7 with coefficients from the join have a real periodic solution of zero mean. Not done.
* The leading relation is simple: with the output of (20) of determinant §4 set to zero, $(\mathcal Gb^2)^{\textstyle\cdot}\,w/b^2+2\mathcal G\,r=0$ with $r=r_0$, $w=b^2(w_0+r_0\tau)$, $\tau=\int b^{-2}dI$. At the extrema of $\mathcal Gb^2$ it gives $r_0=0$, then $w_0=0$. The unobservable profiles $\mathcal G=Cb^{-2}(w_0+r_0\tau)^{-2}$ of Proposition A have a fixed sign, and $\mathcal G$ changes sign on a closed meridian.
* (G) can probably be removed by a row choice adapted to the points where $T\rho=0$. Not done.

**Relation to the interior-shell question.** By Theorems 1 and 2 and [22ddbfcd](../../knowledge/graph/22ddbfcd.md), in a regular foliation whose tori are angular except for isolated isodynamic tori of finite order, a rotation on one open shell holds everywhere. A flat departure from a rotation at a single torus between angular tori can therefore happen only at a torus whose jets are those of $\lambda(\psi)B_1$ (§2). A counterexample is an angular shell $0<s<\epsilon$ that is not rotational, with either line, whose inner boundary carries these jets: the question [3899a3d5](../../knowledge/graph/3899a3d5.md) with a prescribed, formally isodynamic and rotational inner boundary. The other places left are accumulating isodynamic tori and isodynamic intervals.

Sources: [Bishop and Taylor, abstract](https://www.microsoft.com/en-us/research/?p=232195) · [Schief, Nested toroidal flux surfaces in magnetohydrostatics](https://ui.adsabs.harvard.edu/abs/10.1017/S0022377803002472) · [a 2026 preprint noting gaps in the Palumbo–Balzano axisymmetry claim](https://arxiv.org/pdf/2606.13462).
