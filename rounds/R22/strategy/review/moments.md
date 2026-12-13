# Q5 check of the moments, independent of the Jacobi calculation

The notation is that of S6 B, with primes along the arclength field $T$. This calculation works exactly on the zero-speed interval. For the core calculation let $O_j$ denote smooth functions vanishing through transverse degree $j-1$ in a tube, and take all equalities below through the calculation of $\Delta\xi$ modulo $O_2$. Assume
$\xi=Tf,\ \nabla p,\ T\lambda=O_3$, which holds in D for the rank-zero primitive. A derivative along $T$ preserves every $O_j$ since $T$ is tangent to the axis. There is no such assumption on derivatives across field lines.

## Moving frame and holonomy

For displacement $aN+dL$ from the reference curve at arclength $l$, the Euclidean coordinate columns are $N,L,(1-ka)T+\tau(aL-dN)$. The last two terms in the third column matter. In this frame

$$
 \nabla_T T=\nabla f-\xi T+\nabla p/F=kN,
 \quad \operatorname{div}T=-\xi,\quad T\cdot\operatorname{curl}T=\lambda.
$$

The transverse rows and columns of $DT$ are

$$
 M=\begin{pmatrix}-x&-\tau\\\lambda-\tau&x\end{pmatrix}.
$$

Indeed differentiate $Tf$ in the transverse directions, using the symmetry of the Hessian of $f$ and $\nabla_T(kN)=-k^2T+k'N+k\tau L$. The two errors in the top row are $N\xi/k-\xi$ and $L\xi/k$ up to $O_3$, consistent with 875–881. The other row follows by trace and antisymmetry. Subtracting the coordinate shift from $M$ gives the normal linearized equations

$$
 a'=-xa,\qquad d'=(\lambda-2\tau)a+xd.
$$

Thus $ka$ is constant and $(d/k)'=-2(ka)y/b$, with $y=\tau-\lambda/2$ and $b=k^2$. For the interval, $K=AY$ and $\mathcal L_K\alpha=dA$ imply $A$ constant by integration over a period, so the normal return of $Y$, and hence the Poincaré return, is the identity. The scalar change of speed has no effect on this transverse return. This proves the zero integral with its sign. On the core, preservation of a definite quadratic by the unipotent triangular return suffices. So does equality of the linearized $Y$ and $K/A$ along a full primitive core orbit, as follows from $d\Psi=O_3$.

## First moment by the Cartesian Laplacian

Write $m=M_{11}, n=M_{12}, j=M_{21}, h=M_{22}$, and $q=\langle\nabla_L N,L\rangle$. Commuting Euclidean derivatives of $T$ using $[N,T]=kT+mN+(j-\tau)L$ and $[L,T]=(n+\tau)N+hL$ gives

$$
 Nk=m'-j\tau+k^2+m^2+(j-\tau)n=b-x'+x^2+3\tau^2-2\lambda\tau,
\qquad
 kq=h'+n\tau+(n+\tau)j+h^2=x'+x^2-\tau^2,
$$

$$
 Lk=n'-h\tau+(n+\tau)m+hn=-\tau'-2x\tau .

$$
Consequently the $TN,NN,NL,LL$ entries of $\nabla^2 f$ are $kx,Nk,Lk,kq$. Taking the divergence of $\nabla_T T$ gives
$$

 \Delta f=\operatorname{tr}((DT)^2)+T\operatorname{div}T+O_2
          =2x^2+2\tau^2-2\lambda\tau+O_2 .

$$
The pressure contribution $\operatorname{div}(\nabla p/F)$ is $O_2$, including after one $T$ derivative. For $V=kL$, use
$\operatorname{curl}T=\lambda T+V=\lambda T+T\times\nabla f+O_3$ and $\Delta T=\nabla\operatorname{div}T-\operatorname{curl}\operatorname{curl}T$. Contracting with $\nabla f$ gives
$$

 (\Delta T)\cdot\nabla f=-V\lambda+2bx.

$$
In detail, the current gradient gives $-(\nabla\lambda\times T)\cdot kN$, the $\lambda\operatorname{curl}T$ term is orthogonal, and the contraction of $\operatorname{curl}(T\times\nabla f)$ is $k^2m-k^2x=-2bx$. The remaining Cartesian product rule term is
$$

 2 DT:\nabla^2 f=2(bx-xNk+xkq+(\lambda-2\tau)Lk)=4xx'+4yy'.

$$
Combining the three terms in $\Delta(Tf)$ gives
$$

 \boxed{\Delta\xi=T\Delta f+2DT:\nabla^2 f+(\Delta T)\cdot\nabla f
           =4 E'-V\lambda+O_2}.

$$
This verifies the correction at first transverse order without computing a Jacobi bracket or setting the parallel current constant across the tube. In the exact case every error displayed here is zero. For $O_5$ input the same argument has $O_4$ errors.

## Second moment

From the frame, $[T,V]=O_2$, $V\log k=Lk$, $\nabla_V N=k\tau T+kqL$ and $\nabla_V T=k'L-k\tau N$, modulo $O_2$. Differentiating $\langle\nabla_T N,L\rangle$ along $V$ yields
$V\tau=(kq)'+k^2x=(x'+x^2-\tau^2+b/2)'$ at the required order. Because $T\lambda=O_3$, $T(V\lambda)=O_2$ and $T(V^2\lambda)=O_1$. On the reference orbit $\Delta\xi=0$, hence periodicity gives $V\lambda=E'=0$. With $D=V+\lambda T$, on the orbit
$$

 D\log k=-2xy-y',\quad Dx=(-2xy-y')',\quad
 Dy=(x'+x^2-y^2+b/2)'.

$$
Substitution in $2xDx+2yDy+(b/2)D\log k$ gives $DE=S'$ for S6's $S$. For example, if one retains $E'$ and $V\lambda$, the residual $DE-S'$ is $4yE'-yV\lambda$. Applying $D$ to the first moment **before** restricting to the axis gives
$$

 4S''=V^2\lambda+V\Delta\xi .

$$
Here $[D,T]=0$ on the orbit and the $T$ derivatives of $\Delta\xi$ and $V\lambda$ vanish there. This also checks against the vacuum convention [c6388bb6], since $S_{\rm S6}=-2 S_{\rm X140}$ for $\lambda=0$ and $\xi=G/(2 F^{3/2})$.

## Third jets

With $F_0=1$ one has $\xi_3=-(k/A_0)\partial_d Q_4^*$ directly from $AG=-(B\times\nabla F)\Psi$. Since $\xi=O_3$, the transverse Cartesian second derivatives are the only contributions at degree one in $\Delta\xi$. Thus
$$

 V\Delta\xi=-\frac{k^2}{A_0}\partial_d^2(\partial_a^2+\partial_d^2)Q_4^*.
$$
In $u=ka,\ v=d/k-s_c u$, the operators are $k\partial_d=\partial_v,\ \partial_a=k(\partial_u-s_c\partial_v)$. **ORCH correction, 13 Dec, from X156's brief writer.** For the displayed quartic, $\partial_u^2\partial_v^2 Q_4^*=24c_4$, $\partial_u\partial_v^3 Q_4^*=24d_4$ and $\partial_v^4 Q_4^*=24e_4$. This gives $-24D_4^*/A_0$. The original review used half this coefficient. For a definite label with a simple zero, $Q_4^*=w_\psi(0)(u^2+v^2)^2/8$, so $24D_4^*=w_\psi(0)((1+3\sigma^2)k^2+3/k^2)$. The term $V^2\lambda$ is constant on the orbit. Integrating around it gives the mean subtraction, without any assumed smooth current profile in the degenerate-label case.
