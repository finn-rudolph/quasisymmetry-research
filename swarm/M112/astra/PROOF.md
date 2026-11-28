# Finite-stage compatibility at the symmetry line

**Part (ii-b) holds for every allowed parameter pair. Parts (i) and (ii-a) hold on the nonempty Zariski-open parameter sets specified in Section 5.** All three results use $L=15$. Section 4 gives exact certificates at specific parameter points, and Section 6 constructs stage-six jets for every parameter point. Section 7 gives solutions at every stage when $s_0=0$. The exceptional cases of (i) and (ii-a) remain unresolved here.

The polynomial and matrix calculations were checked with Python 3.14, Singular 4.4.1, and a C compiler with FLINT 3.4.0 and OpenMP. They can be reproduced from this directory with the following commands.

```sh
python3 verify.py
python3 generic.py i
python3 generic.py ii-a
```

## 1. Equations for the homogeneous terms

Use the parameters and coefficients
$$
 b=-h_0,\qquad g=g_0/2,\qquad a=-2s_0,\qquad
 r_k=\mathrm{nr}_k,\qquad i_k=\mathrm{ni}_k .
$$
In particular $g\ne0$. Write $U=u$, write $U_k,B_k$ for homogeneous terms of degree $k$, and use component subscripts such as $U_{k,x}$. Write $\chi_d$ for the homogeneous potential of degree $d$, so $B_k=\nabla\chi_{k+1}$.

The definition of $U$ gives $U\chi=1,\ UF=0,\ UG=0$, where a vector field acting on a function denotes directional differentiation. The bracket $[U,B]$ applied to $\chi,F,G$ thus gives $0,0,T/W$, respectively. The three differentials at $0$ form a basis since their determinant is $W(0)$. Also $\operatorname{div}N=0$ by the cross product formula for $N$. Consequently every stage-$L$ jet satisfies
$$
 [U,B]=O(|p|^{L-3}),\qquad
 \operatorname{div}U=-D/W^2=O(|p|^{L-3}),\qquad
 2S_U B=\nabla(U\cdot B)-[U,B]=O(|p|^{L-3}).
 \tag{1}
$$
The last identity uses $DB=(DB)^{\mathsf T}$.

Under $\sigma$, $F,W$ are even and $G$ is odd. Indeed $B$ and $\nabla G$ transform by $-\sigma$, $\nabla F$ transforms by $\sigma$, and $\sigma$ preserves oriented cross products. It follows that $U$ transforms by $-\sigma$. Thus $U_x,B_x$ are odd in $(y,z)$, and the $y,z$ components are even.

At the origin $B_0=U_0=e_y,\ \nabla F=2e_x$. Here $G_y=0$ follows from $UG=0$, and $G_z=-2g$ follows from $W=-2G_z$. Differentiating $G=B\cdot\nabla F$ at $0$ gives $G_j=2\partial_j B_x+F_{yj}$ for $j=y,z$. Differentiating $UF=0$ then gives $\partial_j U_x=-F_{yj}/2$. Also $\partial_x U_y=-1$ by $U\cdot B=1$. Using the definition of $s_0$ and the parity just proved, we obtain
$$
 B_1=(y+bz,x,bx),\qquad U_1=(y+cz,-x,(a-c)x),\qquad c=b+g.
 \tag{2}
$$

For $2\le k\le L-3$, put
$$
 Q=\sum_{d=1}^{k-1}U_d\cdot B_{k-d},\qquad
 (E_x,2A,E_z)=-2\sum_{d=1}^{k-1} S_{U_d}B_{k-d},\qquad
 P=-\partial_y Q-A .
$$
The $k$-th degree of $U\cdot B=1$ and the $(k-1)$-st degree of the strain equation in (1) give
$$
 \begin{aligned}
 U_{k,y}&=-\partial_y\chi_{k+1}-Q, & \partial_y U_{k,y}&=A,\\
 \partial_y U_{k,d}&=E_d-\partial_d U_{k,y}\quad(d=x,z),&
 \partial_y^2\chi_{k+1}&=P .
 \end{aligned} \tag{3}
$$
In particular, **$\Delta P=0$** is necessary at step $k$. Its degree is $k-3$ when it is nonzero.

Denote integration with zero constant term in $v$ by $I_v$. For polynomials $f(x,z)$ and $h(x,z)$ with $z$-degree of $h$ at most one, set
$$
 C(f,h)=\sum_{d\ge 0}(-I_z^2\partial_x^2)^d(h-I_z^2 f).
$$
The sum terminates since each application differentiates twice in $x$. It solves $(\partial_z^2+\partial_x^2)C=-f$ with value and first $z$-derivative at $z=0$ given by $h$, by integrating the equation twice in $z$. These Cauchy data uniquely determine the polynomial, by comparison of successive $z$-coefficients. Use $[f]_0=f(x,0,z)$ and $[f]_\ell=f(x,0,0)$. The real number $b_k$ denotes the coefficient of $x^k$ in $B_z|_\ell$. Then
$$
 \chi_{k+1}=I_y^2 P+C([P]_0,b_kx^kz)
       +y\,C([\partial_yP]_0,-r_kx^k-[Q]_\ell). \tag{4}
$$
In fact (3) fixes the terms of $y$-degree at least two. Harmonicity gives the two plane Poisson equations for the terms of $y$-degree zero and one. Their data at $z=0$ follow from parity and the first equation of (3).

Write $X_k=\sum_{l\ {\rm odd},\,1\le l\le k}t_{k,l}x^{k-l}z^l$ for $[U_{k,x}]_0$. The divergence equation on $y=0$ gives $[U_{k,z}]_0=i_kx^k-I_z([A]_0+\partial_xX_k)$. Hence
$$
 U_{k,d}=[U_{k,d}]_0+I_y(E_d-\partial_d U_{k,y})\quad(d=x,z). \tag{5}
$$
Starting from (2), every actual jet gives the reconstructed terms (3)–(5) on inserting its own line and plane coefficients. This proves necessity of every polynomial equation used below, including when only a subset of the coefficients of $\Delta P$ is imposed.

## 2. The finite coefficient calculation

For a cutoff $M$ use $k\le 2M$. At each $4\le k\le M+1$, use the coefficients of $x^{k-3-l}z^l$ in $\Delta P$, successively for odd $1\le l\le k-3$, to eliminate $t_{k-1,l+2}$. Each pivot is a nonzero rational constant, checked before division in the code. The substitution only affects $U_{k-1,x},U_{k-1,z}$ in the already constructed terms, by (3)–(5).

For $j\ge1$, use the coefficient of $x^{k-3-j-l}y^j z^l$ when the exponents are nonnegative, $j+l$ is odd, and
$$
 d=k-2-\lfloor(j-1)/2\rfloor\ \le M .
$$
Denote the resulting list for each $d$ by $E^{(d)}$, sorted by $(k,j,l)$ in increasing lexicographic order. The lists for $d=2,3,4,5,6$ have $1,2,5,8,13$ entries, respectively. The general $d=2$ equation when $s_0=0$ is
$$
 (32b^2+32bg-4)r_2-32r_2^2+2g i_2+(8b-g)t_{2,1}=0. \tag{6}
$$
It can be computed with $k\le4$ in (3)–(5).

For efficiency the code assigns weights $2,1,2$ to $x,y,z$, respectively, and weight zero to the coefficient variables. Put $n=2M+2$. Retain weights through $n$ in the $y$-components of $U,B$ and through $n-1$ in the $x,z$-components. This computes $Q,A,E_x,E_z$ through $n,n-1,n-2,n-2$, respectively. To see this, in $Q$ each $x,z$-component multiplies another component of weight at least one. In the strain products, $\partial_x,\partial_z$ lower weight by two and $\partial_y$ lowers it by one. In $A$ the derivatives $\partial_{x,z}U_y$ and $\partial_y U_{x,z}$ multiply positive-weight components of $B$. In $E_x,E_z$ the derivatives $\partial_{x,z}U_{x,z}$ also multiply positive-weight components. These bounds give $P$ through $n-1$, hence $\Delta P$ through $n-5$. Formula (4) gives $\chi_{k+1}$ through $n+1$, since $I_y^2$ raises weight by two and $I_z^2\partial_x^2$ preserves it. Formula (5) gives the asserted component cutoffs at the next step. All selected coefficients have weight at most $n-5$, including the plane equations. This justifies the truncations by induction.

## 3. Proof of (ii-b)

Take $L=15$, $a=0$, $r_2=i_2=0$, and abbreviate $t=t_{2,1}$. The strain of $U_1$ vanishes by (2). Thus on differentiating the definition of $s$,
$$
 s_1=-\tfrac12(t+2i_2)=-t/2 .
$$
Equation (6) gives $(8b-g)t=0$.

**Case $t=0$.** Use $M=5$. The two rows of $E^{(3)}$ give the matrix equation $M(r_3,i_3,t_{3,1})^{\mathsf T}=0$ with
$$
 M=\begin{pmatrix}
 96b^2+96bg-12&6g&16b-2g\\
 -240b^2-244bg+24&-11g&-32b+11g/3
 \end{pmatrix}.
$$
The cross product of the rows divided by $-4$ is
$$
 v=(4bg,\ 192b^3+176b^2g-34bg^2+g,\ -96b^2g-102bg^2+3g).
$$
It is nonzero, since its first component suffices when $b\ne0$ and its second equals $g$ when $b=0$. Hence $(r_3,i_3,t_{3,1})=qv$ for a scalar $q$.

Suppose $q\ne0$. Substitute $qv$ in $E^{(4)},E^{(5)}$, write each of $r_k,i_k,t_{k,1}$ for $k=4,5$ as $q$ times a new variable with the same name, and divide each equation by $q$. If $b=0$, the third resulting equation is $-6g=0$. For $b\ne0$, use the linear eliminations in the first row of the table below. The remaining five polynomials involve only $b,g,b_2$. Substitute $g=G/b,\ b_2=C/b$. In each polynomial divide out its smallest (possibly negative) power of $b$. All remaining exponents of $b$ are even. With $p=b^2$, the five resulting polynomials together with $wpG-1$, where $w$ is a further indeterminate, generate the unit ideal over $\mathbb Q$. The calculation is specified below. Since $pG\ne0$, taking $w=(pG)^{-1}$ gives a contradiction. Thus $q=0$ and $n_3=0$.

**Case $t\ne0$.** Now $g=8b$ and $b\ne0$. Use $M=6$. For $3\le k\le6$, write each $r_k,i_k,t_{k,1}$ as $t$ times a new variable with the same name and divide the equations $E^{(2)},\ldots,E^{(6)}$ by $t$. Use the second row of the table. There remain fourteen polynomials in $b,b_2,r_3,t$, where $r_3$ is the rescaled variable. Substitute $b_2=bC,\ r_3=R/b,\ t=bV$, divide out the smallest power of $b$ in each polynomial, and put $p=b^2$. The ideal of these fourteen polynomials in $\mathbb Q[C,R,V,p]$ contains $p^2$. This contradicts $b\ne0$.

| Case | Variables eliminated in order | Factors allowed in denominators |
| --- | --- | --- |
| $t=0,\ qbg\ne0$, after rescaling | $r_4,t_{4,1},i_4,q,r_5,t_{5,1},i_5,b_3$ | $b,g$ |
| $t\ne0,\ g=8b$, after rescaling | $i_3,t_{3,1}$, then $r_k,t_{k,1},i_k,b_{k-1}$ in this order for $k=4,5,6$ | $b,t$ |

For reproducibility, the elimination on each row of the table works as follows. For the indicated variable $v$, take a current equation $dv-h=0$ with $d,h$ independent of $v$ and with $d$ a unit after inverting the listed factors. Among such equations the verifier takes the one with the fewest terms, breaking ties by list order. Replace each remaining equation $f=\sum_{j=0}^e f_jv^j$ by $\sum_{j=0}^e f_j h^j d^{e-j}$. Remove factors that are units and normalize by the rational leading coefficient. The verifier checks the pivots, divisibility in the rescalings, parity in the change to $p$, and the two final ideal computations. For the latter it computes Gröbner bases in degree reverse lexicographic order over $\mathbb Q$. The first basis contains $1$, and the remainder of $p^2$ by the second basis is zero. These are polynomial ideal membership tests, so the contradictions apply over the reals. This proves (ii-b).

## 4. Parameter points for (i) and (ii-a)

With $L=15$, (i) holds at $(h_0,g_0,s_0)=(-1,2,-1/2)$ and (ii-a) holds at $(h_0,g_0)=(-1,2)$. Reflection in $z=0$ gives $(1,-2,1/2)$ and $(1,-2)$ as well. Indeed, under this reflection $B,U$ transform as vectors and $W,s$ change sign. This follows from the sign change of the oriented cross product in both $N$ and $B\times e_x$. The stage conditions are preserved and the complex line coefficients are conjugated.

For the two calculations take $b=g=1$, $M=6$, and $a=1,0$, respectively. Use all the equations $E^{(d)}$ and the linear eliminations below with nonzero rational pivots. Here $t_k$ denotes $t_{k,1}$.

| Assertion | Variables eliminated in order | Variables left |
| --- | --- | --- |
| (i) | $b_2,b_3,t_3$, then $r_k,b_k,i_k,t_k$ for $k=4,5,6$ | $i_2,t_2,r_2,r_3,i_3$ |
| (ii-a) | $i_2,i_3,t_3$, then $r_k,t_k,i_k$ for $k=4,5,6$ | $r_2,r_3,t_2,b_2,b_3,b_4,b_5$ |

In the first case the ideal of the remaining polynomials contains $1$. In the second it contains $r_2,t_2$, which also gives $i_2=0$ by (6). Here is a rank certificate for these claims. Form an integer matrix $A$ whose rows are coefficient vectors of monomial multiples of the remaining polynomials, clearing denominators in each row. The columns correspond to the union of the monomials that occur. To choose multipliers inexpensively the verifier runs Singular's `lift` over $\mathbb F_{32003}$ and takes the supports in its first column. The certificate uses the resulting monomials only. Each row used in the rank argument is formed from the original rational polynomial.

Let $n$ be the column count and $\nu$ the nullity modulo $32003$. Let $O$ consist of the coordinates occurring with a nonzero entry in some vector of a basis of this modular right kernel. Denote by $A_O$ the restriction to those columns. The following are exact computations. The last column is computed over $\mathbb Q$ using an integer matrix.

| Case | Rows | $n$ | $\nu$ | $\lvert O\rvert$ | $\operatorname{rank}_{\mathbb Q}A_O$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| (i) | 2762 | 2079 | 86 | 564 | 478 |
| (ii-a) | 4812 | 4427 | 578 | 1391 | 813 |

The target monomial $1$ in the first case, and both $r_2,t_2$ in the second, occur outside $O$. A nonzero modular minor gives $\operatorname{rank}_{\mathbb Q}A\ge n-\nu$. Projection of the rational row space onto $O$ has rank $|O|-\nu$ by the table. Its kernel therefore has dimension at least $n-|O|$ and consists of rows supported on the $n-|O|$ complementary coordinates. It is the entire coordinate subspace on those coordinates. In particular, the desired individual monomials lie in the rational row span. This proves the ideal memberships and the stated parameter cases. The rank computation is implemented in [rank_check.c](rank_check.c) and invoked by `python3 verify.py points`.

## 5. Parameter sets for (i) and (ii-a)

The rank argument also gives **(i) on a nonempty Zariski-open subset of its three-dimensional parameter space** and **(ii-a) on a nonempty Zariski-open subset of its parameter plane**, still with $L=15$. Here a Zariski-open set is the complement of a common zero set of polynomials. The construction below specifies the sets by rank tests.

Take $b\ne0$ and write $\rho=b^2,\ \gamma=g/b$ and, in (i), $\alpha=a/b$. In the equations $E^{(d)}$, $2\le d\le6$, substitute $g=b\gamma,\ a=b\alpha$ in (i), and $g=b\gamma,\ a=0$ in (ii-a). Also write each $i_k,b_k,t_{k,1}$ as $b$ times a new variable. Divide each equation by its lowest power of $b$. The resulting powers of $b$ are even, so the resulting equations are polynomials in $\rho$ and the other variables. Use the same order of linear eliminations as in Section 4, this time over the polynomial ring in all variables, dividing only by factors of $\rho\gamma\alpha$ in (i) and $\rho\gamma$ in (ii-a). The verifier tests each division. This gives fourteen polynomials in the first case and seventeen in the second, with polynomial coefficients in the parameters after removal of unit factors.

Use the same lists of monomial multipliers as in Section 4, chosen at the parameter point of that section. Form the coefficient matrix $A$ for the polynomial multiples with parameters indeterminate. Its entries lie in a polynomial ring over $\mathbb Q$. Column supports are taken before specializing, so all possible nonzero columns are included. The target columns again represent $1$ in (i) and $r_2,t_{2,1}$ in (ii-a), using the rescaled variable for $t_{2,1}$.

First specialize the parameters to the point in the table and reduce the rational numbers modulo $32003$. This step gives a **lower** bound on the rank over the parameter field because a nonzero minor at the test is a nonzero polynomial. Let $\nu$ be the test nullity and let $O$ be the column indices occurring in its right kernel. The target columns are outside $O$ in both cases.

| Assertion | Test point | Rows | Columns $n$ | $\nu$ | $\lvert O\rvert$ | Symbolic upper bound on $\operatorname{rank} A_O$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| (i) | $(\alpha,\gamma,\rho)=(3,5,7)$ | 2762 | 2079 | 86 | 564 | 478 |
| (ii-a) | $(\rho,\gamma)=(7,5)$ | 4812 | 4430 | 581 | 1394 | 813 |

The last column is a separate calculation in characteristic zero. Start with the nonzero rows of $A_O$. Choose a row with a nonzero pivot, use it to perform row operations on the other rows, and set it aside. After the indicated number of rows have been set aside, every remaining entry is identically zero over the parameter field. This bounds the rank by the number of rows set aside. The code checks each pivot and checks the zero rows exactly. A pivot choice may be made using a modular computation or a stored list, since only the row operations and the final zero test are needed for the upper bound. The coefficient matrices and pivot choices are constructed in Python. The final zero-row checks use integer polynomial row operations over the parameter ring, dividing out common factors for efficiency. [generic.py](generic.py), [parameter_rank.c](parameter_rank.c), [pivot indices for (i)](pivots_i.txt)

Write $r=n-\nu$ in each case. The computed upper bound $\lvert O\rvert-\nu$ holds after **every** real specialization, since all larger minors of the original polynomial matrix $A_O$ vanish identically. Take the subset where $\operatorname{rank}A\ge r$ and the parameter factors inverted during linear elimination are nonzero. This is Zariski-open by the minor criterion, including after pullback to $(b,g,a)$ or $(b,g)$ with $b\ne0$. It contains the real point obtained by setting $b=\sqrt7$ and choosing the other parameters according to the test point. The lower bound holds there because it holds after modular reduction. At each point of the subset the row-space projection argument in Section 4 gives all target monomials in the row span. For (ii-a), (6) then gives $i_2=0$. This proves the assertions about the open sets without needing to specialize any rational-function pivots used in the symbolic upper-bound calculation.

## 6. Stage six admits deviations for every parameter point

At $L=6$, every $b,g,a$ with $g\ne0$ admits jets with **arbitrary prescribed $r_2,r_3$**. If $a=0$ one may also realize $n_2=0$ and any prescribed $r_3$. In particular none of (i), (ii-a), (ii-b) can use stage six at any of its respective parameter points.

To prove this, construct a polynomial vector field $V=\sum_{k=0}^5 U_k$ and a potential $\chi=\sum_{j=1}^6\chi_j$ by (2)–(5), with $\chi_1=y$, $\chi_2=x(y+bz)$. The only compatibility conditions needed for harmonicity through step five are the two coefficients $y,z$ of $\Delta P$ at step four and the two coefficients $xy,xz$ at step five. Indeed $\Delta P$ has odd parity in $(y,z)$ by the reconstruction formulas. At earlier steps its degree is at most zero. When $\Delta P=0$, (4) gives $\partial_y^2\Delta\chi_{k+1}=0$, with both $\Delta\chi_{k+1}$ and $\partial_y\Delta\chi_{k+1}$ zero on $y=0$ by the defining equations for $C$. Hence $\chi_{k+1}$ is harmonic.

At steps four and five, first perform the plane eliminations in Section 2, solving for $t_{3,3}$ and $t_{4,3}$, respectively. The remaining step-four equation is linear in $i_2$ with coefficient $2g$, and the remaining step-five equation is linear in $i_3$ with coefficient $6g$. The former involves neither $i_3$ nor the line data of order three. These coefficient identities follow from (3)–(5) and are checked by `verify.py`. Thus one can choose $r_2,r_3,t_{2,1}$ and all other undetermined data freely and solve in succession. For $a=0$ and prescribed $n_2=0$, choose $r_2=t_{2,1}=0$. Then (6) yields $i_2=0$.

The constructed $\chi$ is odd under $\sigma$ by (4). The degree-two step gives $\partial_y^2\chi_3=-2y-(b+c)z$ since $A=0$ there and $Q=U_1\cdot B_1$. It follows that $G_y(0)=0$, $G_z(0)=-2g$, and $W(0)=4g$ by using $G_j=2\partial_j B_x+F_{yj}$ at $0$ as in Section 1, with $F_{yy}=2(1+\chi_{yyy})$ and $F_{yz}=2(b+\chi_{yyz})$. Thus $U=N/W$ exists for this $\chi$.

It remains to check that the construction really gives a stage-six jet with the prescribed data for $U$. Equations (3)–(5) give
$$
 V\cdot B=1+O(|p|^6),\qquad S_V B=O(|p|^5),\qquad
 [\operatorname{div}V]_0=O(|p|^5).
$$
For harmonic $\chi$, direct differentiation gives
$$
 B\cdot\nabla\operatorname{div}V
     =2\operatorname{div}(S_V B)-\Delta(V\cdot B)=O(|p|^4).
$$
Consequently $\operatorname{div}V=O(|p|^5)$. Otherwise its lowest homogeneous term of degree below five vanishes on $y=0$ and has zero $y$-derivative, since $B(0)=e_y$, an impossibility. We also have $[V,B]=\nabla(V\cdot B)-2S_VB=O(|p|^5)$. Applying the bracket successively to $\chi,F,G$ gives $VF=O(|p|^5),\ VG=O(|p|^4),\ VH=O(|p|^3)$. Since $d\chi,dF,dG$ form a basis near $0$, their evaluations on $U-V$ give $U-V=O(|p|^4)$. Thus $T=W\,UH=O(|p|^3)$ and $D=-W^2\operatorname{div}U=O(|p|^3)$. These are precisely the stage-six vanishing orders. All requested line data through degree three agree with those of $V$, including $U(0)=e_y$ and $s_0=-a/2$. This proves the construction.

## 7. Nonemptiness at every stage when $s_0=0$

Fix $b$ and $g\ne0$ and let $c=b+g$. Consider the affine vector field
$$
 K=e_y+K_1,\qquad K_1=(y+cz,-x,-cx).
$$
Its derivative is skew-symmetric. We construct a formal harmonic potential with $K\chi=1$, using homogeneous polynomials only. Start with $\chi_1=y$. Given a harmonic $\chi_k$ odd under $\sigma$, put $f=-K_1\cdot\nabla\chi_k$. The polynomial $f$ is even under $\sigma$ and harmonic. Indeed $K_1$ transforms by $-\sigma$, and $K_1\cdot\nabla$ commutes with $\Delta$ since $DK_1$ is constant and skew-symmetric. With the notation of (4), choose
$$
 \chi_{k+1}=I_y f+C([\partial_y f]_0,b_k x^k z),\qquad k\ge1 ,
$$
where $b_1=b$ and all $b_k$ for $k\ge2$ are arbitrary. This is homogeneous of degree $k+1$ and odd under $\sigma$. It has $\partial_y\chi_{k+1}=f$. Its Laplacian vanishes on $y=0$ by the defining equation for $C$, and its Laplacian has zero $y$-derivative because $f$ is harmonic. Thus $\Delta\chi_{k+1}=0$. The recurrence gives $\chi_2=x(y+bz)$ and, degree by degree, $K\chi=1$ for $\chi=\sum_{k\ge1}\chi_k$.

Write $B=\nabla\chi$ in the formal power series ring. By the identity in (1) and $S_K=0$, we have $[K,B]=\nabla(K\chi)=0$. Hence $KF=K(B\chi)=0$, $KG=K(BF)=0$ and $KH=0$. At the origin $F_x=2$ and $F_y=F_z=0$. Differentiating $KF=0$ in $z$ gives $F_{yz}=-2c$. Consequently $G_z=2b+F_{yz}=-2g$ and $W(0)=4g$. The series $W$ is invertible. Since $K$ and $N/W$ agree on $\chi,F,G$ and the three differentials form a basis, $K=N/W$. It follows that $T=W\,KH=0$ and $D=-W^2\operatorname{div}K=0$ as formal series.

For every $L\ge6$, truncating $\chi$ at total degree $L$ gives a polynomial in $J_L(-b,2g,0)$. Indeed all its homogeneous terms are harmonic and odd, the parameters use only the indicated low degrees, and by the nominal-stage bound the coefficients of $T,D$ required at stage $L$ coincide with their formal values. On the line $K_y+iK_z=1-(1+ic)x$ and $S_K=0$. Thus these jets have $n_2=n_3=s_1=0$.

## Remaining assertions

Part (ii-b) is proved in full. For (i) and (ii-a), I have not excluded bad jets at parameter points outside the sets certified in Sections 4 and 5. In particular the generic rank tests use $b\ne0$ and leave the case $h_0=0$ open for these two assertions.
