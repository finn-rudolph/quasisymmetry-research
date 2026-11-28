# Finite-stage obstructions for (AX0)

I obtain the following partial results. Write $g=g_1$, and let $d_2$ be the coefficient of $x^2$ in $u_z(x,0,0)$.

* Part (i) holds with $L=9$ outside a proper algebraic subset of $(h,s,g)$-space. On the slice $h=0$ it holds for $sg\ge1/16$, with $L=5$ when the inequality is strict and $L=9$ at equality.
* Part (ii) holds with $L=9$ for **every** $g\ne0$ when $h=0$, and outside a proper algebraic subset of $(h,g)$-space when $h\ne0$. Moreover, for every $(h,g)$ with $g\ne0$, a stage-nine jet with $s=d_2=0$ satisfies all five conclusions of (ii).

For every $h,g$ with $g\ne0$, the sets $J_L(h,0,g)$ are nonempty at every stage, as shown in Section 4. The generic results give algebraic tests on an individual parameter point. They include, for example, $(h,s,g)=(2,1,3)$ in (i) and $(h,g)=(1,2)$ in (ii). The exceptional sets have not been eliminated. Thus emptiness in (i) at all the remaining parameter points, and the exclusion of $d_2\ne0$ in (ii) at the remaining points with $h\ne0$, are open in this proof.

The finite polynomial calculations below are reproducible with `python3 -B verify.py` from this directory, using Python 3.10 or later and Singular. The coefficient recurrence is in [jet_equations.py](jet_equations.py) and the identity, ideal-membership, and determinant checks are in [verify.py](verify.py).

## 1. A recurrence for necessary jet equations

Use ordinary monomial coefficients, without factorials. Put $P= [\chi]_{n+1}$, $B_i=[B]_i$, $U_i=[u]_i$, where $B_0=U_0=e_z$. At step $n$, form the known polynomials
$$
 C=\sum_{r=1}^{n-1}U_r\cdot B_{n-r},\qquad
 H=\sum_{r=1}^{n-1}\big((U_r\cdot\nabla)B_{n-r}-(B_r\cdot\nabla)U_{n-r}\big).
$$
The degree-$n$ scalar equation and degree-$(n-1)$ bracket equation give
$$
 (U_n)_z=-\partial_zP-C,\qquad
 \partial_z U_n=\partial_z\nabla P+H.
$$
Here the subscript outside parentheses denotes a vector component. Taking the $z$ component in the second equality and using the first gives
$$
 D=-\tfrac12(\partial_z C+H_z)=\partial_z^2P.                 \tag{1}
$$
In particular $\Delta D=0$ since $P$ is harmonic. For a stage-$L$ jet these equations hold through $n=L-1$.

For $n\ge2$ introduce the real coefficients
$$
 a_n=[x^ny]\chi,\qquad v_n=[x^n]u_y,\qquad
 d_n=[x^n]u_z,\qquad c_n=[x^{n-1}y]u_x.
$$
Here $[m]$ denotes the coefficient of the monomial $m$ in all three variables. Also keep $[x^{n-j}y^j]u_x$ for odd $j\ge3$ with $j\le n$. At $n=1$ the normal form gives $a_1=c_1=h,\ v_1=2s-h,\ d_1=-1$.

The following operations reconstruct the coefficients of **any given jet** from these data.

1. In $P$ all terms with $z$-exponent at least two follow from (1). At $z$-exponents zero and one, use $P_{yy}=-P_{xx}-D$ in order of increasing $y$-exponent. By parity the two initial coefficients are $[x^ny]P=a_n$ and $[x^nz]P=-d_n-[x^n]C$. At $n=1$ the latter equals one.
2. Set $B_n=\nabla P$ and compute $(U_n)_z$ from the scalar equation. For $l=x,y$, the coefficients of positive $z$-exponent in $(U_n)_l$ follow by integrating $\partial_z((U_n)_l-(B_n)_l)=H_l$.
3. The coefficients of $(U_n)_x$ at $z=0$ are precisely the odd-$j$ data. At $z=0$, obtain $(U_n)_y$ using $\partial_y(U_n)_y=-\partial_x(U_n)_x-\partial_z(U_n)_z$ and $[x^n](U_n)_y=v_n$.

Consequently every coefficient of $\Delta D$ at each step is a necessary polynomial equation in the data. We also impose the parameter equation for $g$, using the coefficient of $xy$ in $G$. In detail, this is the coefficient of $xy$ in
$$
 \partial_z F_3+B_1\cdot\nabla F_2+B_2\cdot\nabla F_1,
 \qquad F_j=2(B_j)_z+\sum_{0<r<j}B_r\cdot B_{j-r}.
$$
All uses of the recurrence below are necessary implications, so no extension or convergence of reconstructed jets is required.

At $n=3$ the parameter equation reads
$$
 g=-2c_2+8(h-s)d_2+4a_2-16s^2h+20sh^2-4h^3-4h.          \tag{2}
$$
At $n=4$, use (2) to eliminate $a_2$ from the coefficient of $z$ in $\Delta D$. The resulting equation is
$$
 8h c_2-32d_2^2+(32h^2-96sh-4)d_2
       -64s^2h^2+48sh^3-8sh-2sg=0.                         \tag{3}
$$
The function `low_order` verifies both expansions directly from (1). When $h=0$, the quadratic $32d_2^2+4d_2+2sg=0$ has discriminant $16-256sg$. This proves the stated stage-five exclusion in (i). At equality the two roots coincide, so $d_2=-1/16$ and $g=1/(16s)$. Substitute these values and $h=0$ in the recurrence through $n=8$, adjoining the inverse of $s$. The function `repeated_root` selects five residuals in $v_2,c_2,s,1/s$ by the monic eliminations detailed below. It verifies that their ideal contains $1$ by Gröbner reduction over $\mathbb Q$. This excludes the equality case.

## 2. The cases $h=0$ and $d_2=0$ in (ii)

In this section $s=0$ and $g\ne0$. The five desired equations are exactly $c_2=v_2=d_2=v_3=d_3=0$, since the ordinary coefficients differ from the indicated derivatives only by nonzero factorials.

Here and below the elementary eliminations in the code work as follows. Invert a named variable $b$ by adjoining a variable and the equation $b\,\mathrm{inv}b-1=0$. Generate (2) and the coefficients of $\Delta D$ in order. Divide out previously obtained monic leading variables by polynomial reduction. If removing unit factors from a leading monomial leaves a single variable, the code can first multiply the equation by the corresponding inverse factors. Set aside residual equations and reduce them again after new leading variables have been found. For some computations the code also divides a new equation by earlier residual equations. All such divisions give remainders congruent to the input modulo known equations, even when the divisors are only a list of generators. Selecting a subset of remainders retains necessary equations. The ideal-membership tests on these subsets use Gröbner bases over $\mathbb Q$.

For precision, the following are the exact checks performed by `zero_strain_branches`. In the rows that give an ideal member, the code reduces it to zero by a Gröbner basis of the selected residuals and the inverse equations. In the other rows ordinary polynomial reduction by the monic relations already gives zero.

| Conditions substituted in (1)–(2) | Units used | Consequence checked |
|---|---|---|
| $h=0,\ d_2=-1/8$ | $g$ | The ideal contains $1$. |
| $h=d_2=0$ | $g$ | The ideal contains $(4a_2-g)C_*(g^2)$. |
| $h=d_2=0,\ a_2=g/4$ | $g$ | $c_2=v_2=d_3=v_3=0$. |
| $d_2=c_2=0,\ a_2=h^3+h+g/4$ | $h,g,v_2$ | The ideal contains $1$. |
| $d_2=c_2=v_2=0,\ a_2=h^3+h+g/4$ | $h,g$ | $d_3=v_3=0$. |

The polynomial $C_*(q)$, in order of increasing power of $q$, has coefficients
$$
 (12113533971,\ 3415486800807,\ 138198043643760,
 -284621823707648,\ 1181821871160320,\ 5930762943995904).
$$
It is positive for $q\ge0$. Indeed the coefficients of $q^2,q^3,q^4$ give $q^2(A-Bq+Cq^2)$ with $A,C>0$ and $B^2<4AC$, and the constant term is strictly positive.

For $h=0$, (3) gives $d_2\in\{0,-1/8\}$. The first three rows therefore prove all five equations. If $h\ne0$ and $d_2=0$, equations (3) and (2) give $c_2=0$ and $a_2=h^3+h+g/4$. The fourth row forces $v_2=0$, and the fifth gives the remaining two equations. Each row uses at most $n=8$.

## 3. An algebraic obstruction on a dense open set

We give the construction and the rank argument for both generic statements. Case I has $hsg\ne0$. Case II has $s=0$ and $hgd_2\ne0$. In the computations for this section, change the free variable $d_n$ at $n\ge3$ to $d_n+h v_{n-1}$. This triangular change has a polynomial inverse. In both cases write $X=d_2$, $Y=d_3+h v_2$. Take $V=v_2$ in case I and $V=a_3$ in case II.

Using the recurrence through $n=8$ and the monic eliminations above gives five necessary equations $p_i(V,Y,X)=0$, $1\le i\le5$. Their coefficients are Laurent polynomials over $\mathbb Q$ in the nonzero parameters $(h,s,g)$ or $(h,g)$, respectively. In case II we clear powers of $X$ using $X\ne0$. The polynomials are specified by the recurrence and `projection_inputs`, which also checks that only the listed variables occur. The specified lexicographic cutoff selects exactly five residuals in each case. The following degree data describe the subsequent calculation.

For $1\le j<i\le5$ take the resultants $R_k=\operatorname{Res}_V(p_j,p_i)$ in increasing order of $i$, then of $j$. Use Sylvester determinants at the degrees in the table. Next set
$$
 S_{ij}=\operatorname{Res}_Y(R_j,R_i)\qquad(1\le j<i\le10).
$$
Thus $S_{ij}$ is a polynomial in $X$. At a point of either parameter set with a jet as assumed, **every** $S_{ij}(X)$ vanishes. Indeed the specialized Sylvester matrix at a common finite root is singular, even if some leading coefficients specialize to zero. This reasoning applies at both elimination steps.

| | Degrees of $p_1,\ldots,p_5$ in $V$ | Degrees of $R_1,\ldots,R_{10}$ in $Y$ |
|---|---|---|
| I | $3,3,2,2,1$ | $12,8,6,8,6,4,7,6,4,4$ |
| II | $1,2,2,1,1$ | $5,5,7,3,5,5,3,4,4,3$ |

The verification bounds the $Y$-degrees from above over the parameter ring by maximizing the sum of the entry degrees over the permutation terms in each Sylvester determinant. The indicated degrees are attained after the modular evaluations given below. This ensures that the determinants in that calculation really are specializations of the universal ones.

Use the following distinguished polynomial $P_*$.
$$
\begin{array}{c|c|c}
 &P_* & \deg_X P_*\\ \hline
 \mathrm I & S_{10,9} &48\\
 \mathrm{II} & S_{10,7}/X^5 &24
\end{array}                                                       \tag{4}
$$
We justify the upper bounds and the exact division in (4) before using specialization. Give $V,Y,X$ weights $4,3,1$. Substitute $(V/u^4,T/u^3,1/u)$ and multiply each input by $u$ to the power of its maximum weight. In I the three inputs $p_3,p_4,p_5$ have maximum weights $9,9,6$. The first two are quadratic in $V$ and the last is linear. Consequently the two first-step determinants for this triple become $u^{13}R_k(T/u^3,1/u)$ for $k=9,10$. The exponent is $9+2\cdot6-4\cdot2$, by scaling the Sylvester determinant. In II the inputs $p_1,p_4,p_5$ have maximum weights $8,8,6$ and are all linear in $V$. The exponent is $8+6-4=10$ for $k=7,10$.

If the two transformed polynomials have the form $u^e R_k(T/u^3,1/u)$ and both have degree $b$ in $T$, their resultant in $T$ is $u^{2be-3b^2}S_{ij}(1/u)$. In I, $(e,b)=(13,4)$, and in II, $(e,b)=(10,3)$. The calculation `endpoint` gives the following zero determinants, computed in characteristic zero over the polynomial ring in the parameters with any common Laurent monomial cleared from each input.

| Case and substitution | Determinant checked | Modulus |
|---|---|---|
| I at infinity | $u^{56}S_{10,9}(1/u)$ | $u^8$ |
| II at infinity | $u^{33}S_{10,7}(1/u)$ | $u^4$ |
| II at zero | $S_{10,7}(u)$ | $u^5$ |

For these checks the first resultant against $b_1 V+c_1$ is obtained by substituting $-c_1/b_1$ and clearing the denominator. The second determinant is expanded by row minors with all entries truncated modulo the stated power. This gives the upper bounds $48$ and $29-5=24$ in (4), and proves divisibility by $X^5$ in II. Since $X\ne0$ in II, the jets under consideration must satisfy $P_*(X)=0$ in both cases.

Finally `modular_projection` evaluates the polynomials in $\mathbb F_{32003}$. It checks the preceding $V,Y$-degrees, the following degrees, and the following univariate gcds using exact arithmetic.

| Case | Parameters | $\deg_X P_*$ | $\gcd(P_*,\,S_{ij}\text{ for all }i>j)$, monic |
|---|---|---|---|
| I | $h=2,\ s=1,\ g=3$ | $48$ | $1$ |
| II | $h=1,\ g=2$ | $24$ | $1$ |

To lift the rank computation, take the Laurent polynomial ring in the parameter units over $\mathbb Z_{(32003)}$, the rationals with denominators prime to $32003$. The five inputs have coefficients in this ring, as checked when reducing their rational coefficients modulo the prime. The determinant formulas, including the removal of five zero coefficients at $X=0$ in II, keep all coefficients in the ring. Localize further at the coefficient of $X^m$ in $P_*$ for the degree $m$ in (4). This coefficient has nonzero image at the modular sample. In the quotient by the monic normalization of $P_*$, the powers $1,X,\ldots,X^{m-1}$, with $m=\deg P_*$, form a free basis. Form the matrix whose columns are the remainders of
$$
 X^k S_{ij},\qquad 0\le k<m,\quad 1\le j<i\le10,
$$
in this basis. Monic division commutes with the modular evaluation since the leading coefficient survives there. By the gcd computation the columns span the entire quotient over the sample field. Indeed their span is the ideal generated by the images of the $S_{ij}$, and Bézout's identity modulo $P_*$ puts $1$ in this ideal. Some $m$-rowed minor is therefore nonzero at the sample and hence is a nonzero rational function of the original parameters.

Exclude the zero sets of the numerator of this minor, its denominators, the leading coefficient, and the required parameter units. Their union lies in a proper algebraic subset. At every remaining real parameter point the columns span, so their span contains $1$. A common root of $P_*$ and all $S_{ij}$ would evaluate that identity to $1=0$. This proves the stage-nine exclusion in case I, and excludes $d_2\ne0$ in case II. Section 2 then gives the five equations for the generic parameters of (ii).

## 4. Existence on the $s=0$ slice

Fix $h,g$, and take the affine Killing field
$$
 K=(hy+z,-hx,1-x).
$$
Its linear part is skew-symmetric. Use coordinates $(\xi,\eta,t)$ given by the time-$t$ Euclidean motion generated by $K$, applied to $(\xi,\eta,0)$. The differential of this coordinate map is the identity at zero, so it also defines invertible formal coordinates. In them $K=\partial_t$. The pulled-back Laplacian has coefficients independent of $t$ since it commutes with the Euclidean motions given by translation of $t$.

Seek $\chi=t+\phi(\xi,\eta)$. Its Laplace equation uniquely determines a formal $\phi$ with initial data
$$
 \phi(\xi,0)=0,\qquad
 \phi_\eta(\xi,0)=h\xi+(h^3+h+g/4)\xi^2.
$$
Indeed the coefficient of $\partial_\eta^2$ is one at the origin. Divide by that formal unit and solve successively for the coefficients of $\eta^{j+2}$ from the coefficients through $\eta^{j+1}$, in $\mathbb R[[\xi]]$. In these coordinates $\sigma$ acts by $(\xi,\eta,t)\mapsto(\xi,-\eta,-t)$ because it reverses $K$. Thus $-\chi\circ\sigma$ has the same equation, the same coefficient of $t$, and the same two initial data. Uniqueness gives the required parity.

We have $K\chi=1$, and $\operatorname{div}K=0$. Differentiating $K\chi=1$ and using $(DK)^{\mathsf T}=-DK$ gives $D^2\chi\,K=DK\,\nabla\chi$, which is $[K,\nabla\chi]=0$. The initial data and $K\chi=1$ give $\nabla\chi(0)=K(0)=e_z$, and then $D^2\chi(0)e_z=DK\,e_z=e_x$. Hence (N1)–(N3) hold. At $t=0$ the coordinates on the initial plane are the original $x,y$, so $\chi_{xy}(0)=h=\partial_yK_x(0)$. By Section 4.3 of the statement, (N4) holds as well. The strain of $K$ vanishes identically. Substituting $s=c_2=d_2=0$ and $a_2=h^3+h+g/4$ into (2) gives parameter $g$. Truncating the formal series gives the claimed polynomial jets, since each defining coefficient equation at stage $L$ uses only the degrees retained there.
