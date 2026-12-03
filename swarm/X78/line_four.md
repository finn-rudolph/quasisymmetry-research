# Four-dimensional affine sections of the SL position pencil

The source is the actual normalized seven-equation input of SL21 or SL37. The two input digests are hard-coded and checked by line_four.py. The lower profile tuple is $(21788,6888,19272,13681,21986,33157,57281)$. The input keeps $t=7633$ fixed and sets $c=y$ and $d$ to the original affine function of $y$ from position seed 79231. The seven rows are $G=(X,U,V,L)$, the middle level-six consistency $\Psi$, and its two outer recovered-coefficient first derivatives $N_u,N_v$. The complete open-chart guard is the source Rabinowitsch coefficient.

For seed 78392 the mixed affine section is
$$
 e=462+444a+333u+388v+443y .
$$
A second coordinate section fixes $a=462$. Both have four free geometric coordinates and retain the full varying position parameter $y$. Each source polynomial and its guard are pulled back coefficientwise in FLINT. Two generated pointwise evaluations check every substituted row and guard. The new files use an ordinary reciprocal $z g=1$. Replacing the source Kummer weight four with weight one preserves emptiness and dimension on the open chart, and gives ordinary scheme length when a quotient is finite.

On the $a=462$ section the guard $g$ is a univariate quartic in $y$. Up to a nonzero scalar it is $y(y-28923)(21788-462^2-2\cdot7633y)(21788-(462+7633)^2+2\cdot7633\cdot61163(y-28923))$. To reduce equation degrees, line_four_balance.py uses the already present reciprocal $z$. Repeated Euclidean division writes any row as $P=\sum_j R_j g^j$, with $\deg_y R_j<4$. For an integer $k\geq0$ it uses the polynomial
$$
 F_k=\sum_{j\ge k} R_j g^{j-k}+\sum_{j<k}R_j z^{k-j}.
$$
Modulo $zg-1$ this is exactly $z^kP$. Any nonempty set of the shifted forms for one row generates its original localized principal ideal. The code checks the initial expansion by exact multiplication and evaluates all selected shifts at two points of the chart.

All solver limits for these tests were at most 100 seconds and below 2 GB per process. Finite-field conclusions concern the named sections; no upper bound for an unsliced complex component follows from their emptiness by itself.

## Bounded mixed-section attempts

At $p=65521$ the direct inverse-guard test of all seven mixed-section rows stopped after 65 seconds at 1.15 GB. The four direct $G$ rows stopped after 75 seconds at 1.02 GB. A third test requested an exact ordinary basis of the seven rows in four variables, suitable for testing membership of a guard power, and stopped after 65 seconds at 0.86 GB before obtaining the basis. All three attempts gave no answer. The pullback inputs were generated and checked at both primes.

## Result on the coordinate section

On $a=462$, the free geometric variables are $u,v,e,y$, with $c=y$ and $d=61163(y-28923)$. At both $p=65521$ and $p=65537$, the exact sparse linear-algebra computation for $G$ gives dimension zero and quotient length **1510**. This is scheme length with multiplicity. At those same primes the guarded ideals $(G,\Psi)$ and $(G,\Psi,N_u,N_v)$ are the unit ideal (CLAIM under the swarm grading). The complete chart was retained, with all recovered upper profiles substituted from the normalized source equations. The upper derivative tests are redundant on this finite-field section once $\Psi$ has been imposed.

With span 1, keep every shift whose total degree is at most one above the minimum among the competing shifts for that row. The lowest attainable degrees of the seven rows are $9,12,12,12,14,15,15$. The seven-row calculation has 17 generators including the inverse equation. The two $G$ leading-ideal calculations used msolve -g 1 -l 2 and returned 561 leading monomials in 1.3 seconds each. All four unit tests used msolve -g 1 -l 44 and took 1.3–1.4 seconds with 0.11 GB observed peak RSS.

From the repository root, run the following through swarm/sw run X78 with p replaced by 65521 and 65537.

    swarm/X78/line_four_job.py p full --section fixed_a --span 1 --unit
    swarm/X78/line_four_job.py p GP --section fixed_a --span 1 --unit
    swarm/X78/line_four_job.py p G --section fixed_a --span 1

The starting files are reproduced by swarm/X78/line_ideal.py --prime p --kind pencil --seed 79231 --profile-seed 78361 --extra Psi,Nu,Nv --weight 4, with the level-six raw data available as in the preceding report. The public transcript line_four.txt lists each input digest and outcome.
