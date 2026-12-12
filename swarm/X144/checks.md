# Checks on the resonant cable

From the repository root run

~~~sh
swarm/sw run X144 swarm/X144/cable.py 5
swarm/sw run X144 swarm/X144/identities.py
~~~

[First output](cable.txt) and [second output](identities.txt). These are **exact finite checks**, internally checked. The existence proof uses the estimates in the accompanying files. A truncated field by itself is not an exact example.

[cable.py](cable.py) implements [construction.md §2](construction.md) with the convention that step $j$ keeps the map through degree $j+2$. Table keys encode $\epsilon^d(y_1+i y_2)^a(y_1-i y_2)^b\exp(i n\tau/2)$ with no extra cutoff. Write the physical map as $R(\tau)\operatorname{diag}(1,i,i)X$. With the $i$ factor removed from time and second-label differentiation, the three physical columns are this frame times $iU,A,iB$. Thus the physical Jacobian is $\det(U,A,B)$ and dot products use $\operatorname{diag}(1,-1,-1)$ and the indicated factors of $i$. For the correction columns $v_{\rm phys}=i v$, $\eta_{\rm phys}=(e_1,i e_2)$. Up to order $j+2$ in that step one may replace the horizontal vectors by $X_i$ since $b=O(\epsilon)$. Both the projected logarithmic and original determinant and covector equations are checked after recomputing all columns. The digest uses the sorted coefficients of each of the three map components with the exact serialization in the script.

[identities.py](identities.py) uses arbitrary symbolic second derivatives of an immersion. Rotate a frame to put $X_\tau$ along the third direction, then check the first variations of all four scalar quantities (6) by direct differentiation. The radial check also aligns the first coordinate with $W$, and verifies (31) even with the extra $-\beta w_\tau$ term for varying $w$. In (31) $w_\tau=0$.

## Nonzero current coefficient by hand

The core current multiplier is $-105\epsilon^2+O(\epsilon^3)$. This also follows directly from the first shape correction. Write the map through degree two in the notation of construction.md,
\[
 X=e_R+\epsilon R(y+c,q)+\epsilon^2 R(u,p)+O(\epsilon^3).
\]
At the first solve $u$ is affine in $y$. Indeed the starting $\mu$ coefficient has no oscillation at order one, the starting $b$ coefficient there is linear in $y$, and the oscillatory part of $F$ at that order is affine. The polynomial Poisson and harmonic integration prescription gives an affine vector with zero mean and zero divergence. The strength equation at order one in $F$ requires the oscillatory part of
$u_1+p'+|d|^2/2-y_1^2/2$ to vanish on the circle. Thus with $A=d_1',B=d_2'$,
\[
 \nabla_y u=\begin{pmatrix}A&B\\ C&-A\end{pmatrix}.
\]
With $w_i=W_i/\epsilon$, the horizontal curl identity for $T b=0$ is
\[
 h(\partial_1 b_2-\partial_2 b_1)
            =(T w_1)\cdot w_2-(T w_2)\cdot w_1.
\]
This follows by expanding $W_i=X_i-\epsilon^2 b_i V$, or see identities.py. At the core, $h=1+O(\epsilon^2)$ and $w_i$ has leading transverse column $i$ of the frame. Its correction at order one in rotating coordinates is $(\partial_i u,-d_i)$. The order-one skew coefficient is $C'-B'-2d_2$. Since its mean is zero and the curl on the left is time independent to this order, $C=B+2c_2$.

To average the second coefficient use $2P[(T w_1)\cdot w_2]$ by periodicity. The order-two term of $T w_1$ paired with $-e_z$ averages to zero. By $V\cdot w_2=0$, the order-two azimuthal entry of $w_2$ at the core is $-u_2'-d\cdot\partial_2 u$. The product of order-one terms is
$(A'+d_1)B-A C'+(d_1'-A)d_2$. Together these give the second coefficient
\[
 2P[A'(B+C)+d_1'd_2]=-105 .
\]
For example $d_1=-(10/3)\sin(3\tau/2)$, $A=-5\cos(3\tau/2)$, and the $3/2$ sine coefficient of $B+C$ is $-10$. The fifth harmonics pair to zero in this average. As $e^{-\mu}=1+O(\epsilon)$ this is the leading coefficient of the physical multiplier as well. The iteration error of order five in the embedding with derivatives cannot affect this coefficient because the covector extraction divides by $\epsilon^2$.
