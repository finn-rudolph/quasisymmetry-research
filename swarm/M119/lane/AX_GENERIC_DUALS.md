# A generic finite-stage obstruction

**Theorem.** There is a nonempty Zariski-open subset of the real parameter space on which $J_{10}(h,g,s)$ is empty. The obstruction on this subset also rules out complex jets.

Let $K=\mathbb Q(h,g,s)$. The harmonic Cauchy recurrence and elimination described in [AX_COMPUTATION.md](AX_COMPUTATION.md) yield ten necessary polynomial equations in five variables
$$
(A,B,C,D,E)=(a_{40},a_{41},a_{42},a_{30},a_{31})
$$
over $K$. Here $D$ denotes a jet coordinate. Denote the residual polynomials by $P_1,\ldots,P_{10}$. The first five come from stage 9. Their weights, with variable weights $(4,3,2,2,1)$, are $7,6,9,8,10$. The five stage-10 residuals have weights $9,8,11,10,12$.

Form the Macaulay matrix $M$ whose rows are all $mP_i$ of weighted degree at most 18, where $m$ ranges over monomials. There are 1560 rows and 1461 columns. The specialized rank calculation at $(1,1,1)$ supplies a nonzero minor of size 1402. Hence $\operatorname{rank}_K M\ge1402$. We prove the reverse bound even after adjoining the row $(1,0,\ldots,0)$ for the constant polynomial. This places the constant in the row span over $K$. Clearing the denominators of a representation of $1$ gives the claimed obstruction away from the zero set of a nonzero parameter polynomial and the poles of the elimination. The statement about every parameter in the original problem requires further work on that exceptional set.

## Elimination over the parameter field

After the homogeneous Cauchy solve, list the remaining $c$-coefficients first, then those of $v|_{y=0}$, each sorted by increasing $(x,y,z)$ exponents, omitting identically zero entries. Stages 7–10 have respectively 3, 3, 8 and 8 rows. Denote a row by $(k,j)$ with stage $k$ and one-based index $j$. The singleton pivots $(7,2),(7,1),(8,1),(9,1),(10,1)$ on $a_{52},a_{51},a_{61},a_{71},a_{81}$ have coefficients $(h/g)(96,192,64,960,320)$.

For the other coordinates use three two-by-two systems from adjacent stages. The following matrices are multiplied by $g$ to remove their common denominator.

| Rows | Coordinates | Scaled coefficient matrix | Scaled determinant |
|---|---|---|---|
| $(7,3),(8,2)$ | $a_{50},a_{62}$ | $\begin{pmatrix}960(h+s)&-96h-48s\\-320h&32h\end{pmatrix}$ | $15360hs$ |
| $(8,3),(9,2)$ | $a_{60},a_{72}$ | $\begin{pmatrix}320(h+s)&640h+320s\\480h&960h\end{pmatrix}$ | $153600hs$ |
| $(9,7),(10,2)$ | $a_{70},a_{82}$ | $\begin{pmatrix}6720(h+s)&-320h-160s\\-6720h&320h\end{pmatrix}$ | $1075200hs$ |

Substitute the solved coordinates successively. At stage 9 take rows 3, 4, 5, 6, and the sum of rows 8 and 7. At stage 10 take rows 3, 4, 5, 6 and row 8 plus $3/5$ of row 7. The last combination cancels the remaining occurrences of $a_{80},a_{92}$. All ten equations now belong to $\mathbb Q[h^{\pm1},g^{\pm1},s^{\pm1}][A,B,C,D,E]$.

The generator checks every stated pivot coefficient against its raw row, performs Cramer's rule, and specializes **all terms of all ten resulting polynomials** at $(1,1,1)$. They agree coefficient by coefficient with the independent stagewise pivot calculation used for the sample proof. The upper four weight layers emitted from these polynomials have SHA-256 digest 16d932060bafdb96fdcdd7167f0681a74b53182c105204cf8cddd50b95f84021.

## Functionals supported on the four highest weights

Introduce a homogenizing variable $t$ of weight 1. Identify the monomial $m$ of weight $w\le18$ with $m t^{18-w}$. Write $P_i^*$ for the weighted homogenization of $P_i$ to its own weight. In
$$
S=K[A,B,C,D,E,t]/(t^4)
$$
only terms from its four highest weights survive. Multiplying $P_i^*$ by any suitable homogeneous monomial and taking its weight-18 coefficient vector produces exactly the restriction of a row of $M$ to columns of weights 15 through 18. Consequently any functional on $S_{18}$ that annihilates the relevant ideal extends by zero to the lower weights. It kills all rows of $M$ and the constant row. We construct 59 independent functionals of this kind, giving the desired upper bound $1461-59=1402$.

At $t=0$ the following four families of points and two extra points annihilate all ten forms. The parameter $u$ ranges over $K$. For the first family set $(A,B,C,D,E)=(u,0,3,1,0)$. For the remaining families set $E=1$ and use the scaled coordinates
$$
(a,b,c,d)=(h^3 A,h^2 B,h C,h D).
$$

| Family | Scaled coordinates or formula |
|---|---|
| II | $(a,b,c,d)=(0,0,3u,u)$ |
| III | $(a,b,c,d)=(0,0,24u/7,u)$ |
| IV | $d=2(1-u^2)/3,\ b=4(1-3u^2+2u^3),\ c=6d,\ a=(8b-54d^2)/3$ |
| V and VI | $b=c=r^2,\ d=(r^2-r)/3,\ a=2r^4/3-r^3$, for $r=4h/(2h-g)$ and $r=2h/s$ |

Direct substitution in the ten leading forms gives zero identically over $K$, including throughout each one-parameter family. One way to find the last two points is to restrict the leading stage-9 equations to $b=c=r^2,\ d=(r^2-r)/3,\ a=2r^4/3-r^3$. Their gcd in $K[r]$, up to nonzero scalars, is $r(r-2)((g-2h)r+4h)(sr-2h)$.

Two finite local rings give additional functionals. Use $E=1$ and dehomogenize the forms in $A,B,C,D,t$. At the point
$$
p=(0,0,3d_0,d_0,0),\qquad d_0=-4/(3s),
$$
in these **unscaled** coordinates, the ten-by-five Jacobian has rank 3 over $K$. Thus the quotient by the dehomogenized equations and the square of the maximal ideal at $p$ has vector-space dimension $1+5-3=3$.

At the origin in the same chart, use the quotient
$$
\mathcal A=
\frac{K[A,B,C,D,t]}{(P_1^*,\ldots,P_{10}^*,\,t^4,\,(A,B,C,D,t)^7)}.
$$
The forms here are evaluated at $E=1$. This truncation makes the calculation local automatically. The first five residuals with the two truncation ideals give a quotient of dimension 39. Reducing the other five residuals by this first standard basis and computing the incremental standard basis gives $\dim_K\mathcal A=35$. Both calculations use exact rational-function arithmetic. Duals of these quotient spaces act on $S_{18}$ by dehomogenization and passage to the local quotient.

## Checking independence and specialization

Specialize at $(h,g,s)=(2,5,3)$ in $\mathbb F_{32003}$. The dimensions of the two local quotients calculated there are again 3 and 35. The defining linear systems for their duals therefore have the same ranks as over $K$. A square minor realizing each specialized rank stays invertible over $K$, so ordinary elimination with this minor lifts the specialized nullspace basis to vectors over $K$. All the rational point evaluations above also specialize at this triple.

For the numerical rank test use $u=0,\ldots,23$ on families I–III and $u=-4,\ldots,19$ on family IV, together with V, VI and $p$. The point evaluations span 41 dimensions. Adding the dual space at $p$ increases this to 42. Adding the order-six dual space at the origin increases the dimension to **59**. A nonzero specialized minor of these lifted functionals proves their independence over $K$.

The modular calculation constructs the local duals directly. In coordinates centered at the point it lists the divided derivatives of orders through 1 or 6, with $t$-degree below 4. It imposes annihilation on every truncated monomial multiple of each local equation. The surviving linear combinations are evaluated on the weight-18 monomials of $S$. This also explains the role of the four highest weights in the computation.

## Reproduction

The following commands take the exact Laurent-polynomial layers generated by the paired elimination as input. The geometry and length checks use Singular and Python 3. The independence check also uses NumPy.

    python3 -B generic_residuals.py
    python3 -B alg_generic_geometry.py generic_layers.txt | Singular -q
    python3 -B alg_local_length.py generic_layers.txt | Singular -q
    python3 -B alg_generic_witness.py generic_layers.txt

After the generator checks the specialization and file digest, the geometry calculation returns six zero residual counts and Jacobian rank 3. The second returns lengths 39 and 35 and zero input remainders. The third returns ranks 41, 42 and 59 and confirms the specialized length 35.

## Two parameter planes and individual rational fibers

All size-1403 minors of the augmented matrix vanish identically over the parameter field. The paired elimination expresses the entries as Laurent polynomials in $h,g,s$, so these identities specialize wherever $hgs\ne0$. It follows that a single size-1402 minor surviving at a point of a parameter plane proves the obstruction on a nonempty Zariski-open subset of that plane.

This applies to the plane $s=-2h$, using $(1,1,-2)$, and to the plane $s=h-g/4$, using $(1,1,3/4)$. In both cases the full matrix with the specified generic row degrees has rank 1402 modulo 32003. An exact rational calculation also gives a polynomial combination equal to a nonzero constant at each of these triples. The respective common denominators in the integer checks have 12,293 and 11,999 bits. These tests impose the original jet conditions of STATEMENT.md. They do not require alignment along a surface.

    python3 -B generic_residuals.py --fiber 1 1 -2
    python3 -B generic_residuals.py --fiber 1 1 3/4

The same command accepts any three nonzero rational inputs and attempts the degree-18 certificate. A successful final integer identity proves emptiness for those inputs. Failure to find the identity leaves the fiber undecided.

There is a single explicit polynomial describing the real rank test. Clear the Laurent and integer denominators in each polynomial $P_i$ by a nonzero integer times a monomial in $h,g,s$ and scale all its rows by this factor. Call the resulting polynomial matrix $M_0$. Take
$$
\mathcal P(h,g,s)=(hgs)^2[z^{1402}]\det\!\left(I_{1461}+zM_0^{\mathsf T}M_0\right).
$$
By the principal minor formula and Cauchy–Binet the indicated coefficient is the sum of the squares of **all** order-1402 minors of $M_0$. For a real triple with $hgs\ne0$, it is positive exactly when the rank reaches 1402. Thus $\mathcal P>0$ implies $J_{10}=\varnothing$, and $\mathcal P(1,1,1)>0$. Any counterexample to (AX) must lie on $\mathcal P=0$. On that algebraic set a rank drop in this particular matrix does not imply existence of a jet.

The generated numerators of the ten residuals have total degree at most 28 in the five jet variables and three parameters together. Their Laurent shifts are nonpositive in $h,g,s$, so the numerators themselves can be used for $M_0$ after clearing rational coefficients. Each matrix entry has parameter degree at most 28. Consequently a single surviving minor at $(1,1,1)$, multiplied by $hgs$, already confines every possible counterexample to the zero set of a nonzero integer polynomial of degree at most $1402\cdot28+3=39259$.
