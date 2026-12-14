# The three possible pressure crossings up to slope 0.63

**CLAIM for review**, with an **exact** rational matrix certificate.
This extends [radial.md](radial.md) to the profile range of both
X148 mechanisms, at the price of monotonicity. The earlier bound
$1/2$ without monotonicity remains valid.

## 1. Equations and assertion

Use a smooth positive $\rho$ in $r^2$, $x=\log r\le0$,
$\lambda=(\log\rho)'$ nondecreasing, $0\le\lambda\le\Gamma=63/100$.
In this file $p=1,2,3$ is a mode number. Put
$$
 C=p(p+2),\qquad A=C^2-p^2,\qquad B=C^2-4p^2.
$$
The relevant mode has indices $D_p=(-p,1)$, in polar components
with the convention of [pressure.md](pressure.md).
The higher mode is $2D_p$.
The two-trace problem is
$$
\begin{split}
 W&=h'+Ch,\qquad h''-p^2h=-\lambda W,\\
 Y&=g'+Cg,\qquad
 g''-4p^2 g+\lambda Y=e^{-2x}
  [-\tfrac\lambda2((h')^2-p^2 h^2)-(\lambda'-2\lambda)hW],\\
 W(x_i)&=0,\qquad
 Y(x_i)+\tfrac32 A e^{-2x_i}h(x_i)^2=0,\qquad x_1<x_2\le0 .
\end{split}                                                        \tag{1}
$$
Require $h$ nontrivial regular, normalized real by a phase choice,
and $g,g'=O(r^{2p})$. As in radial §1, a regular homogeneous
solution has a real normalization with leading term $r^{|j|}$
and differentiated error $O(r^{|j|+2})$, by the Volterra integral
there with $3$ replaced by $C$. One may take the real part of $g$.

Here is the change from [rotating.md](rotating.md) to obtain (1).
For the positive pure pair of modes through quadratic order use
$y'=R(-t/p)y$ and $x_{\rm plane}=R(-(1+1/p)t)U$.
In these coordinates the velocity is $-J\nabla\psi/p$. Multiply the
acceleration equation by $p^2$ and set
$b_0=|\nabla\psi|^2/2-(p+1)^2|x_{\rm plane}|^2/2$. Then
$$
 \nabla(b_0+p^2\mathfrak F)+
 [2(p+1)-\Delta\psi+p^2 k(\psi)(\mathfrak F-\psi)]\nabla\psi=0.
$$
The only stationary Bernoulli term in the labels is the seed
$b_0+p^2\mathfrak F=-2p\psi$. Hence
$p^2(\psi-\mathfrak F)=C\psi+b_0$ and
$\Delta\psi=2-k(\psi)(C\psi+b_0)$. Expand with indices $-p,-2p$
in the physical rotating angle. The coefficient of $C\psi+b_0$
on the second mode is $Y+e^{-2x}((h')^2-p^2h^2)/2$.
On the displaced contour add $-e^{-2x}h W'$, with $W'=-Ah$
at a zero of $W$. This proves (1) with all factors as shown.
The fractional rotation in $t$ is just an algebraic change along
a real lift of $t$, requiring no extra periodicity.

**Lemma.** Problem (1) is impossible.

## 2. First-order system and a signed integral

Set $d=h'-ph=W-(C+p)h$ and $T=(d,W)^t$. Write
$$
 T'=D T,\qquad D=\begin{pmatrix}-p&-\lambda\\ C-p&p-\lambda\end{pmatrix}.
$$
Make the substitutions $X=g+e^{-2x}P$, $Z=Y+e^{-2x}Q$, where
$$
\begin{split}
 P&=\frac{-d}{2p^3(p+4)}
   \big[-(3p^2+4p+2)W+(5p^4+17p^3+18p^2+6p)h\big],\\
 Q&=-\tfrac d2[-W+(3p^2+3p)h]+\lambda hW .
\end{split}
$$
Thus $Z=0$ at both endpoints and $X,Z=O(r^{2p})$ at $-\infty$
since $d=O(r^{p+2})$. Direct substitution, also checked in
[algebra.py](algebra.py) with [output](algebra.txt), gives
$$
 X'=Z-CX-e^{-2x}T^t Q_p T,\qquad Z'=(C-\lambda)Z-BX,               \tag{2}
$$
where the three polynomials $T^t Q_p T$ in order are
$$
 \frac{12d^2+9\lambda dW}5,\quad
 \frac{93d^2+(53\lambda+12)dW+2\lambda W^2}{120},\quad
 \frac{88d^2+(39\lambda+16)dW+2\lambda W^2}{189}.
$$

Let $(G_+,E_+)$ solve the homogeneous system of (2), with
$G_+\sim r^{2p}$ at zero. Both components are positive on the
whole interval since
$(\rho G_+')'=\rho(4p^2-C\lambda)G_+$ and $4p^2>C\Gamma$.
The determinant identity from (2) gives
$$
 (Z/E_+)'=\frac B{\rho E_+^2}
 \int_{-\infty}^x \rho(s)e^{-2s} E_+(s)\,T^t Q_p T(s)\,ds .
$$
Integrate from $x_1$ to $x_2$ and interchange the integrals,
which converge absolutely. The implication of the two zeros is
$$
 J=\int_{-\infty}^{x_2}\rho e^{-2x} E\,T^t Q_p T\,dx=0,\quad
 E=E_+u,\qquad
 u=\int_{\max(x_1,x)}^{x_2}\frac{ds}{\rho(s) E_+(s)^2}.             \tag{3}
$$
Here $E>0$ before $x_2$ and continuous through $x_1$.
On each side $(G,E)$ again solves the homogeneous system, with
$G=G_+u-E_+u'/B$. In particular $G$ jumps at $x_1$ and has
a positive left limit at $x_2$.

## 3. Bounds used by the certificate

The ratio $z=G/E$ satisfies
$$
             z'=1-(2C-\lambda)z+Bz^2 .
$$
Write $z_-<z_+$ for the roots of the right side at $\lambda=\Gamma$.
On the left $z\in[1/(C+2p),z_-]$, by the initial value at $-\infty$
and comparison. The lower bound also follows from
$G_+'/G_+\le2p$ as in radial §1. On the right $z\ge z_+$ by
backward comparison from the pole at $x_2$.

Put $l_p=0.340,0.508,0.606$ respectively.
Necessarily $\lambda(x_1)>l_p$. In fact if $\lambda\le l_p$
from the centre, $v=h'/h$ could not cross $-l_p/2$ from above,
since $v'=p^2-v^2-\lambda(v+C)$ is strictly positive at this
barrier. This also prevents an earlier zero of $h$. Use monotonicity
to conclude $l_p\le\lambda\le\Gamma$ on the right.

For $p=3$ the latter lower bound holds **also on the last two
units of the left interval**. In backward time $s=x_1-x$, $v$
starts at $-15$ and has derivative $v^2+\lambda(v+15)-9$.
It stays $\ge-15$ and is bounded above by the solution for
$\lambda=\Gamma$ until that solution blows up. That solution is
$$
 -\Gamma/2+\omega\tan\big(\omega s-\arctan((15-\Gamma/2)/\omega)\big),
 \qquad \omega^2=15\Gamma-9-\Gamma^2/4 .
$$
Here $0<\omega<3/5$ and
$\arctan((15-\Gamma/2)/\omega)>\pi/2-1/20>6/5$.
Thus the upper bound stays below $-\Gamma/2$ for $0\le s\le2$,
so comparison is valid throughout, without an intervening pole.
If $\lambda(x_1-2)\le l_3$ the earlier forward barrier gives
a contradiction. This is the only extra window used.

## 4. Exact quadratic test

Consider the primitive
$$
   V=\rho e^{-2x} T^t (E K+G M) T,
$$
with piecewise polynomial symmetric $2\times2$ matrices $K,M$.
On each piece the integrand in (3) minus $V'$ equals
$\rho e^{-2x}E T^t R T$ for
$$
 R=Q_p-[(C-2)K+K D+D^t K+M+K']
       -z[-B K+(\lambda-C-2)M+M D+D^t M+M'] .                       \tag{4}
$$
The coefficients are given as terminating decimals in
[barrier.py](barrier.py). Its input order is
$(K_{11},K_{12},K_{22},M_{11},M_{12},M_{22})$ on each row.
First row is used on the left, last row on the right, both constant.
For $p=3$ the five middle rows give the replacement polynomial
on $[x_1-2,x_1]$ in the degree-four Bernstein basis
$\binom4i t^i(1-t)^{4-i}$, $t=(x-x_1+2)/2$. This choice came
from a numerical semidefinite search. Verification uses only
rational arithmetic.

Here are the complete tests performed by the script.

1. Enclose $z_-$ from above and $z_+$ from below by two rational
   numbers strictly between the roots (substitution in the quadratic).
   On the left check (4) at the four corners of the resulting
   rectangle in $(\lambda,z)$. On the right at each endpoint
   $l_p,\Gamma$ check the lower endpoint of the $z$ half-line and
   the coefficient of $z$. These suffice by separate affinity.
2. On the special interval for $p=3$ use the same left bounds on
   $z$ and $l_3,\Gamma$ as endpoints for $\lambda$. Test each
   Bernstein coefficient of (4) at these four corners. For rows $U_i$
   the coefficients of the derivative elevated to degree four are
   $[(4-i)(U_{i+1}-U_i)+i(U_i-U_{i-1})]/2$, omitting terms with
   zero prefactors. Nonnegativity of the basis suffices. Also
   check that the old $K+zM$ minus the new $K+zM$ at the start of
   that interval is positive at both endpoints in $z$.
3. All matrix tests pass by the two principal minors even after
   subtracting $9\cdot10^{-6}I$. For both rows at $x_1$ as well
   as the final row one has $M_{11}=0$. The gap
   $K_{11}(x_1-)-K_{11}(x_1+)$ is strictly positive, at least
   $5260177/10^{10}$ for each $p$.
   The [exact log](barrier.txt) is from
   `SW_MEM_GB=1 swarm/sw run X169 swarm/X169/barrier.py`.

Thus $V'$ bounds the integrand from below in the sense that
$\int \rho e^{-2x}E T^tQ_p T\ge\int V'$ piecewise.
The initial value of $V$ vanishes by regularity and the final one
vanishes since $E(x_2)=W(x_2)=M_{11}(x_2)=0$. At the polynomial
switch the left limit is at least the right one. At $x_1$ the
difference is strictly positive by the gap, $d(x_1)\ne0$ and
$E(x_1)>0$. Summing gives $J>0$, contrary to (3).
