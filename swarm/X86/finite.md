# The finite-forcing half-wall

Let \(r=16U-1,\ h=16V-1,\ F_b=(1-rh)/16\). In the following graphs \(r,h\) denote the full rate coordinates, with residue specialization only after normal elimination. The physical substitution is \(n=F-F_b,\ T=(4-o)A^2/(F_b+n)\), with \(F_b\) a unit. The other normal is \(z=t^2D^2c\). We work on the generic position prime. The frozen-speed solver differentiates with its speed retained before setting \(L=1\). Its differentiated undivided rows are constraints since a change to the physical speed adds multiples of the undifferentiated constraints. [Taylor graph and raw finite-field substitution](affine_graph.py)

## The factor \(3hr-h-r-1=0\)

On this factor \(h=(r+1)/(3r-1)\). Use \(z\) as the small parameter and solve \(W_{30},W_{31}\) for \(n,A\). Their determinant there is
\[
 \frac{r(r-1)(r+1)(2r^2+11r-3)(7r^2+4r+1)}
 {131072\,c^3d^2(3r-1)^3}.
\]
The two graph functions vanish at \(z=0\) for arbitrary nearby rates. On the displayed open set \(z\) is nonzero on any solution since \(A\ne0\). Its linear coefficient in \(A(z)\) has zero residue. The coefficients of \(z,z^2\) in the nonradial rows vanish identically in the unrestricted rates on this graph. Indeed on the dense ordinary chart this follows by inverting the change of clock in X84's identities at \(1,A,T,A^2\), and the present determinant is a unit. Thus no correction to an individual rate enters the cubic residues. In \(H_{41},H_{42}\) these are respectively
\[
 \frac{48(r-1)^2}{cd(3r-1)^2(7r^2+4r+1)}
 \left(2c+(3r-1)d\right),\qquad
 \frac{48(r-1)^2}{cd(3r-1)^2(7r^2+4r+1)}
 \left(-2c+(3r-1)d\right).
\]
Their difference is a unit. This closes this open part for arbitrary \(K_0\), even for rates depending on the position constants. The excluded values of the determinant must be examined separately. The value \(r=1\) already has \(F_b=0\). [Cubic coefficients](first_cubic.txt) [Graph calculation](half_probe.py)
