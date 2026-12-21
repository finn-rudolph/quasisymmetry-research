# An obstruction at infinity for force-free fields

**CLAIM. Proposition 8.** There is no constant-pressure filling as in the brief, even before selecting a torus, whose field agrees on an open set with a Cartesian polynomial field. More generally the same holds if the field has a single-valued real-analytic extension to all of $\mathbb R^3$ which near infinity has a convergent expansion
$$
     B(r\theta)=r^m \sum_{j\ge0} r^{-j} B_j(\theta),
     \qquad B_0\not\equiv0,\quad m\in\mathbb Z,
$$
analytic in $(1/r,\theta)$ after removing the leading power, on a neighborhood of $\{0\}\times S^2$. For instance this includes rational fields regular on all of real space with denominator of definite top homogeneous part. This is a global extension hypothesis. Singular angular directions at infinity need not obey it.

By analyticity the force-free and divergence equations hold everywhere. If $m\le-2$, integrate the divergence of $(B\otimes B-|B|^2 I/2)x$ in a ball of radius $R$. The integrand is $-|B|^2/2$ by the equilibrium equation and the boundary integral is $O(R^{3+2m})$. This is impossible.

For $m\ge-1$ write $B_0=f\theta+v$, $v$ tangent to the sphere. The leading field $r^m B_0(\theta)$ is solenoidal and force free. Splitting the divergence and the tangential acceleration gives
$$
      \operatorname{div}_{S^2}v=-(m+2)f,\qquad
      (m+1) f v+\nabla^{S^2}_v v
         =\tfrac12\nabla_{S^2}(f^2+|v|^2).
$$
In particular
$$
             f\big(v f-(m+1)|v|^2\big)=0 .
$$
If $f$ were identically zero the tangential equation would give zero surface curl of $v$ wherever nonzero, hence everywhere. It would also have zero divergence, impossible for a nonzero vector field on the sphere with both properties. Thus $f$ has zero mean and a nonempty positive region.

Suppose the curl of $B$ has first nonzero homogeneous term $r^{m-j-1} C_j(\theta)$. On $\{f>0\}$ one has $C_j=\Lambda B_0$ and $B\cdot\nabla((\nabla\times B)\cdot B/|B|^2)=0$ for large radii locally, by divergence and parallelism. Its leading equation gives
$$
                       v\Lambda=(j+1) f\Lambda .
$$
On every forward $v$-orbit from $f>0$, $v f=(m+1)|v|^2\ge0$. This orbit stays in a compact superlevel of positive $f$, where $\Lambda$ is bounded, so the last equation forces $\Lambda=0$. By analyticity on the sphere this contradicts the choice of $C_j$. Therefore the field has zero curl everywhere. It is the gradient of a single-valued function on all of space, impossible on a closed magnetic axis.

This elementary argument does not treat variable pressure. For arbitrary pressure a separate consequence of [Theorem H](motion.md) is that any nonzero affine current on an open set suffices for rotational rigidity in the pair question, since $[J,B]=0$. This includes all polynomial fields of degree at most two with nonzero current.
