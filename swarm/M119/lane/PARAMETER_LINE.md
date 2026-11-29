# A cofinite family with a stage-10 obstruction

There is a nonzero polynomial $P\in\mathbb Z[g]$ with $P(1)\ne0$ such that $J_{10}(1,g,1)$ is empty whenever $gP(g)\ne0$. In particular, stage 10 works for all but finitely many real $g$ on this line.

Use the harmonic Cauchy coordinates and polynomial elimination in [AX_COMPUTATION.md](AX_COMPUTATION.md), keeping $g$ an indeterminate. Work over $K=\mathbb Q(g)$. The ten necessary residual equations $p_i$ in five unknowns have weighted degrees
$$
7,6,9,8,10,9,8,11,10,12
$$
for weights $(4,3,2,2,1)$ in the coordinate order $(a_{40},a_{41},a_{42},a_{30},a_{31})$. Form the matrix $M$ whose rows are the coefficient vectors of all monomial multiples $w^\nu p_i$ of weighted degree at most 18. It has 1,560 rows and 1,461 columns. Let $M_H$ consist of its 874 columns of weights 15 through 18. All counts include weight zero when applicable.

Two rank bounds give the obstruction.

1. $\operatorname{rank}_K M\ge 1402$. At $g=1$, the exact sample computation exhibits a minor of size 1,402 whose reduction modulo 32003 is nonzero. That same minor over $K$ is nonzero and is defined at 1. The sample verifier runs with `python3 alg_verify.py`.
2. $\operatorname{rank}_K M_H\le815$. The attached certificate gives 59 linearly independent right null vectors. Its verification runs with `python3 check_parameter_line.py`. For each equation the verifier multiplies its top four weight layers by a nonzero integer times a power of $g$ to clear denominators. This scales all the rows coming from that equation by the same unit over $K$. After removal of zero rows, the resulting $1,208\times874$ matrix has polynomial entries of degree at most 7 in $g$. The entries of the 59 certificate vectors have degree at most 13. The verifier checks the product at the 21 integers $1,\ldots,21$, giving the polynomial identity by interpolation. At $g=1$ each vector has a nonzero coordinate at which all other vectors vanish. This certifies independence over $K$.

Project the row space of $M$ onto the high-weight columns. The dimension of the kernel is at least $1402-815=587$. There are exactly $1461-874=587$ low-weight columns, so every vector supported on those columns belongs to the row space. In particular the constant polynomial $1$ is a polynomial combination of the residual equations.

For specialization, the upper rank bound means all $816\times816$ minors of $M_H$ vanish identically. The lower rank bound holds wherever the selected minor of $M$ is defined and nonzero. Clearing all denominators from that minor and the elimination gives a polynomial $P$ as claimed. The elimination pivots used here are nonzero at $g=1$. The proof allows an exceptional $g\ne0$ to be a root of $P$ and makes no assertion about that fiber.

The reflection $(x,y,z)\mapsto(x,y,-z)$ also gives the result for $J_{10}(-1,g,-1)$ away from a finite set. It negates $h,g,s$ and preserves vanishing of the two determinant conditions.
