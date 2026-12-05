# Direct level-six exporter with pressure

The exporter takes an axis differential ring with \(k=\kappa,k^{-1},\sigma,\tau,\nu,\nu^{-1}\) and the arclength derivation. Its output consists of the four terminal polynomials \(C_{52},C_{53},C_{54},Q_5\) in the orbit variable and the scalar profile constants. This is X28's order 5, with \(B_0=\eta=1,\ I_0=0\) and the arclength-independent particular beta branch. Lower equations can be tested with the same code. The class must satisfy the first-order Riccati identity. The exporter checks this identity and the compatibility of the derivation with the chart relations. [Implementation](boozer.py) · [Command-line entry point](export_rows.py)

From the repository root the following commands give the full rows, the zero-upper-constant offsets, and a term-count check on an ordinary Laurent chart.

~~~sh
swarm/sw run X87 swarm/X87/export_rows.py g0
swarm/sw run X87 swarm/X87/export_rows.py double --offset
swarm/sw run X87 swarm/X87/export_rows.py laurent --sizes
~~~

A custom Python chart file may be supplied in place of the built-in name. Its make_axis() function returns an AxisRing. Declare the orbit variables and any class parameters in the constructor. Assign the axis data and set the derivation on each moving generator. Unassigned generators are constants. For Laurent classes introduce an inverse and its monic relation. Finite extensions can use ordered monic reductions giving a unique normal form. The built-in ellipse uses \(w=k'\), \(w^2=\omega^2(2A-k^2-k^{-2})\); the example Laurent chart uses \(k=t,\ t'=t,\ \nu=1,\ \sigma=0\). These can represent a germ with a turning point without dividing by \(k'\). The finite free-jet ring general_variation() is intended for the upper-constant variation. It raises an error if a derivative beyond its supplied jets is requested. [Chart examples](export_rows.py) · [Laurent test](laurent.txt)

For a single class with fixed profile constants, initialize Geometry(r, Sources(r, constants)). The dictionary accepts integers, FLINT rationals, or ring elements constant under the derivation. Call first() and then level(m) successively for \(m=2,3,4,5\). Each call stores the new homogeneous shape and returns that order's terminal rows. In the polynomial names C32 means \(C_3\), the \(v^2\) coefficient at X28 order 3. The projected terminal polynomial at order 5, after eliminating the free binormal coefficient, is
\[
 Q_5 u^4/(4\nu)+ C_{52}u^2v^2+C_{53}uv^3+C_{54}v^4.
\]
At each order the recurrence forms the Frenet dot products in E1, E2 and E3 and the Cartesian determinant in E4. It solves E1 for the tangential homogeneous shape, E3 for the normal shape and E4 for the \(v\)-derivative of the binormal shape. The coefficient of \(u^{m-2}v\) in \(([E_2]_{m+1}-\partial_\theta[E_1]_{m+1}/(m+1))/q\) determines the remaining free binormal coefficient. The angular mean and zero-mean primitive of E5 give \(G_2,G_4,G_6\) and \(\beta_1,\ldots,\beta_4\). All polynomial divisions in projected rows and angular primitive identities are checked. The code extends X85's referee recurrence and imports no code from the M23 or X31 engines. [Referee recurrence](../X85/review/indep_rows.py) · [Source and geometry recurrence](boozer.py)

## Algebraic controls at individual places

Write any one terminal row on either control as \(f=p(k)+w q(k)\) with Laurent polynomials \(p,q\). Over the complex constants the extension has degree two for \(A>1,\omega\ne0\), because \(k^4-2Ak^2+1\) has four distinct roots. There are two unramified places over zero and two over infinity. At each of these places \(k\) or \(1/k\) is a local coordinate. Suppose every row has exponents at least \(L\) at zero and at most \(H\) at infinity. Both bounds hold on both sheets. Its norm
\[
 N(f)=p^2-\omega^2(2A-k^2-k^{-2})q^2
\]
is Laurent with exponents in \([2L,2H]\). If all coefficients from \(L\) through \(2H-L\) vanish at one zero, the conjugate has order at least \(L\), hence \(N(f)\) has order greater than \(2H\). This forces \(N(f)=0\) and \(f=0\). If the coefficients from \(2L-H\) through \(H\) vanish at one pole, the analogous upper-degree argument gives \(f=0\). These tests apply to each row separately and to complex choices of upper constants.

| Control | \(L,H\) before lower substitution | Powers of \(k\) at either zero | Powers of \(k\) at either pole |
|---|---|---|---|
| M23, \(\nu=\omega,\ F_4=D_4=0\) | \(-16,8\) | \(-16\) through \(32\) | \(-40\) through \(8\) |
| X31's physical point, \(\nu=2\omega\) | \(-20,6\) | \(-20\) through \(32\) | \(-46\) through \(6\) |

Thus each of the four places on each qualifying curve passes through level 5 and fails at level 6 within the indicated finite window for every choice of upper constants. For M23 the direct lower output reduces to \(F_4,D_4\), and the entire direct upper output agrees with the generators to which X31 applied its rational Bézout proof. Repeating the final lift and multiplication in Singular gives exactly 1. For X31's point the four symbolic profile-free coefficients agree with the saved polynomials and their intervals exclude zero. The member \(A=1\) is outside this norm argument. A separate helical germ with \(k=\tau=\nu=1,\ \sigma=0,\ I_2=2,\ \mathrm{pp}=1\) passes all ten rows and the undivided degree-six equations. [Control program](controls.py) · [M23 output](g0.txt) · [X31 point output](double.txt) · [Helix output](helix.txt) · [X31's rational exclusion](../X31/fifth_theorem.md)
