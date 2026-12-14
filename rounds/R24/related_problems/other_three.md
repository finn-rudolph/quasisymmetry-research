# Three tests of the method

These are structural checks of possible approaches to the [other three open problems](https://www.claymath.org/millennium-problems/). The elementary calculations are illustrations without priority claims.

## Birch and Swinnerton-Dyer

[Wiles's problem statement, p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) asks whether the order of $L(E,s)$ at $s=1$ equals the rank of $E(\mathbb Q)$. The order is exactly the residue of $L'/L$ there, with residue zero at a regular nonzero value. This suggests applying the project's differential algebra to that logarithmic derivative.

**A rigorous obstruction.** With $D=d/ds$, the function $F=-L'/L$ cannot belong to any $D$-stable field of meromorphic germs of finite transcendence degree over $\mathbb C$. This follows from [Ostrowski's theorem on Dirichlet series, Theorem 1](https://arxiv.org/pdf/2211.02088#page=10). Here is a direct argument in this case.

Use Wiles's incomplete Euler product. Far enough to the right the absolutely convergent series for $F$ is supported on prime powers. At every retained prime $p$, the factor $(1-a_p p^{-s}+p^{1-2s})^{-1}$ supplies a nonzero first coefficient at $p^{-m_p s}$, with $m_p=1$ if $a_p\ne0$ and $m_p=2$ otherwise. In the latter case all exponents at $p$ are even.

Suppose $P(F,DF,\ldots,D^q F)=0$ for a nonzero polynomial with complex coefficients. An identity of germs continues to the right half-plane. Uniqueness of Dirichlet coefficients makes it a formal identity. Keep just the terms whose indices are supported on any $q+1$ selected good primes. This operation respects products by unique factorization. In the variables $X_p=p^{-m_p s}$ the resulting $q+1$ series have zero constant term and linear coefficient matrix

$$
 \big[c_p(-m_p\log p)^j\big]_{0\le j\le q,\ p\text{ selected}},\qquad c_p\ne0 .
$$

It is an invertible Vandermonde matrix up to column scales, so the lowest nonzero homogeneous part of $P$ survives substitution. Contradiction. Finite transcendence degree would have forced precisely such a relation.

Thus even adding finitely many independent phases with rational evolution, as in the project's [transport argument](../../../swarm/X162/fields.md), cannot capture this function. This excludes a direct differential-algebraic approach **in $s$**. It does not exclude arguments about a single special value using arithmetic geometry. The project supplies no link from that residue to independent rational points.

## P versus NP

The relevant project tools here are [exact polynomial certificates](../../../swarm/M152/FORMAT.md) and [unit-ideal tests](../../../swarm/X161/slow.md). In proof complexity, [Grochow–Pitassi](https://arxiv.org/abs/1404.3820) study arithmetic circuits certifying inconsistency. [Forbes–Shpilka–Tzameret–Wigderson](https://arxiv.org/abs/1606.05050) use lower bounds for functions agreeing with reciprocals on Boolean inputs to limit restricted proof systems.

A small pole calculation illustrates the reach of this approach. Let $x,y$ be two $m$-bit blocks encoding integers $a,b$ by binary expansion, and $f=1+a+2^m b$. Any certificate $1=gf+\sum h_i(z_i^2-z_i)$, where the $z_i$ are all the bits, forces $g=1/f$ on the cube. Its matrix of values has rank $2^m$ over $\mathbb Q$. A dependence among columns would make

$$
 \sum_{b=0}^{2^m-1}\frac{c_b}{1+t+2^m b}
$$

vanish at all $2^m$ possible $t=a$. Its numerator after clearing denominators has smaller degree, hence is zero. The distinct simple poles then force every $c_b=0$.

Thus writing $g$ as a sum of products $A_j(x)B_j(y)$ requires at least $2^m$ summands. But even $\prod_i(1+x_i y_i)$ has full value-matrix rank for this split, by taking tensor powers of an invertible two-by-two matrix, while its arithmetic circuit has linear size. Also, deciding inconsistency of this particular system requires only positivity. [Cook's question](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf) concerns all polynomial-time decision procedures. The project gives neither a bound on unrestricted procedures nor a polynomial-time algorithm for arbitrary SAT instances.

## Yang–Mills existence and mass gap

[Jaffe–Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require a nontrivial quantum theory on $\mathbb R^4$ for each compact simple gauge group, with an interval $(0,\Delta)$ free of the Hamiltonian's spectrum. A [recent announcement](https://openai.com/index/building-scientific-understanding-with-academic-communities/) addresses existence. I make no assessment of that claim. In particular the gap remains a distinct target.

Assume a Hamiltonian has been constructed. For $v\perp\ker H$, the spectral theorem makes $\langle v,(s+H)^{-1}v\rangle$ the transform of a positive measure. At a finite-dimensional cutoff, isolated energies with nonzero weight give poles. An exclusion that works separately at every cutoff can still lose the gap. For example, for real $s>0$,

$$
 R_m(s)=\frac1m\sum_{j=1}^m\frac1{s+j/m}
 \longrightarrow\int_0^1\frac{dE}{s+E}=\log\frac{s+1}{s}.
$$

Each $R_m$ is rational and regular at zero. The limiting positive spectral measure has support down to zero. Its Euclidean time correlation $(1-e^{-t})/t$ decays only polynomially. This model also shows why analyticity for positive time and differential equations alone are insufficient.

One sufficient input would be a uniform bound $\langle v,e^{-tH}v\rangle\le C_v e^{-\Delta t}$ on a dense set in $(\ker H)^\perp$, with one $\Delta>0$. Any mass below that threshold would violate it. The MHD proof's continuation estimates concern a classical field and a symmetry variation. They supply no corresponding uniform spectral estimate or construction of quantum observables.
