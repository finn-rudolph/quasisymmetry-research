# The guarded four-velocity fibre at two primes

## Equations and open set

Use the Bishop section at Wronskian normalization $\delta=1$, with the initial data
$$
(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J)
=(1,t^{-1},a,a/t+1,tc,d/t,tcu,dv/t,cd e/i).
$$
Here $e=iJ/(cd)$, $b=a+t$, and the four velocities $a,u,v,e$ are unrestricted. In the order $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, specialize the seven lower constants to $(7,11,13,17,19,23,29)$. Set $(t,c,d)=(2,3,5)$. Assume $tcd\,g_a g_b\ne0$, where $g_a=h_F-a^2-2tc$ and $g_b=h_F-(a+t)^2+2td$. The recovered upper constants are functions on the fibre.

Use the Taylor coefficients of the Bishop flow in X64's raw equations. Recover $h_{FFF}=\Xi$ first. For each of W12 and W21 at level five take the Taylor coefficients of order 0 and 1 with all upper profiles frozen. These four rows give a matrix $A$ in the four cubic coefficients and right hand side $b_0$. Solve $A m=b_0$ by Cramer's rule. Solve H22 at order zero for $h_{FFFF}$. The script checks that the determinant of $A$ differs from $g_ag_b$ by a unit and that the H22 coefficient used to solve for $h_{FFFF}$ is a unit.

Let $G_0=D\Xi$ and append W12 and W21 at order 2 and H22 at order 1, substituting the recovered upper values into the frozen expansions and clearing their guarded denominators. Their common zeros express constancy of the recovered profiles to first order along the Bishop direction. To check this, differentiate the four cubic recovery equations pointwise. Modulo $D\Xi$, the only difference from frozen differentiation is $A Dm$. In the first two rows the frozen derivative is zero by the second pair of recovery equations. In the second pair the frozen derivatives are twice the order-two coefficients. Invertibility of $A$ gives equivalence to $Dm=0$. Modulo these conditions differentiating H22 at order zero shows equivalence of its frozen derivative to $D h_{FFFF}=0$. This proof works after localization. The code removes only powers of the guard and nonzero field scalars.

For $\Psi$, divide the three level-six mixed W forcing terms by their signed coefficients of $n_{FFFF}$, giving $q_j$ for $j=1,2,3$. The obstruction is
$$
Dq_2-2g_a(q_3-q_2)/t-2g_b(q_2-q_1)/t .
$$
Here $D$ freezes the recovered profiles. It agrees with their total derivative on $V(G)$. The code checks the three normalizers, their order-one value for $j=2$, and the support of the denominator before adjoining its numerator.

## Results on the two finite-field fibres (CLAIM under swarm grading)

At both 65521 and 65537, the explicitly guarded ideal $(G,zg_a g_b-1)$ has dimension zero and vector-space dimension 1226. The ideal with $\Psi$ added is the unit ideal at both primes. These counts include every geometric point on each fixed fibre. The exact leading-ideal run for $G$ uses msolve exact sparse linear algebra. The unit test uses probabilistic linear algebra, followed by a deterministic verification using the parametrization of $V(G)$.

The univariate eliminant $w(e)$ is squarefree of degree 1226. Substitute the parametrization into the raw equations in $\mathbb F_p[e]/(w)$. All four equations vanish. The guard, the determinant of the raw velocity Jacobian, and the numerator and denominator of $\Psi$ mapped to this quotient are each coprime to $w$. The distinct values of $e$ separate all 1226 points.

## A characteristic-zero consequence

At $p=65521$, $(a,u,v,e)=(25758,4262,3988,50595)$ satisfies the four raw equations. The guard is 53539, the determinant of the raw velocity Jacobian is 64849, and the reduced numerator and denominator of $\Psi$ are 11984 and 44487. The code uses the smallest nonnegative square root of $-1$ in this field. Every value is a residue modulo 65521.

All equations before finite-field normalization are rational with denominators invertible on this chart, after choosing the unramified embedding of $\mathbb Z[i]$ associated to this root of $-1$. Hensel's lemma lifts each of the 1226 distinct smooth special-fibre points, after an unramified residue field extension when required, at the seven specified rational lower constants and the three specified rational positions. The velocity Jacobian stays invertible and $\Psi$ stays nonzero at each lift. The fibre is étale there, so its four coordinates are algebraic in characteristic zero. The distinct lifted $e$ values prove that the specified characteristic-zero slice has at least 1226 distinct such points.

Varying the three positions gives a smooth three-dimensional germ of $V(G)$ at each lift, with dominant position projection on which $\Psi$ is generically nonzero. One can also vary the seven lower constants. The universal map from the locus of invertible velocity Jacobian in $V(G)$ to these ten base variables is étale at every lifted point. Its image after excluding $\Psi=0$ contains a nonempty Zariski-open subset. This establishes the existence of components where $\Psi$ imposes a new condition. Other components of $V(G)$, special profile fibres and zeros of $\Psi$ elsewhere remain possible.

## Reproduction

Generate the raw level-six file with swarm/X78/brief/export_L6.py if it is absent (the default scratch path is used). For each prime p = 65521, 65537, run these scripts through swarm/sw run X78, replacing each literal p with its decimal value.

    swarm/X78/fibre_ideal.py --prime p
    swarm/X78/fibre_ideal.py --prime p --psi
    swarm/X78/fibre_gb.py swarm/X78/scratch/fibre_p_G_w1.in
    swarm/X78/fibre_gb.py swarm/X78/scratch/fibre_p_GP_w1.in --unit
    swarm/X78/fibre_gb.py swarm/X78/scratch/fibre_p_G_w1.in --mode solve
    swarm/X78/fibre_etale.py --prime p

Running swarm/X78/fibre_point.py --prime 65521 selects the root of smallest field degree with the displayed direct four-variable certificate. The log is fibre_four.txt.

## Seeded lower and position values

A second pair of computations uses Python's Random(781337) seeded separately for each prime and draws ten integers uniformly via randrange(2,1001). The first seven are the lower values $(230,528,501,938,662,765,346)$ in the order above. The last three give $(t,c,d)=(654,22,329)$. The input rational integers are identical across primes.

At both 65521 and 65537 the complete guarded finite-field $G$ fibre again has length 1226. Its separating $e$ eliminant has degree 1226 and is squarefree. Direct substitution shows $G=0$ and invertibility of the velocity Jacobian, guard, and both parts of $\Psi$ everywhere in the quotient. The reduced fibre with $\Psi$ adjoined is empty. The Hensel argument therefore gives at least 1226 separated smooth characteristic-zero points with $\Psi\ne0$ for this second exact rational specialization as well.

Use --seed 781337 on fibre_ideal.py and fibre_etale.py and replace the input file prefix fibre_p_ by fibre_p_s781337_ in the solver commands. The two-prime transcript and SHA-256 identities are in fibre_sample.txt.
