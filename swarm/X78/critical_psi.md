# Differentiated quartic consistency on the critical family

At a bounded-center generic prime of \(t=1/k=0\) with critical tangential scale \(E=tD\), the genuine level-six tensor condition excludes the diagonal residue \(g=d-c, U=V=1/8, Z=0\) at every lower profile. The argument uses only division by \(t\) after an exact polynomial identity. It applies to arbitrary ramification. On the two axial intersections \(g=d,-c\) its first divided equation requires \(x=-6d,-6c\), respectively.

## A single tensor row

Use the Frenet representative \(K=\bar K=1/\sqrt t\) with slope vectors \(A=\(1,x+bt\)\) and \(B=\(1,x-bt\)\), where the nonzero constant \(b\) is called \(\beta\) in the critical-face notes. In this section the residue integral \(g\) is distinct from the Bishop state variable. Directly from the three mixed quartic rows let
\[
 P_j=\frac{j!(4-j)!}{w_0 K^{4-j}\bar K^j}\,W^6_{j,4-j}\big|_{N=0},\qquad j=1,2,3.
\]
On a solution \(P_j=N(A^{4-j},B^j)\) for the constant symmetric quartic \(N\). Write \(\alpha_E=E(x+bt)/\(-2bt\)\) and \(\eta_E=E(x-bt)/\(-2bt\)\). Then
\[
 E P_2-2\alpha_E(P_3-P_2)-2\eta_E(P_2-P_1)=0.
\]
Indeed \(EA=\alpha_E(B-A)\) and \(EB=\eta_E(B-A)\). On \(V(G)\) the recovered lower profiles have zero arclength derivative, so taking raw derivatives with those profiles frozen gives this tensor equation. At each fixed-profile witness it agrees with the directly recovered middle-row derivative. [Audit](proj6_point.py)

Set \(S_j=-i t^6 W_{4j}\) for the three degree-four polarizations \(j=0,1,2\) at \(N=0\). The polarizations use \(S_0=T_1+T_2+T_3, S_1=2\(T_3-T_1\), S_2=-2T_2\), where \(T_j=-i t^6 W^6_{j,4-j}|_{N=0}\). With \(s=2\(c+d-x\)\), \(Et=t^2 s\). The exact slope equations give
\[
 b\alpha_E=(x^2-h_F)/2-bt(2c-x)+b^2t^2/2,\qquad
 b\eta_E=(x^2-h_F)/2+bt(2d-x)+b^2t^2/2.
\]
The resulting regular normalization of the tensor row is
\[
 \Sigma=-2b E S_2-3(x^2-h_F)S_1
       +bt\{s(6S_0+15S_2)-6(d-c)S_1\}-3b^2t^2S_1.
\]
It equals \(4b t^7\Psi/i\) for the raw \(Psi=W^6_{22}[1]\) on the recovered graph. There are no quartic-profile terms through transverse degree two in \(S_j\). The routine `psi_rows(model,depth)` computes the coefficients directly from the tensor contraction in the actual bounded variables \(c,d,x,U,V,Z\). It differentiates each rescaled Bishop jet by \(E-jts\pm2t(bt-c+d)\) and extracts the actual layers before evaluating a residue. The first three coefficients have 430, 1797 and 5523 monomials. The first vanishes on the entire \(g\)-family. [Generator](critical_psi.py), [layer transcript](critical_psi.txt)

## Exact lift above the level-five leading equations

Separate the two homogeneous terms at order zero by writing \(\Sigma=bL+\(x^2-h_F+b^2t^2\)M\), where
\[
 L=-2ES_2+t\{s(6S_0+15S_2)-6(d-c)S_1\},\qquad M=-3 S_1.
\]
Let the eleven normalized level-five-or-lower equations be \(A_i=p_i+tq_i+O(t^2)\), in the order \(H_{30},H_{31},H_{32},H_{33},W_{30},W_{31},H_{40},H_{41},H_{42},H_{43},H_{44}\) of the critical collector. Normalize position scale by \(r=d/c, z=cZ\). Their homogeneous weights are \(\(-2,0,0,0,-3,-3,-4,-4,-4,-4,-4\)\). Write \(p_i=c^{w_i}\bar p_i(r,U,V,z)\), with zero leading polynomials allowed. The weights of \(L_0,M_0\) are \(-6,-5\). The two polynomial identities are
\[
 (c^6 L_0,c^5 M_0)=(\bar p_1,\ldots,\bar p_{11})\,T,
 \qquad T\in\operatorname{Mat}_{11\times2}(\mathbb Q(r)[U,V,z]).
\]
Eight entries of \(T\) are nonzero. The stored entries are explicit polynomials, with denominators monomials in \(r\) times integers. Singular verifies both identities by multiplying out. The generating code separately reduces both targets to zero by a Gröbner basis of \(\(\bar p_i\)\). [Full lift matrix](critical_psi_multipliers.txt), [construction and product check](critical_psi_syz.py)

For a target of weight \(w\), subtract \(\sum_i c^{w-w_i}T_{ij}\(r,U,V,cZ\)A_i\) from the target. Its constant layer cancels identically in the actual bounded coordinates, so the first coefficient can be evaluated in the residue field after division by \(t\). This operation does not expand \(U,V,Z\) around their residue values. The valuation bounds needed are \(c,d,r\) units and \(U,V,Z,x\) bounded. Different choices of \(T\) change the necessary first defects by level-five syzygy defects.

## Diagonal and axial residues

On the diagonal take \(g=d-c, c=g/\(r-1\),d=rg/\(r-1\)\). The first defects of \(L,M\) are
\[
 L_1^*=\frac{3(r-1)^4(r^2-16r+12)}{8192g^4r^3},\qquad
 M_1^*=\frac{9(r-1)^3(25r^2+2r+58)}{1024g^3r^2}.
\]
The necessary equation \(bL_1^*+\(x^2-h_F\)M_1^*=0\), after multiplying by a unit, becomes
\[
 b(r-1)(r^2-16r+12)+24g(x^2-h_F)r(25r^2+2r+58)=0.
\]
In the residue \(Eg=Ex=0\) and \(Er=\(1-r\)/\(8c\)\ne0\). Therefore \(r\) is transcendental over the residue constants, in characteristic zero. The constant coefficient \(-12b\) is nonzero. This proves exclusion at level six. The independently derived level-five syzygies already exclude this same diagonal. [Direct reduction](critical_psi_syz.txt)

For \(g=d\), the necessary polynomial, up to a Laurent unit, is
\[
 (6g+x)[b(76r^3+246r^2+259r+87)
       +4g(x^2-h_F)(1176r^3+2956r^2+2271r+501)].
\]
The two cubics are linearly independent, \(r\) varies, and \(b\ne0\). Thus \(x=-6d\). For \(g=-c\) the corresponding polynomial has a factor \(x-6g\), and the other factor has constant term \(12b\) up to sign. Thus \(x=-6c\). These first-order implications agree with the level-five constraints at the axial crossings. [Axial transcript](critical_psi_axial.txt), [reflected transcript](critical_psi_reflected.txt)

To reproduce, run `critical_psi.py --depth 2`, and then `critical_psi_syz.py --branch diagonal`, `--branch axial` and `--branch reflected --identity` with the lane runner after regenerating the level-six export. The last command writes the characterized lift matrix.
