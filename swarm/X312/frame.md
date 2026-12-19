# A common first disk metric and its two scalar tests

An object for 12, 13, 19, 22, 23 and 25. **X312, CLAIM with exact internal checks.** This repackages the differential identities of [X157](../X157/disk.md), [X151](../X151/level5.md), [X152](../X152/global.md) and [X162](../X162/disk.md). It suggests one target to replace part of the pole analysis. It gives the common *ending*, without yet proving the main estimates that would make it apply.

## A frame without a shear of the independent variables

Use $u,v$ for the original disk coordinates, $k>0$, $K=k^2$, $s$ for tilt. At the center take the two actual columns of the embedding and the unit tangent as a basis. In the oriented Frenet normal plane the first two columns are
$$
 E=\begin{pmatrix}1/k&0\\ks&k\end{pmatrix},\qquad M=E^\top E,\qquad \det M=1 .
$$
Let $J$ be the positive quarter turn. The linear part of the disk transport, per unit arclength, is $L=J\operatorname{diag}(h,b)$. The cases of interest are $(h,b)=(n,n)$ in 19, $(0,1)$ for V and $(1,0)$ for L in 12. The metric, connection and curl below work without a rank assumption. With $P=D\log k$, $X=-bs$, $p=P+X$, $Y=\tau-I+b/K$, $G=p^2+Y^2$, both Riccati equations read
$$
 Ds=-h-bs^2-2Y/K+b/K^2.
$$
The transverse gradient and strain at the axis have very simple forms,
$$
 C=(DE+\tau JE+EL)E^{-1}
  =\begin{pmatrix}-p&-I-Y\\I-Y&p\end{pmatrix},\quad
 S=(DM+L^\top M+ML)/2=E^\top\operatorname{sym}(C)E,
 \qquad -\det S=G .
$$
Here $I$ is the half curl. The rank-one disk uses magnetic velocity divided by strength squared, the regular disk a longitudinal multiple of the field. The factors are one at the center and their gradients change the tangent part only. In both cases $\exp(lL)^\top M\exp(lL)$ is the metric pulled along the transverse linearized flow. Its derivative has determinant $-4G$. Thus the troublesome sum of two squares in the polar algebraicity theorem is the squared speed, up to scale, of a determinant-one metric.

At degree $m$ the missing displacement is the second column times $fu^m$. It changes the unnormalized curl by
$$
 mK\left[(Df-2Xf)u^{m-1}-(m-1)b f u^{m-2}v\right].
$$
Indeed the normal velocity changes by $(E_2 Df+(DE_2+\tau JE_2)f)u^m-mbv E_2 f u^{m-1}$, where $E_2$ is the second column. In addition pair $CE(u,v)^\top$ with the derivative of the new displacement. The gradient of any next tangential displacement has zero curl. Inserting $v=z-su$ recovers 12. Inserting the physical coefficient $kf$ recovers 19. For curl coefficients $c_j$ before the insertion, use the same common scale on both. When $b\ne0$, the only compatibility involving the first two columns is
$$
          (m-1)b c_0+(D-2p)c_1=0 .
$$
This is obtained by eliminating $f$ using column one (counting from zero), and it holds unchanged when the curvature is varying. When $b=0$ the missing term is instead a primitive in $l$. The other columns are unaffected. This is the source of the real change of problem at the binormal kernel. At **earlier** levels a primitive or solved displacement must be put back into the embedding.

## A sufficient invariant target

Define
$$
 F=\operatorname{tr}(\operatorname{diag}(b,h)M)
   =b/K+K(bs^2+h),\qquad z=KX,\qquad a=F-2b/K .
$$
The weight matrix is the adjugate of the Hamiltonian Hessian. It is fixed by the linear flow on contravariant tensors. In V it picks out $M_{11}$, in L it picks out $M_{22}$, in the definite case it gives $n$ times the usual trace. The identities
$$
 \begin{aligned}
 DF/2&=a p+2XY,& a^2+4X^2&=F^2-4bh,\\
 Dz&=2zp+2bY+2bhK-bF,& z^2&=bFK-bhK^2-b^2
 \end{aligned}
$$
use only the tilt and curvature equations. Suppose on a real connected arc **$F,G$ are constant**. If $b=0,h=1$ this gives constant $K$, then constant $Y$ by continuity. If $F^2=4bh$ in the definite case then $s=0,K=1$ and Riccati gives constant torsion. For V, $F>0$ rules out that exception.

Otherwise $(p,Y)=t(2X,-a)$ for a continuous scalar $t$. As $t^2=G/(F^2-4bh)$, $t$ is constant. Put $r=2t-1$. Then
$$
        DK=2r z,\qquad Dz=r(bF-2bhK),\qquad \tau=I-tF+rb/K.
$$
No division by $DK$, $s$, or a signed component occurs. This includes $G=0$. Consequences follow immediately.

* In V, $D(KX)=rF$ is constant and $K=((KX)^2+1)/F$. Periodicity forces $r=0$, so $k,\tau$ are constant. The same equation on an open arc gives precisely the affine family checked in [transverse.md](transverse.md).
* In the definite case, on a moving arc put $F=2nA$ and $\omega=-rn\ne0$. Then $A>1$, $D^2 K=-4\omega^2(K-A)$, $(DK)^2=4\omega^2(2AK-K^2-1)$ and $s=P/\omega$. The torsion is $I+(1-n/\omega)A\omega-\omega/K$. To select the ratio $r$, one value of $P/X$ at any place with nonzero $X$ suffices. This argument works across all turns. Also $DM=\omega(JM-MJ)$, so the first ellipse is moving by a rigid rotation in the disk at a constant rate.

## Short application to 22

At the interface of [21](../../lean-pressure/statements/ParticularPlaces.md), on an algebraic moving arc, $G$ is regular everywhere and hence constant. For $F$ regularity at a finite unit is immediate. At a zero insert $X=Jn/K+O(1)$, $J^2=-1$ to cancel the sole pole. At a pole put $q=1/K$, $X\to Jn$, $P\to Jnr$ with $r=-1$ or $-1/2$. Suppose $X-Jn$ has leading order $\alpha\in(0,1)$ in $q$. Since $Dq=-2Pq$ and $Y$ is bounded, Riccati gives $-2Jnr\alpha=2Jn$, impossible for those orders. Thus $X-Jn=O(q)$ and $F$ is regular there too. Constant $F,G$ and the same pole then give the conics above at $n/\omega=1,2$. This uses the exact conclusions of 21 and avoids a further expansion for $K(p-X/2)$ and the limiting signs of its values. Smooth 22 also needs the density and constant-arc step in [X151 P](../X151/level5.md). At 30 only a moving analytic subarc is needed.

At the bounded ends of [25](clock.md) the analogous estimate on $F$ is already central to the proof there. For V at a pole with $X,P=O(1/k),Y$ bounded, $F,G$ are regular as well. A fast pole with $P$ linear in $k$ need not have bounded $G$. In V the meromorphic scalar $KXp+Y$ used in [X157](../X157/bounded.md) is then preferable. In these variables it is $(Dz+F)/2$. For the definite case fast and linear poles still have to be removed or handled by the periodic alternative. In L the energy from the second-degree identity is $G+F/4$, so constancy of just one linear combination does not supply the two tests.

## How to use this as a fresh-proof test

The geometries that survive P5 when $k$ moves all satisfy the constant $F,G$ target. A potentially cheaper way to obtain them would be a sign argument on a physical period for $DF$ and $DG$, or an estimate giving no poles for them directly on a compact algebraic orbit. An initial **negative** test is the particular moving P4 example in [21](../../lean-pressure/statements/ParticularPlaces.md), where $G$ is proportional to $K$ and $X$ grows like $k$. The nonplanar periodic P4 controls also caution against dropping the additional rows. Even constant $F,G$ do not force a circle in the definite case. The P5 conics and the tests of [conics.md](conics.md) are the next obstruction.

[frame.py](frame.py), [output](frame.txt) check the identities by differentiation at arbitrary $h,b,m$. The common frame is also tested in [the two-speed calculation](conic.py) and [a rank-one specialization](gram.py). Reproduce with

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/frame.py
~~~
