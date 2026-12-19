# Can two of the last three P5 equations suffice on a closed axis?

**X312 • CLAIM, internally checked.** A test for [the cost map](math_cost_map.md) in companions 19, 23, 25 and 28. Here the last three equations of P5 are $Q_4,C_{42},C_{43}$ with the [exact normalization of 19](../../lean-pressure/statements/PressureRows.md). Write P4 for $Q_2=C_{32}=Q_3=0$. All conclusions concern the necessary disk system.

* **Negative.** Take any real matrix of size two by three, fixed independently of the data. There are P4 data with an embedded noncircular axis, nonzero quadratic transport and positive pressure slope for which the matrix kills the triple of rows identically. The triple itself is nonzero. One can take arbitrarily many intrinsic repeats, even if the clock must make an integer number of turns. In particular **any one** of the last three rows can be the sole failed equation of P5.
* **Positive.** After restricting to either full-speed family of [X164](../X164/controls.md#the-two-tests-on-one-conic), one differential projection suffices to decide existence of a P5 completion of the lower data. Two pointwise combinations with coefficients depending on $n$ can also do it. There is a specific exceptional family of kernels for the pointwise test.
* [Embedded examples with negative slope](nearrows.md) also exist for each choice of a single failed equation. The first result is stronger than using spatial closure only on P4. It does not show that an individual row is needed when other coefficients from P6, or the whole filling, are retained. The second does not classify the axis before the full-speed reduction. In particular a P6 calculation that needs the **actual** fourth shape must recover the correct quartic coefficients before using it.

## 1. Six adjustable constants

Use $A>1,\ X=n^2,\ n>0,\ r=I_2/n,\ \Delta^2=A^2-1$. Write
$$
 K=k^2=A+\Delta\cos(2nl),\qquad b=K\sigma=-\Delta\sin(2nl),
 \qquad \tau=rn-n/K,\qquad \partial=D/n .
$$
Thus $\partial K=2b,\ \partial b=2(A-K)$. The real P4 solve in [the scalar recurrence](scalar.md) and [X164](../X164/controls.md) gives
$$
 V_*=n(1-2Ar^2 X)/4,\qquad
 \mathrm{pp}=X[(A^2-1)r^2 X+2r-A/2].
$$
Use family $i=0$ with shear $j_2=V_*$ and no transport, or family $i=1$ with $j_2=0$ and quadratic pair $V_*(b,K-A)$, $V_*\ne0$. All other pairs are zero. Take the standard lower profiles of those families. Normalize
$$
             (q,c,d)=5(Q_4/n^2,C_{42}/n,C_{43}/n).
$$
Use the [two scalar polynomials $F,D_i$](../M185/brief/branches.py#L32) with $x=X$. The six pivots in [shortrows.py](shortrows.py) give the following convenient choice for the remaining five quartic strength coefficients and $\mathrm{pp2}$,
$$
 q=\frac{(2AKXr^2-5K+4Xr^2)F}{2A K^2},\qquad
 c=\frac{D_i}{3A},\qquad d=0.                                     \tag{1}
$$
This is checked with the full third shape, even when it has a pole at complex $K=0$. No division by $F,D_i,r$ occurs. The basis $1,K,b$ and the negative powers of $K$ are independent on an open moving arc by $b^2=2AK-K^2-1$ with distinct roots.

Changing these six constants adds only linear combinations of $1,K,b$ to each row. Write subscripts $0,K,b$ for their coefficients. The responses of $(q_0,q_K,c_0,c_K,d_b)$ to $B_{04},B_{22},B_{40},\mathrm{pp2}$ and of $(q_b,c_b,d_0,d_K)$ to $B_{13},B_{31}$ are respectively
$$
 E=\begin{pmatrix}
 0&12A&-48A&-6A-6/X\\
 0&-18&12&-6\\
 -24A&16A&0&2A-2/X\\
 12&-14&24&2\\
 8&-16/3&0&-2/3
 \end{pmatrix},
 \qquad
 O=\begin{pmatrix}
 12&-18\\12&-18\\10A&0\\-7&3
 \end{pmatrix} .                                                \tag{2}
$$
All cross entries vanish. The first four rows of $E$ have determinant $-69120A/X$. Thus this block has just one compatibility,
$$
            \ell=-q_0/(12A)+c_0/(4A)-c_K/6+d_b=D_i/(12A^2).          \tag{3}
$$
In the other block $q_b=c_b$, and if this common coefficient vanishes, $d_0+d_K K$ can be any multiple of $2A-K$. These computations are [checked directly](shortrows.txt) using the [metric curl](curl.py), which [agrees before the pivots](compare.txt) with the embedding calculation.

## 2. Which projections work?

To test completion, suppose first that the triple must be proportional to a **fixed direction in the normalized coordinates** $(L,M,N)$. A nonzero $F$ makes at least one of the two pole terms of $q$ nonzero. It cannot be canceled by the regular rows if $(M,N)\ne(0,0)$. Take $F=0$ for the moment.

* If $L\ne4M$, target the triple $s(2A-K)(L,M,N)$. The odd block in (2) permits this. Its even compatibility is $s(4M-L)/6$. Choose $s$ by (3). When $D_i\ne0$ this gives a nonzero triple in the prescribed direction.
* If $L=4M\ne0$ and $N=0$, target $s(L,M,0)$. The compatibility is $s(3M-L)/(12A)\ne0$ per nonzero $s$, so again choose $s$ by (3). If $L=M=0$ use just $d_b=D_i/(12A^2)$.
* If **$L=4M\ne0$ and $N\ne0$**, first $F=0$ is forced. By $q_b=c_b$, the proportionality function has no $b$ term. Since $N\ne0$ the odd block forces this function proportional to $2A-K$. Its compatibility is zero, forcing $D_i=0$. Conversely (1) now solves all three. For example $q=4c,\ c=d$ suffices for existence of a completion on either family.

There is also a first derivative test. Fix $s=\sqrt2$ or $-\sqrt2$ and require just
$$
     \mathcal L_s=q-3c-3s d+\frac1s\partial c-3\partial d=0 .        \tag{4}
$$
The pole of $q$ forces $F=0$. Extract $[1]+s A[b]$ in the basis $1,K,b$. This functional on $\mathcal L_s$ kills every column in (2) and equals $-12A\ell$ on (1). Thus $D_i=0$. For a rational alternative use $q-3c+\tfrac12\partial^2 c-6\partial d$, with just its constant coefficient after the pole. Both derivative identities hold for arbitrary changes of the six constants. Neither determines the constants from its vanishing.

## 3. Giving the negative test an embedded axis

Use **family 1**. The first polynomial is
$$
 F=(A^2-1)(12Ar^4X^2+4Ar^2X^2-8r^3X^2+8r^2X-2X)-3A+8r .
$$
Write $A=\sqrt{1+\epsilon^2}$ and use $\Delta=\epsilon$. Solve $F=0$ analytically near $\epsilon=0$ for $r=r(\epsilon,X)$, since $r(0,X)=3/8$ and $F_r=8$ there. At zero put $a=r-1=-5/8$ and $W=\sqrt{a^2+1/X}$. Choose either $j=1$ or $2$ and $W=2j$.

| $j$ | $X$ | $D_1$ | $V_*/n$ | $\mathrm{pp}$ |
|---|---:|---:|---:|---:|
| 1 | $64/231$ | $-34795/5929$ | $71/308$ | $16/231$ |
| 2 | $64/999$ | $-164089/36963$ | $109/444$ | $16/999$ |

The nonzero conditions persist. We give a short variant of [X165's helix construction](../X165/helix.md#2-make-the-normal-lines-coplanar). In $\theta=nl$ use the unit tangent $T$ and the principal normal $N_f$, and put $Y=\int_0^{\pi/2}T\,d\theta$. Solve
$$
             Z=Y\cdot\big(N_f(0)\times N_f(\pi/2)\big)=0 .
$$
On the limiting helix the frame rotates at speed $W$ about a fixed unit vector $u$ with $u\cdot T=a/W$ and $u\cdot N_f=0$. Thus $Z=(\pi/2)(a/W)\sin(\pi W/2)$ at $\epsilon=0$. Its $X$ derivative there is nonzero because $r(0,X)$ is constant. Analytic dependence of the Frenet system and the implicit function theorem give $X(\epsilon)$.

At every small $\epsilon>0$ the [one-cell Fourier argument](jacobi.md#no-one-cell-frame-return-including-exceptional-ratios) excludes parallel normals. This gives the nonvanishing needed for closure without a first or second variation of the coplanarity equation. The lines meet and their acute angle tends to zero through positive values. For every sufficiently large integer $m$ it therefore equals $\pi/m$ somewhere on the arc, with parameters tending to the reference point. The product of half-turns gives both position and frame return after $m$ cells. The length is $m\pi/n$ and $w=m/2$ in [18](../../lean-pressure/statements/RadialTransport.md). Use even $m$ for an integral clock. All disk coefficients are periodic on this circuit.

Here is the embeddedness check. In the $\theta$ scale each cell has length $\pi$ and endpoint displacement of magnitude $d\to\pi|a|/W>0$. The endpoints form a regular $m$-gon about the meeting axis. Endpoints with cyclic gap $k\le m/2$ have distance $d\sin(k\pi/m)/\sin(\pi/m)\ge 2dk/\pi$. Coincident points must thus lie in cells with bounded cyclic gap. Shift and, if necessary, interchange the times so that both are in a fixed bounded time interval starting at cell zero. There $u\cdot T$ tends uniformly to the nonzero constant $a/W$, excluding coincidence.

Finally let $(l,m_*,n_*)$ be a nonzero vector in the kernel of the **original** fixed two-row matrix. Its normalized direction is $(l/n,m_*,n_*)$. If $l,m_*$ both vanish the pure $d$ choice suffices. Otherwise $l/n=4m_*$ can hold at at most one positive $n$. Choose the reference $j$ avoiding that value. It stays avoided on the corresponding small arc. Section 2 now supplies the nonzero residual with the original projections zero. All profiles are real and the axis geometry and pair are unchanged. This works even if the matrix has rank less than two.

The same no-parallel argument also shortens [X165 §3](../X165/helix.md) itself. The first-pair branch there has $\omega=-n/2,\ \alpha/n=r-3A/2$, the second has $\omega=n,\ \alpha/n=r$, so both fall under the lemma immediately after solving coplanarity. No conclusion in the argument uses a rational angle for a full P5 axis.

Reproduce with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/shortrows.py`. [Output](shortrows.txt). The helix limiting computation uses $A=1$ only for analytic continuation. The coefficient interpretation is always on a moving conic.

