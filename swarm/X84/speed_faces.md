# The speed-leading stationary conic for \(1<p<2\)

Here \(s=L\). Use \(a=cA/L,\ f=F/(VL),\ j=c^2Ve/L^2,\ w=P/L\), and the row names of [the angular calculation](outer_faces.md). Thus \(j\to0\). All formal expansions are in the completed local ring on the unit variables. At the exact pure-speed models \(a=j=0\), the two rates are
\[
 w=0,\qquad w=(1-f)/(16-s/V).
\]
Both solve every row exactly for all \(s,f\). At \(s=0\) the common zeros of the angular equations with \(a=j=0,l=1\) are precisely these two limits. The uncancelled basis has the factors \(w(f+16w-1)\) times \(-3f+48w-5\) and \(12w-1\); the common zero of the latter two is already on the affine root. [Exact angular basis](tie_angles.txt).

## Separated finite \(F/L\), on \(p=2\delta<2\)

Assume \(f\) is a unit. Then \(j=(4-o)a^2/f\) and \(a\to0\). At an axial point with \(f\ne1\), the linear columns in \((w,a)\) of \(W,B,B_2,Z_1\) and their derivatives have two-by-two minors generating \(((f-1)^2)\) in \(\mathbb Q[f]\). Since each exact row vanishes along the axial base \(w=a=0\) for all \(s,f\), every term has a factor in that pair. The least valuation gives the contradiction. This includes any zeros of the individual \(W\) pivot away from the intersection. [Linear minors](angular_rank.txt).

On the affine sheet suppose \(f(f-1)(3f+1)(4f-1)\ne0\) in residue. Then \(W\) has a simple rate root. Use its graph after the \(W_{31}\) solve. The first \(a\) coefficient of \(H\) is \(-4kf/3\) and its regular part has zero linear term identically in \(s,f\). Thus \(K_0=0\). The second \(a\) coefficient of \(H\) and the third of \(B,DW\) are printed in [the cubic calculation](l_cubic.txt). After clearing the guarded denominators, the gcd of their two resultants eliminating \(o\) is \(8(3f+1)^2(4f-1)\). This excludes the entire separated open set. Only \(f=1,-1/3,1/4\) are left by these calculations. [Exact resultant](l_checks.txt).

The lower powers in these Taylor tests vanish for arbitrary \(s\), which is needed when \(s\) decays more slowly than \(a\). In the complete unconstrained affine chart use \(U,V,L\) as coefficients, \(n=F-L(U+V)+16UV,\ z=e^2D^2c\) as normals and \(A,T\) as independent small variables. Continue \(D_eF\) by its polynomial formula and retain the regular part of \(H_{30}\). The two \(W\) rows eliminate \(n,z\). The first \(A\) coefficient of regular \(H_{30}\) is identically zero. Each of \(H_{41},H_{42},D_eW_{30},D_eW_{31},D_eH_{41},D_eH_{42}\) has zero coefficients at \(A,T,A^2\), before imposing the physical relation. The identities are polynomial after clearing the normal determinant. An effective derivative after the first \(W_{31}\) solve differs from its original derivative by a multiple of \(D_eW_{31}\). Changing back to \(f\) as an independent variable respects these vanishing orders. At a simple scaled root both descriptions are regular in their scaled variables by the weight estimates. [Unrestricted-speed certificate](affine_vanish.py), [referee rows](affine_vanish_review.txt), [lane rows](affine_vanish_lane.txt).

## Strictly speed-leading, \(f,a,j\to0\)

At both pure-speed roots the \(W\) pivot in \(w\) is a unit. On the axial graph \(DW\) has a linear term proportional to \(a-32j\) at \(s=f=0\). Its constant term vanishes identically in \(s,f\). Hence \(v(a)=v(j)\) and the angular residue of \(x=a/j=A/(cVT)\) must be 32. This valuation equality is \(m=p-1\).

On that line set \(a=jx,\ f=(4-o)jx^2\), including \(o=4\). The linear coefficients in \(j\) on the full axial \(W\) graph have a common zero
\[
 x_0(s)=32-(10c+4d)s/(cV).
\]
The exact underlying coefficients at \(F=0\) follow from the free-\(L\) calculation at \(A=TcVx\). Varying \(F\) with \(j\) adds no linear term because the base solves every row for all \(F\). In particular this common zero holds for both \(W\) derivatives and for \(B,DB,DB_2,Z_1\), also after eliminating \(W_{31}\). The division \(DW/j\) has unit \(x\) pivot \(1/256\) at \(s=j=0\). On its graph all remaining tests may therefore be divided by \(j^2\) uniformly. At \(s=j=0\) the first two give \(-32(24o-97)\) and \(-32(3o-2)/3\). They cannot both vanish. This closes the entire strictly speed-leading axial sheet, at every profile, also when \(o=4\). [Full first coefficients](axial_free.txt), [exact quadratic checks](l_checks.txt).

On the affine graph the rows \(B,DW\) belong to \((a^3,aj,j^2)\) before imposing the relation on \(f\), by the unrestricted-speed identities above. The normalized coefficients are regular near \(s=f=0\). With \(a=xj\) the degree-two terms at the origin are
\[
 B=\tfrac32(9x-256)j^2,\qquad DW=\tfrac14(9x-256)j^2.
\]
These two coefficients hold for all \(o\) after the physical substitution \(f=(4-o)x^2j\); the degree-two coefficients of \(aj,j^2\) at \(s=f=0\) follow by varying \(x\). For \(o\ne4\), \(f\to0\) implies \(2v(a)>v(j)\). If \(v(a)<v(j)\) the \(aj\) term of \(B\) leads. If \(v(a)>v(j)\) its \(j^2\) term leads. At \(o=4\) the further possibilities \(2v(a)\le v(j)\) are also excluded. With \(j=ya^2\) the cubic coefficients of \(B,DW\) are \(27(8y-5)/16\) and \(3(12y-7)/16\), including \(y=0\). The two forms have no common zero. Thus the strict-speed affine sheet is reduced to \(m=p-1,\ \overline{a/j}=256/9\). [Mixed coefficients](l_interior.txt).

For \(o=4\) the other possibilities with \(1<p<2\) have either the centre alone leading or \(a\) and \(l\) both units while \(j=0\). The unit ideal with \(a\) inverted excludes the latter face. Together with the preceding calculations this leaves only the indicated strict-speed affine sheet at \(o=4\). [Equal centre and speed weights](angular_gb_four_la.txt).

All coefficients and eliminants are exact. The local deductions are internally checked, pending review.

## The three exceptional ratios on \(p=2\delta<2\)

All three are also excluded. The divisions below use the simple \(W_{31}\) normal graph throughout. Denote by \(W\) the scaled effective \(W_{30}\), and put \(\phi=(1-f)/(16-s/V)\), the exact affine rate at \(a=0\).

* At \(f=-1/3\), put \(n=w-\phi\). The \(a\) derivative of \(W\) at fixed \(n,s,f\) is \(7/648\) in residue, so use \(a\) as the solved normal and \(n\) as the parameter. The solution has \(a=0\) at \(n=0\) for all \(s,f\). Hence \(n\ne0\) for the incident prime. On this graph \(B\) vanishes through \(n^2\) identically in \(s,f\). Indeed this holds where the ordinary \(W\) solve in \(w\) is regular, by the unrestricted-speed identities, and the Taylor coefficients extend across the exceptional ratio by the new unit pivot. At \(s=0\), the generic leading coefficient in \(n^3\) is \(B_3/w_1^3\), with \(w_1=-(f-1)/(2(3f+1))\) and \(B_3\) the third coefficient with parameter \(a\). Its removable limit at \(-1/3\) is \(8/7\), independently of the profile. [Exact reparametrization](exceptional_affine.txt).

* At \(f=1\) the two base solutions meet. For each exact scaled row \(R\) write \(R(s,w,0,f)=b_0 C_R(s,w,f)\), where \(b_0=w(16-s/V)(w-\phi)\). Both base roots hold identically, so this division is regular even at their intersection. For instance divide by \(w\), evaluate at \(w=\phi\), and use that \(\phi\) is not identically zero in the parameter ring. For the angular coefficients use the equivalent normalization \(b_0=w(f+16w-1)\) at \(s=0\). Set \(G_R=(C_W R-C_R W)/a\). Each \(G_R\) is regular by construction. Its radial constant term forces \(k=0\). At the intersection \(C_W=1/16\) and \(\partial_w G_B=-9/128\). Solve \(G_B=0\) for \(w\); at \(a=0\) this is the affine root, first for separated ratios and then by regularity. On the separated open set \(G_B\) on the \(W\) graph equals \(C_W B/a=O(a^2)\). The two graphs agree through degree one. Both \(H\) and the further \(G_R\) for \(R=DW,DB,DB_2\) consequently vanish through degree one on this new graph for all \(s,f\), by the unrestricted-speed identities. At \(s=0,f=1\) its quadratic coefficients include \(-7(8o-29)/768\) and \(-(3280o-10213)/18432\), which are incompatible. [Divided rows](meet_forms.txt), [regular graph and quadratic coefficients](meet_certificate.txt).

* At \(f=1/4\) the radial row has unit \(w\) pivot \(-7/192\). For a nonradial row \(R\) let \(\lambda_R=(\partial_w R)/(\partial_w W)\) at \(a=0,w=\phi\). These ratios extend across \(f=1/4\), including for nonzero \(s\). In the original two-column affine chart every relevant nonradial determinant with \(W_{31}\) is divisible by \(512UV-24L(U+V)+L^2\). This is the sole vanishing factor of the scaled normal determinant at this point, with simple \(f\) derivative. Effective derivatives after eliminating \(W_{31}\) are regular combinations of the original derivatives and rows there. [Exact common factor](normal_ratios_review.txt).

  Each \(R-\lambda_R W\) has zero constant and linear \(a\) coefficients on the radial graph. For the first coefficient, its \(w\) derivative is zero by construction and the affine first-order identities give zero on the generic \(W\) graph for every \(s,f\). The quadratic coefficients at \(f=1/4,s=0\) have gcd \(k\), so \(K_0=0\). With this restriction the regular radial graph agrees with the \(W\) graph to first order wherever the latter is simple. There \(R-\lambda_R W\) on the radial graph also has zero quadratic coefficient. Its difference from its value on the \(W\) graph starts in degree three since the first \(w\) derivative vanishes at the base. The zero identity extends to all \(s,f\) here. Therefore its cubic coefficients and the quadratic coefficient of \(W\) are necessary uniformly. The latter is \((10192o-39085)/6272\); the cubic of the \(B\) combination is \(-3(93520o-377093)/1568\). Their roots differ. [Exact radial graph and gcd](quarter.txt).

Consequently the finite nonzero \(F/L\) tie is exhausted for all profiles. The sole open supercritical location from the calculations above is \(1<p<2,\ m=p-1\), on the strict-speed affine sheet, with \(\overline{a/j}=256/9\).

## The equal-correction affine sheet

On \(m=p-1\) set \(x=a/j=A/(cVT)\) and \(r=L/(16V-L)\). This \(r\) tends to zero. Use \(f=(4-o)jx^2\); at \(o=4\) the physical radial term is retained separately. The two \(W\) solves determine \(w,z\). On that graph \(B/j^2\) has a simple root in \(x\), with residue \(256/9\). All its Taylor coefficients are regular in \(r,j\) because of the unrestricted affine vanishing, including the two first derivatives in \(A,T\). Denote that root by \(x_B\).

The sum \(H_{41}+H_{42}\) has weight at least five identically. After dividing out \(L^5 j^2\), its angular derivative in \(x\) is nonzero at \(256/9\); its leading quadratic form before removing \(j^2\) is proportional to \((9x-256)j^2\). To justify the extra division uniformly, the coefficients of \(j^0,j^1\) vanish for all \(L\) by the exact affine identities. The weight-five division, in turn, holds identically in the other scaled parameters. Let \(x_\Sigma\) be this root. Its first difference from \(x_B\) at \(j=0\) is \((17920/243)r\). This coefficient is computed with \(L\) arbitrary: use homogeneity in the auxiliary speed to set \(L=1\), so the moving rate is \(V_*=V/L=(1+r)/(16r)\). The exact \(T^2\) coefficient at \(A=TcV_*x\) is linear in \(x\) for each row. Solving it for \(H_{41}\) and for the sum, then expanding at \(r=0\), gives that difference. Rate corrections from varying \(F\) contribute nothing to this coefficient, because the first affine coefficients vanish for all rates. [Exact rate roots](speed_roots.txt), [weight-five combinations](extra_angular.py).

Put \(k=cK_0/(4-o)\) when \(o\ne4\), and interpret \(k(o-4)=-cK_0\) also at \(o=4\), directly from the Laurent term. The regular Taylor equations \(x_\Sigma-x_B=0\) and \(H/j=0\) on the solved graphs have the two first rows below in \((r,j)\):
\[
 \left(\frac{17920}{243},-\frac{65536}{19683}\,[73728k(o-4)-35840o+166985]\right),
 \quad
 \left(-16,\frac{2048}{2187}\,[32768k(o-4)-2304o+9513]\right).
\]
Here \(H\) has its angular normalization \(c^2H_{30}/(V L^3)\). On the pure affine curve the exact \(T\) coefficient of the regular radial row at speed one is \(-(1+r)^4/(16r(r^2+4r+1))\). Dividing by \(V_*^2\) gives the entry \(-16r+O(r^2)\). At \(o=4\) the omitted raw term contributes exactly \(-4cK_0 x^3j^2/3\) to \(H\); the same displayed rows result. [Angular coefficient calculations](speed_columns.txt), [radial coefficient before scaling](critical_graph_review.txt).

The nonzero first column forces \(v(r)\ge v(j)\). Its determinant then requires \(105472k(o-4)-110880o+521955=0\) in residue, so \(K_0=0\) by transcendence of \(c\) and \(o=1657/352\). Both second-column entries are then nonzero. Equality of valuations forces \(p=3/2,m=1/2\). Since \(r/j\to 1/(16c^2V^2)\) at this valuation, the only possible squared residue is \((cV)^2=-297/370688\). These are necessary conditions over the complex constants.

At the remaining point let \(t=q^2, E=q^3D, X=q x\). Use the referee's actual field with every other profile coefficient free. First \(W_{31}\) determines \(z\) with a unit pivot, and \(W_{30}\) determines \(P\) with pivot of order three on the affine root \(P=q/16+\cdots\). Next \(H_{41}\) determines \(X\) with pivot order six at \(X=(256/9)cV\). On this graph
\[
 [q^5]H_{30}=-V(370688c^2V^2+297)/297.
\]
The pivot in \(V\) has order five on each of its two simple unit roots. Adjoin a scalar \(\sigma\) with \(\sigma^2=-297/370688\) and solve the graph through \(q^2\) at \(V=\sigma/c\). The two signs are retained in the quotient ring. The row precisions used are eight for \(W_{30},W_{31},H_{41}\) and seven for \(H_{30}\); the orders after dividing by the respective pivots determine both unit normals through degree two. All lower coefficients of the field consistency tests vanish, and
\[
 [q^2](E X_{\rm graph}-(E X)_{\rm field})=-764060/294849,\qquad
 [q^2](E V_{\rm graph}-(E V)_{\rm field})=-796821/(8386816c).
\]
Either contradicts tangency. These coefficients have no remaining profile or square-root dependence. This closes the last stationary conic for \(1<p<2\). [Actual-field computation](speed_last.py), [full-profile transcript](speed_last_general.txt).

The same full-profile point and both scalar-root signs give identical \(q^2\) defects on the reflected referee rows and on the separate lane rows. [Reflected orientation](speed_last_reflected.txt), [lane raw rows](speed_last_lane.txt).
