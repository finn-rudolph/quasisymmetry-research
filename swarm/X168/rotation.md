# Local rotation by a closed logarithmic derivative

**CLAIM, written proof, internally checked.** In the [finite filling setting](../X165/REVIEW.md#scope-and-evidence), assume the magnetic core is a circle and the Hessian of the canonical primitive vanishes there. Then **$r=28$ suffices for $K=R$ on a neighborhood of the core**. No assumption on the first visible degree after the Hessian, on pressure variation, or on the defect on closed lines is made. With the reviewed inputs for other steps, $r=64$ suffices including circularity, and $r=520$ suffices for the whole angular theorem including all pairing zeros. These are upper bounds.

The mechanism is short. The period and the transported strain force the lower jets of a fitted departure to be small. At a critical orbit the pressure equations leave one complex harmonic and make each lost derivative gain **the square of the shear**. Three consecutive degrees determine its logarithmic derivative up to an error two degrees lower. Closedness forces the angular component of this logarithmic derivative to be almost stationary. The resulting Hessian contradicts the affine current law. This replaces the large transverse band and high-frequency selection, including the displacement away from tiny shear.

## 1. Inputs and choice of orbit

Use the notation and lemmas of [orbit.md](orbit.md), and [amplitude.md](amplitude.md) for the three-degree calculation. Unlettered equation numbers refer to X154. In particular $H=p+F/2$, $D=B\cdot\nabla$, $X=N$, $Y=L$, $T=B/b$, $b=|B|$, $e=N+iL$, $q=A/F$, $K=qB+gN+hL$, $P=g+ih$, $\lambda=e\cdot\nabla_e B$. The pointwise sizes are $d=|\nabla\Psi|$, $s=d+|\nabla^2\Psi|$, unrelated to the regular punctured label. The orbit fit $R_*$ stays fixed in spatial derivatives. Let $m=16$.

By [X165 regular continuation §3](../X165/rotation.md#3-regular-continuation-for-ane0), any rotational shell in the small tube, where $A\ne0$, suffices. Its rotation agrees with $R$ on the core by continuity. An open interval of zero phase speed there already supplies such a shell. Assume for a contradiction that no such shell exists. Use the finite circular induction [X154 (80)–(83)](../X154/circle.md), [X165 §2](../X165/singular.md#2-the-zero-hessian-proof-to-use). This gives the finite core agreement used in [orbit.md](orbit.md).

Write $J=\langle(\operatorname{curl}B)\cdot B/F\rangle_K$ for the scalar averaged current and $x=(1/F-1)/2$. On a regular leaf $J=J_0+J_1 x$ by (43). Select the critical arcs of [X154 flat record](../X154/flat_record.md) with [the zero-Hessian change §2](../X154/zero_hessian.md#2-selection-of-critical-points) and [X165's finite reading §5](../X165/singular.md#5-critical-arcs-and-the-transverse-sheet). Precisely, on a sequence of arcs tending to the core,
$$
   g=0,\qquad 0<d=o(s),\qquad |\nabla J|/s\to\infty,
   \qquad |J_1|=O(|\nabla J|).                              \tag{R1}
$$
These facts hold on the lifted orbits since $K(DH)=0$ and the invariant scalars have uniformly comparable gradient norms. The required fitted input is only (45) with error $O(d+s^2)$, supplied by (O3)–(O5) through (44). In particular $K\cdot\operatorname{curl}K=O(s^2)$ by closeness to the fitted rotation. The selection uses $J=O(r_\perp^2)$ from core agreement through two, the fourth-power bound on the ray, and two derivatives in the support estimates. It uses no power comparison of $s$ to distance.

Take an orbit with $M_m>0$ on each arc, where $M_j=\|\mathcal Y_j\|_2$ is the jet norm in [orbit.md](orbit.md). Otherwise (O3) gives $K=R_*$ through second order on each orbit in a lifted critical arc. Its affine part is one fixed rotation on a connected piece, by differentiating $\nabla K$ and the affine intercept along the piece. This is a $C^1$ sheet transverse to $B$ with $U=V=0$. The magnetic-time argument of [X165 §5](../X165/singular.md#5-critical-arcs-and-the-transverse-sheet) gives a rotational shell. In detail, the time coefficients of the two tangential derivatives of $u=UH$ are the distributional tangential derivatives of its time coefficients. If $U,V$ vanish through time degree $j$, (2) gives $U,u$ through $j+1$, then $\nabla u$ through $j$ by transversality, and $V$ through $j+1$ by (2). Analyticity in magnetic time propagates the values along each magnetic trajectory. This uses the spatial first variation of the magnetic flow and just one sheet derivative, including in the choice of critical arcs.

## 2. A pointwise obstruction

On the selected orbit put $a=\max|\lambda|>0$, $M=M_m>0$. By (O6)–(O8),
$$
 |\lambda|\asymp a\le Cs,\qquad M_{m-i}\le C a^{2i} M\quad (i=1,2),
 \qquad \|j^{m-3}(K-R_*)\|_\infty\le C a^4 M.
 \tag{R2}
$$
By (A1), (O5) and harmonic dominance, $\|\chi\|_2\gtrsim M$. There is a point on this orbit at which
$$
          |\chi|\gtrsim M,\qquad
          |\mathcal Y_{m-i}|\le C a^{2i}|\chi|\quad(0\le i\le2).
          \tag{R3}
$$
Indeed integrate the sum of $a^{-4i}|\mathcal Y_{m-i}|^2$ and compare to the integral of $|\chi|^2$. At a point where the sum is at most a fixed multiple of $|\chi|^2$ and $\chi\ne0$ the ratio bounds hold. To get the first bound as well, include $M^2$ in the sum. From here on all estimates are **at this point**. We differentiate identities on a neighborhood where $\lambda\chi\ne0$, and never differentiate an inequality on the selected set.

Set
$$
 f=\omega/\lambda^2,\qquad Z_*=\lambda^2\chi,\qquad
 T_*=S/Z_*,\qquad G=f(K)=\frac{A_*\lambda+B_*P}{\lambda^2}.
$$
The scalar $G$ can be complex. Equation (A1) gives $d\chi/\chi=f+T_*$. The left side is closed, so Cartan's formula yields the **identity**
$$
                      dG=\mathcal L_K f+\iota_K dT_* .       \tag{R4}
$$
We claim
$$
               |dG|\le C,\qquad |\nabla^2 G|\le Cs/a^2 .
               \tag{R5}
$$

First $\|j^1(\mathcal L_K\omega,K\lambda)\|\le C a^4$ by (R2). Indeed $\omega,\lambda$ are natural functions of the background jets through order at most ten (count below). The rigid Lie derivative along $R_*$ is given by replacing a field by its rigid variation in a differentiated expression. For $B$ this is $V=[B,K-R_*]$, for $K$ it is $[R_*,K-R_*]$, and for $p$ it is $-(K-R_*)p$. All are controlled through eleven derivatives by the fitted bound. The remaining Lie derivative along $K-R_*$ has the same bound. Division by $\lambda^2$ therefore gives $|\mathcal L_K f|\le C a$ and $|\nabla\mathcal L_K f|\le C$.

Here is the error estimate in (R4). In this paragraph $t=|\chi|$ at the point and all constants are independent of $s/a$. With $i=0,1,2$ we have
$$
 \begin{array}{ll}
 |\nabla^i S|\le C a^{4-2i}t, &
 |\nabla^i(S(K))|\le C s a^{4-2i} t,\\
 |\nabla^i\chi|\le C a^{-2i}t, &
 |\nabla^i(1/Z_*)|\le C a^{-2-2i}/t .
 \end{array}                                                  \tag{R6}
$$
The first row follows from (R3) and $S(K)=P S_0+\lambda S_1(K)$, using $a^2\le Cs$ if a derivative hits a small coefficient. The second follows from (A1) and its first derivative, then ordinary reciprocal differentiation. Further, for $i=0,1$,
$$
 \begin{split}
 |\nabla^i\mathcal L_K S|&\le C s a^{2-2i} t,\\
 |\nabla^i(K\chi)|&\le C s a^{-2-2i} t,\qquad
 |\nabla^i(K(1/Z_*))|\le C s a^{-4-2i}/t .                    \tag{R7}
 \end{split}
$$
For the first bound use (O2) on the lower array and, after a derivative, on the next array, with bounded commutators. For example $|K\mathcal Y_{m-2}|\le C(a^4+s a^2)t$ and its first derivative costs $C(a^2+s)t$. For the second contract (A1) against $K$ and use (R6) and $|\omega(K)|=O(s)$. The last follows by the product rule, using $K\lambda=O(a^4)$ through a derivative.

Thus $|\nabla^i\mathcal L_K T_*|+|\nabla^{i+1}(T_*(K))|\le Cs a^{-2i}$ for $i=0,1$. Since $\iota_K dT_*=\mathcal L_K T_*-d(T_*(K))$, this proves (R5). In particular the second estimate has the small numerator $s$ even at arbitrarily small shear. No isolation of a Fourier mode, periodic logarithm, or control of the phase of $\chi$ is involved.

## 3. The stationary contradiction

We include this last step to specify the precision needed in (R5). Apply [X154 (73)–(75)](../X154/flat.md#transverse-derivative-facts) with (O3)–(O5), which give $O(s^2)$ through the required fitted derivatives. With $\mu=(K\cdot T)/|K|^2$ and $E=|\nabla\lambda|$ we have
$$
 \begin{split}
 \lambda&=i\mu\nabla^2\Psi(e,e)+O(d+s^2),\quad |\nabla P|=O(s),\\
 \nabla\lambda&=i\mu\nabla^3\Psi(e,e,\cdot)+O(s),\qquad
 A\nabla J=\nabla\Delta\Psi+O(s),\\
 \nabla^2\lambda&=i\mu\nabla^4\Psi(e,e,\cdot,\cdot)+O(E+s),\quad
 |\nabla^2 P|=O(E+s),\\
 A\nabla^2 J&=\nabla^2\Delta\Psi+O(E+s),\qquad
 |\nabla J|\le C(E+s),\qquad E/s\to\infty .
 \end{split}                                                  \tag{R8}
$$
Here $B\Psi=0$ reduces any longitudinal slot by one order. On real symmetric transverse cubics contraction in two slots with $e,e$ is injective, giving $|\nabla^3\Psi|\le C(E+s)$. The differentiated trace identity (44) uses the actual $dp$ and the squeeze, without differentiating a quotient by $d$.

Let $C_*=2G\lambda-A_*$. Differentiate $G\lambda^2=A_*\lambda+B_*P$. By (R5),
$$
 C_*\nabla\lambda=B_*\nabla P+O(a+d+a^2)=O(s),\qquad
 C_*\lambda=A_*\lambda+2B_*P .                              \tag{R9}
$$
Thus $C_*=O(s/E)=o(1)$. From (A2) we get $P/\lambda\to1$, $a\asymp d=o(s)$ and $|G|\asymp 1/d$. It follows that the transverse Hessian of $\Psi$ is $\ell I+o(s)$ with $|\ell|\asymp s$, by (R8). Since $P=-i e\Psi/b$, (R9) now gives
$$
       C_*\nabla\lambda=-i B_*\ell e^\flat/b+o(s).
$$
In particular $|C_*|\asymp s/E$ and $\nabla\lambda$ is a complex multiple of $e^\flat$ of size comparable to $E$, up to $o(E)$. A second differentiation using (R5) yields
$$
       C_*\nabla^2\lambda
          =-2G\nabla\lambda\otimes\nabla\lambda+O(E+s).
$$
In fact $\lambda^2\nabla^2G=O(s)$ and the terms with $\nabla G$ cost $O(aE)$. The leading term has size $\asymp E^2/d\gg E+s$. Put $D_*=E^3/(d s)$. Since $e\cdot e=0$ and $e\cdot\bar e=2$,
$$
 |\nabla^2\lambda|\asymp D_*,\qquad
 \operatorname{tr}_\perp\nabla^2\lambda=o(D_*),\qquad
 |\nabla^2\lambda(\bar e,\bar e)|\asymp D_* .
$$
By symmetry of $\nabla^4\Psi$ and (R8), the last two contractions are $i\mu A\nabla^2J(e,e)$ and $i\mu A\operatorname{tr}_\perp\nabla^2J$, respectively, modulo $O(E+s)$. The real transverse Hessian of $J$ is therefore scalar up to $o(D_*)$ with trace of size comparable to $D_*$. In particular $|\nabla^2J(L,L)|\gtrsim D_*$.

At the critical point the regular label differential, $dx$ and $d\Psi$ are proportional and annihilate $L$. The affine current law gives exactly
$$
 \nabla^2J(L,L)=J_1\nabla^2x(L,L)+
     \frac{\partial_x J-J_1}{\partial_x\Psi}\nabla^2\Psi(L,L).
$$
Here $|\partial_x\Psi|\asymp d$ because $dx$ has norm bounded above and below. By (R1), (R8) this costs $O(E+Es/d)=o(D_*)$. The contradiction gives a rotational shell, hence the asserted neighborhood.

## 4. Derivative ledger

The following bounds include the derivatives used to obtain the displayed jets. They deliberately leave some room.

* $B,p\in C^{28}$ and the $C^{28}$ punctured label give $K,A\in C^{26}$ and $\Psi\in C^{27}$ by [X165 fields §2](../X165/fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version). The circular induction through degree 21 uses at most $C^{24}$ fields and $C^{23}$ action by [X165 singular §2](../X165/singular.md#2-the-zero-hessian-proof-to-use). Thus the required core and flow agreements through order 18 are available. The period recovery uses $j$ derivatives on variations and the flow for $M_j$, one more for the supremum in (O3). In (O7) the highest trace order needed is 17 and at most one further slot is used. The limiting strain test differentiates the strain through three and its transport once more.
* In (49) the first-order coefficients use background derivatives through one and the order-zero coefficients through two, counting $N,L,c$ as order one. The divergence of $V$ followed by up to four $D$ derivatives gives (51)–(53). Up to **six** background derivatives suffice in these unprolonged rows. To check this, at step $i$ a term with $b'$ derivatives on $Z$ uses coefficients through $2+i-b'$. This holds for the initial divergence. Differentiating a coefficient costs one, and commuting $D$ past $b'$ slots then using the first four equations of (49) costs at most $2+b'-b''$ on coefficients of a new term with $b''$ slots. Here $b'\le1+i$. The trace substitution for a derivative of $\Delta u$ at the last two steps uses (79) with one extra derivative, within the same bounds. Alternatively the unreduced Cartesian calculation (2)–(7) takes the same four differentiations. Replacing fixed longitudinal derivatives by the first-order system on the transverse plane requires its coefficients through at most two extra derivatives, since the reduced rows have order at most three. The bound six still suffices. The coefficients in $\omega$ need at most two further plane slots, since only the top three degrees enter. Allowing ten background derivatives for $\omega$ therefore covers also the frame in (A5). Its rigid variation and one derivative in (R4) use at most twelve derivatives of $W$, available in (R2).
* For all lower rows, even allowing eighteen extra transverse slots beyond six and two further differentiations gives at most 26 background derivatives. Before reduction at most five derivatives fall on $Z$ in an original row. With eighteen additional slots and two derivatives this very loose count is 25 on $Z$, available since $U,V,u,z,v,w$ are at least $C^{26}$. The actual prolonged rows use fewer slots. The gradients of $1/Z_*$ in (R6)–(R7) require only two derivatives of $\chi$ as a function. No extra uniform bound on normalized jets above degree $m$ is needed.
* The selection uses the twice differentiated support tests and the sheet argument described in §1, with [X165's magnetic-time regularity](../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1) for arbitrary time order and one spatial derivative. The final trace calculation uses four derivatives of $\Psi$ and the fitted bound through five. Regular continuation on $A\ne0$ requires only $r=9$. For circularity without the assumed circle use [X165 singular §1](../X165/singular.md#1-circles-at-singular-ranks). For the global statement take the maximum with [X165 rotation §4](../X165/rotation.md#4-the-a0-join-using-only-bounded-radial-order).

This is a finite test of the rapidly growing jets at the selected geometry. It uses spatial derivatives of the background at the tested point. It makes no assertion of a gap in a constant-coefficient model that drops those derivatives.
