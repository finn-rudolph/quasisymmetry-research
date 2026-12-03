# A fixed-profile sampling test for dominance of the position projection

The prime is $p=2013265921$, the normalization is $\delta=1$, and the seven lower constants are the SL37 integer tuple $(21788,6888,19272,13681,21986,33157,57281)$. Let $X$ be the affine zero set of the four global cleared polynomials $G$ and the global cleared numerator of $\Psi$ in the seven coordinates $(a,u,v,e,t,c,d)$ over $\overline{\mathbb F}_p$. A guarded solution is a point of $X$. The hypothesis tested is that some component of $X$ projects dominantly onto all three positions $(t,c,d)$.

All three predeclared unguarded fibres gave the unit ideal with exact linear algebra. Each four-variable solve finished in 0.3 seconds. The regenerated global total degrees are $14,24,24,22,30$. Thus $N=7$, $r=3$, $D=30$, and $\Delta=810000$ in the proof below. Under the dominance hypothesis, the probability of three empty fibres is at most
\[
 \left(\frac{809999}{503316480}\right)^3
 = 4.168021938\ldots\times10^{-9}.
\]
This gives one-sided evidence against a dominant component at the specified prime and fixed lower tuple. The geometric assertions proved by the solver are emptiness of those three individual fibres. The test leaves projections of dimension at most two open and gives no characteristic-zero exclusion. Grade **CLAIM**, internally checked. [Full generation, input hashes and exact solve transcript](sample_dominance_measurement.txt)

## Degree and miss-probability bounds

Let $k$ be an algebraic closure of $\mathbb F_p$ and suppose $X\subset\mathbb A^N_k$ is cut out by polynomials of degrees at most $D$. Write $\pi$ for projection onto $r$ coordinates and assume that some irreducible component $C$ maps dominantly. There exists a nonzero $b\in k[y_1,\ldots,y_r]$ of degree at most $(N-r)(D^{N-r}-1)$ such that every $\pi$-fibre over $b\ne0$ meets $X$. Here $D\ge1$ and $N>r$.

Indeed, if $C$ has codimension $c$, it is an isolated component of $c$ suitable linear combinations of the defining polynomials. To see this, localize at its generic point and choose the combinations successively outside the finitely many minimal primes of positive dimension of the preceding system. The generated ideal there is primary to the maximal ideal after $c$ choices, by the height theorem. Affine Bézout thus gives $\deg C\le D^c\le D^{N-r}$. Write $\Delta=D^{N-r}$.

Intersect $C$ with $\dim C-r$ general affine hyperplanes. On the generic fibre of $\pi$ these give a nonempty zero-dimensional intersection, since a general complementary projective linear space meets its closure away from the hyperplane at infinity. The hyperplane coefficients can be chosen in $k$: the required open conditions over $k(y)$ give finitely many nonvanishing coefficient conditions over the infinite field $k$. A selected component $C'$ of the section is then $r$-dimensional and dominant, and $\deg C'\le\Delta$.

For each of the $N-r$ remaining coordinates $x_i$, the closure of the $(y,x_i)$-image of $C'$ in $\mathbb A^{r+1}$ is a hypersurface. Its irreducible equation $f_i(y,Z)$ has positive $Z$-degree. Its total degree is at most $\deg C'$, by the linear projection degree inequality: $r$ general affine hyperplanes cut the image in points in its actual image, and their pullbacks cut $C'$ in degree at least the number of those points and at most $\deg C'$. This holds in any characteristic, including for an inseparable projection. The $Z$-leading coefficient $b_i(y)$ has degree at most $\Delta-1$. For $b=\prod_i b_i$, all coordinates $x_i$ are integral over $k[y,1/b]$ on $C'$ by the resulting monic equations. Dominance makes the base ring inject into the coordinate ring. Lying-over supplies a point of $C'$ over every $y$ with $b(y)\ne0$. This proves the bound. The component and $b$ may be defined over $k$ alone.

On independent uniform nonzero coordinates $y\in(\mathbb F_p^\times)^r$, the polynomial zero bound gives $\Pr[b(y)=0]\le\deg b/(p-1)$. It applies with coefficients in $k$ by induction on the number of variables. If a dominating component exists, choose one ahead of the random draws. The same polynomial $b$ then applies to every draw, so the chance that $m$ independent fibres are all empty is at most
\[
   \left(\min\left\{1,\frac{(N-r)(D^{N-r}-1)}{p-1}\right\}\right)^m .
\]
This is the probability of the observed event under the hypothesis of dominance. A surface with a two-dimensional position image falls outside the tested hypothesis. A change of characteristic can also change the affine projection.

## Protocol

The three triples were drawn from the whole nonzero field independently and with replacement using operating-system randomness. They were written to an exclusive-create registration file before the full polynomial generation or any solver attempt. The runner regenerates $G,\Psi$ at the chosen fixed profile and prime, measures their global seven-coordinate total degrees, and specializes those same polynomials by direct evaluation. It keeps all four velocity coordinates free. In particular it applies no guard and performs no new cancellations after specializing the positions. One exact msolve leading-ideal computation with a 15-second cap is allowed for each triple. The protocol reports all three outcomes and uses the displayed bound only if all three are unit. [Registration](sample_dominance_draws.json), [registration transcript](sample_dominance_registration.txt), [runner](sample_dominance.py)

Reproduce the measurements using the recorded draws from the repository root. The global exporter requires the matching regenerated level-six residual table as in [the fibre notes](fibre_laurent.md).

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/sample_dominance.py measure
~~~
