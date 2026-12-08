# The near-axis hierarchy, levels 2 to 5, from the PDE (M145)

Checker: `hierarchy_check.py` (18 s, 0.1 GB), transcript `hierarchy_check.txt`; negative controls in
`hierarchy_check_neg.txt`. Each line of the checker starts with the number of the equation below that it checks;
(1), (2), (5)–(9), (14) are hand only.
Evidence: internally checked (CLAIM) until a referee reads it.

**Theorem (H).** Let $\chi$ be harmonic near an arc $\Gamma$ which is an integral curve of $B=\nabla\chi$ with $|B|=1$
on $\Gamma$, and let $h,w$ be (formal) power series at $(1,0)$ satisfying (D) below with $w(1,0)\ne0$. Assume
$K\bar K\ne0$ on the arc (automatic for real data with $W\ne0$, by (11)). Bars may be complexified (below). For
$n=2,\dots,5$, level $n$ holds along the arc if and only if
- $h(1,0)=0$ and (L2) holds, with $w(1,0)=w_0:=2i(K\bar g-\bar Kg)$ (constant under (L2)), and
- for $3\le j\le n$ the multipole $c_j$ equals $c_j^*$, the unique solution of the pure parts of $(W-w(F,G))_{j-2}$,
  and with them every row of levels $3,\dots,n$ vanishes: C3 (level 3); `L4_W11`, `L4_H03..H30` (level 4);
  `L5_W12`, `L5_W21`, `L5_H04..H40` (level 5), the polynomials of `swarm/X64/lane/polys/C3.txt` and
  `swarm/X73/brief/res_L45.json`, read as in §6.

**Theorem (H′), genuine rows.** (H) holds with "every row of levels $3,\dots,n$ vanishes" replaced by "the
genuine rows of levels $3,\dots,n$ vanish": C3 (level 3); $W_{11}$, $H_{03}$ (level 4); $W_{12}$, $W_{21}$, $H_{22}$
(level 5). The other rows follow by (16), an identity checked exactly on the files.

A QS germ (`statements/N_closed_axis.md`, items 1–3) satisfies every level, and (D) holds for it (§1). (H) is stated
for any harmonic $\chi$ because (T) and the composition apply it to data not yet known to come from a germ.

## 1. The germ, the profile relation, the transport identity

Let $B=\nabla\chi$ be a QS germ. On $\Gamma$: $F=|B|^2=1$; $\Gamma$ is a field line of a unit field, so
$B\cdot\nabla=d/ds$ there and $G=H=0$. Hence **$h(1,0)=0$**, and $w(1,0)=W|_\Gamma=:w_0\neq0$. By definition
$$B(\chi)=F,\qquad B(F)=G,\qquad B(G)=H=h(F,G),\qquad dF\wedge dG\wedge d\chi=W\,d\mathrm{vol}. \tag{1}$$
Since $W\ne0$, $(\chi,F,G)$ are local coordinates near each point of $\Gamma$ ($\chi$ may be multivalued; everything
here is local). There $B=F\partial_\chi+G\partial_F+h\partial_G$ and $d\mathrm{vol}=w^{-1}d\chi\,dF\,dG$, so
$0=\operatorname{div}B=w\,[\partial_\chi(F/w)+\partial_F(G/w)+\partial_G(h/w)]$, with $\partial_\chi(F/w)=0$. This is
the profile relation (D):
$$h_G=G\,L_F+h\,L_G,\qquad L:=\log(w/w_0),\quad w=w_0e^{L}. \tag{2}$$
(D) holds on the image of a neighbourhood of $\Gamma$ under $(F,G)$. That image contains a neighbourhood of $(1,0)$:
on each normal disc $(F,G)$ is a local diffeomorphism at the axis, because $W|_\Gamma=[F_1,G_1]\ne0$ (§2). So (D)
holds for all Taylor coefficients at $(1,0)$. For real $w$, $L=\log|w|-\log|w_0|$, so the derivatives of $L$ are
the statement's $\omega_F,\omega_G,\ell_{\cdot\cdot}$; the third ones are named $m_{FFF},m_{FFG},m_{FGG},m_{GGG}$.
*Remark.* The pair $(1),(\mathrm D)$ is all that is used of the germ. For (H) we take $h(F,0)$ and $L$ as free
data and define the $G$-dependence of $h$ by (D).

**Taylor coefficients.** Write $f=F-1$, $h=\sum h_{ab}f^aG^b/(a!b!)$, $L=\sum L_{ab}f^aG^b/(a!b!)$, $h_{00}=L_{00}=0$.
Applying $\partial_f^a\partial_G^b$ to (D) at $0$:
$$h_{a,b+1}=b\,L_{a+1,b-1}+\sum_{a'\le a,\ b'\le b}\tbinom a{a'}\tbinom b{b'}h_{a'b'}L_{a-a',\,b-b'+1}. \tag{3}$$
So the order-$(d+1)$ coefficients with a $G$ are fixed by $h_{k0}$ ($k\le d$) and $L$ up to order $d$. By hand,
through order 3: $h_G=0$, $h_{FG}=h_F\omega_G$, $h_{GG}=\omega_F$, $h_{FFG}=h_{FF}\omega_G+2h_F\ell_{FG}$,
$h_{FGG}=\ell_{FF}+h_F\omega_G^2+h_F\ell_{GG}$, $h_{GGG}=2\ell_{FG}+\omega_F\omega_G$ (M126 §5). Order 4 (checker (3)):
$h_{FFFG}=3h_Fm_{FFG}+3h_{FF}\ell_{FG}+h_{FFF}\omega_G$;
$h_{FFGG}=m_{FFF}+2h_Fm_{FGG}+4h_F\omega_G\ell_{FG}+h_{FF}(\omega_G^2+\ell_{GG})$;
$h_{FGGG}=2m_{FFG}+h_Fm_{GGG}+h_F\omega_G^3+3h_F\omega_G\ell_{GG}+\omega_F\ell_{FG}+\omega_G\ell_{FF}$;
$h_{GGGG}=3m_{FGG}+2\omega_G\ell_{FG}+3\omega_F\ell_{GG}+\omega_F\omega_G^2$.
The free constants through level 5 are thus $h_F,h_{FF},h_{FFF},h_{FFFF}$ and $L$ through order 3.

**Level $n$** (the statement's definition). Put $R:=H-h(F,G)$ and $S:=W-w(F,G)$, with $h,w$ expanded at $(1,0)$,
and let $f_m$ be the part of $f(\gamma(s)+\xi)$ homogeneous of degree $m$ in $\xi$. Level $n$ is $R_m=0$ for
$m\le n-1$ and $S_m=0$ for $m\le n-2$, identically in $s$.

**Transport identity** (X60 (7), X73 compatibility lemma). With $\{f,g\}:=\det(\nabla f,\nabla g,B)$ and
$h_G,w_G$ evaluated at $(F,G)$:
$$B\cdot\nabla S=h_G\,S+\{F,R\}-w_G\,R. \tag{4}$$
*Proof.* By (1) and Cartan, $\mathcal L_B(dF\wedge dG\wedge d\chi)=dG\wedge dG\wedge d\chi+dF\wedge dH\wedge d\chi+
dF\wedge dG\wedge dF=dF\wedge dH\wedge d\chi$. The left side is $\mathcal L_B(W\,d\mathrm{vol})=(B\cdot\nabla W)\,d\mathrm{vol}$
since $\operatorname{div}B=0$. With $dH=h_FdF+h_GdG+dR$ the right side is $(h_GW+\{F,R\})\,d\mathrm{vol}$. Also
$B\cdot\nabla w(F,G)=w_FG+w_G(h+R)=h_Gw+w_GR$ by (D). Subtract. $\square$
(4) uses only $\Delta\chi=0$ and (D), not QS. It is an identity of formal series in the fibre variables, valid at
fibre degree $m$ once Laplace is solved through degree $m$. Checker (4) confirms it on the engine's own series at
degrees 0–3; this tests (3), (7), (8) jointly (the `laplace` and `hFFGG` controls break it).

## 2. The tube

Take a positively oriented parallel (Bishop) frame $(T,e_1,e_2)$: $e_j'=-\kappa_jT$, $T'=k=\kappa_1e_1+\kappa_2e_2$.
Put $x=\gamma(s)+\xi_1e_1+\xi_2e_2$, the statement's $\gamma(s)+\xi$, and $Z=\xi_1+i\xi_2$; a normal vector $v$ is
written $v_1+iv_2$. Then $dx=(1-P)\,T\,ds+e_1d\xi_1+e_2d\xi_2$ with $P=\langle k,\xi\rangle=(K\bar Z+\bar KZ)/2$, $K=\kappa_1+i\kappa_2$:
$$\text{metric } a^2ds^2+|d\xi|^2,\qquad a=1-P,\qquad d\mathrm{vol}=a\,ds\,d\xi_1d\xi_2 . \tag{5}$$
Let $d_v$ be the fibre gradient, $\Delta_v$ the fibre Laplacian, $[f,g]=\omega(d_vf,d_vg)=f_{\xi_1}g_{\xi_2}-f_{\xi_2}g_{\xi_1}$
($\omega(a,b)=\det(a,b,T)$), and $\dot f=\partial_sf$ at fixed $Z$: horizontal differentiation with $\xi$ parallel,
since the $e_j$ are parallel. From (5), with $d_va=-k$:
$$\nabla f\cdot\nabla g=\frac{\dot f\dot g}{a^2}+\langle d_vf,d_vg\rangle,\quad
a\Delta f=\Big(\frac{\dot f}a\Big)^{\!\cdot}+a\Delta_vf-\langle k,d_vf\rangle,\quad
a\det(\nabla f,\nabla g,\nabla\chi)=\dot f[g,\chi]+\dot g[\chi,f]+\dot\chi[f,g], \tag{6}$$
the last because $df\wedge dg\wedge d\chi=\frac{\partial(f,g,\chi)}{\partial(s,\xi_1,\xi_2)}ds\,d\xi_1d\xi_2$, expanded
along the $s$-column. In $Z$: $\langle d_vf,d_vg\rangle=2(f_Zg_{\bar Z}+f_{\bar Z}g_Z)$,
$[f,g]=2i(f_{\bar Z}g_Z-f_Zg_{\bar Z})$, $\Delta_v=4\partial_Z\partial_{\bar Z}$.

**Dictionary to the statement.** $k\leftrightarrow K$. The Hessian of $\chi$ on $N$ is $\partial_{\xi_i}\partial_{\xi_j}\chi$ at
$\xi=0$ (the Christoffel symbols with two normal indices vanish in (5)). So $q_2=\langle M\xi,\xi\rangle/2=(Q\bar Z^2+\bar QZ^2)/2$, i.e. $Mv\leftrightarrow2Q\bar v$.
$D=\nabla+M$ is $v\mapsto v'+2Q\bar v$, so $g:=Dk\leftrightarrow K'+2\bar KQ$. The statement's $\mathcal D$ is
$\mathcal Df=\dot f+\langle M\xi,d_vf\rangle=\dot f+2(\bar QZ\partial_{\bar Z}+Q\bar Z\partial_Z)f$; both sides are
derivations and agree on $\langle p,\xi\rangle$.

**Jets.** Since $\nabla\chi=T$ on $\Gamma$, $\chi=s+\sum_{n\ge2}q_n$ ($q_n$ homogeneous of degree $n$ in $Z,\bar Z$; $q_1=0$).
By (6), with $\chi_s=1+\sum\dot q_n$:
$$F=\Big(\frac{\chi_s}a\Big)^2+|d_v\chi|^2,\qquad B\cdot\nabla f=\frac{\chi_s}{a^2}\dot f+\langle d_v\chi,d_vf\rangle,\qquad
W=\{F,G\},\quad a\{f,g\}=\chi_s[f,g]+\dot f[g,\chi]+\dot g[\chi,f]. \tag{7}$$
**Laplace** (6) at fibre degree $m$, with $(\chi_s/a)_m=\sum_{i+j=m}P^i\dot q_j$ ($\dot q_0:=1$, $\dot q_1:=0$):
$$\Delta_vq_{m+2}=P\,\Delta_vq_{m+1}+\langle k,d_vq_{m+1}\rangle-\partial_s(\chi_s/a)_m . \tag{8}$$
The right side involves $q_j$, $j\le m+1$, only. $\Delta_v$ maps $Z\bar Z\cdot(\text{degree }n-2)$ bijectively onto degree
$n-2$ ($Z^{p+1}\bar Z^{q+1}\mapsto4(p+1)(q+1)Z^p\bar Z^q$), with kernel $Z^n,\bar Z^n$ on degree $n$. So
$q_n=P_n+\tfrac12(c_n\bar Z^n+\bar c_nZ^n)$ with $P_n$ determined by $q_2,\dots,q_{n-1}$ and divisible by $Z\bar Z$
(M126 Lemma 4.1). At $m=0$: $P_2=0$, $c_2=Q$. At $m=1,2$ this is X60 (3). Sizes: $P_3,P_4,P_5$ have 4, 32, 356 terms.

**Degree decomposition.** Put $\alpha_j=(\chi_s/a^2)_j$ ($\alpha_0=1$, $\alpha_1=2P$, $\alpha_2=3P^2+\dot q_2$). Then
$$(B\cdot\nabla f)_m=\mathcal Df_m+\sum_{j\ge1}L_jf_{m-j},\qquad L_jf=\alpha_j\dot f+\langle d_vq_{j+2},d_vf\rangle \tag{9}$$
($L_1,L_2$ are X60's). So $G_m=\sum_j(\alpha_j\dot F_{m-j}+\langle d_vq_{j+2},d_vF_{m-j}\rangle)$, $H_m$ likewise from $G$,
and $W_m$ from (7). X60 (4), (5) are the cases $m\le3$, $m\le2$.

## 3. Bookkeeping, level 2, the multipoles

**Lemma B (where $q_j$ enters).** $F_m$ contains $q_j$ only for $j\le m$. $G_m$ and $H_m$ contain $q_j$ only for $j\le m+1$; $W_m$ only for $j\le m+2$. More precisely:
$q_{m+1}$ enters $G_m$ only through $\langle d_vq_{m+1},d_vF_1\rangle$, and $H_m$ only through
$\mathcal D\langle d_vq_{m+1},d_vF_1\rangle+\langle d_vq_{m+1},d_vG_1\rangle$; $q_{m+2}$ enters $W_m$ only through
$[F_1,\langle d_vq_{m+2},d_vF_1\rangle]$, without derivative. $h(F,G)_m$ contains $q_j$ only for $j\le m$, and
$w(F,G)_m$ only for $j\le m+1$. **(10)**
*Proof.* Count degrees in (7), (9): $(\chi_s/a)_m$ has $\dot q_j$, $j\le m$; $|d_v\chi|^2_m=\sum_{i+j=m+2}\langle d_vq_i,d_vq_j\rangle$
with $i,j\ge2$. In $G_m$, $F_0=1$ is constant, so $\langle d_vq_{j+2},d_vF_{m-j}\rangle$ needs $m-j\ge1$; $j=m-1$ is the
only term with $q_{m+1}$. The same for $H_m$ ($G_0=0$). A bracket of parts of degrees $i,j$ has degree $i+j-2$, and
$\dot F,\dot G$ have no constant term. So in $W_m$ the only $G_{m+1}$ is in $[F_1,G_{m+1}]$, and $\dot F[G,\chi]$,
$\dot G[\chi,F]$ reach $q_j$ for $j\le m$ only. In $h(F,G)_m$ the only term with $G_m$ is $h_{01}G_m=0$ by (3); in
$w(F,G)_m$ it is $w_0\omega_GG_m$. $\square$ Checker (10) confirms the first entries of the free multipole $X_n$.

**Level 2** (M126 Theorem 3(a)). $F_0=1$, $G_0=H_0=0$, and by (7), (9): $F_1=2P$, $G_1=\mathcal DF_1=2\langle Dk,\xi\rangle=g\bar Z+\bar gZ$,
$H_1=\mathcal DG_1=2\langle Dg,\xi\rangle$, $h(F,G)_1=h_FF_1$ ($h_G=0$), $W_0=[F_1,G_1]=2i(K\bar g-\bar Kg)$. So
level 2 ($R_0=R_1=S_0=0$) is $h(1,0)=0$ and
$$K'=g-2\bar KQ,\qquad g'=h_FK-2\bar gQ,\qquad 2i(K\bar g-\bar Kg)=w(1,0)=w_0 . \tag{11}$$
The first equation defines $g$. Under the first two, $(K\bar g-\bar Kg)'=0$ identically (checker (11)). For real
data $w_0=4\,\mathrm{Im}(\bar Kg)\ne0$ forces $K\bar K=\kappa^2>0$. In the rows, $w_0$ is the polynomial $2i(K\bar g-\bar Kg)$.

**Lemma M (multipoles; M126 Lemma 4.2 in tube form).** For harmonic $q=\tfrac12(c\bar Z^n+\bar cZ^n)$,
$\langle d_vq,d_vF_1\rangle=n(\bar Kc\bar Z^{n-1}+K\bar cZ^{n-1})$, and $[F_1,f]=2i(K\partial_Z-\bar K\partial_{\bar Z})f$, so
$$[F_1,\langle d_vq,d_vF_1\rangle]=2in(n-1)\big(K^2\bar c\,Z^{n-2}-\bar K^2c\,\bar Z^{n-2}\big). \tag{12}$$
By (10), $S_{n-2}$ contains $c_n$ only here: its $\bar Z^{n-2}$ coefficient is $-2in(n-1)\bar K^2c_n+(\text{terms in }c_{<n})$,
its $Z^{n-2}$ coefficient is the $\sigma$-image, and its mixed coefficients and $w(F,G)_{n-2}$ contain no $c_n$.
Checker (12): pivots $-12i\bar K^2,-24i\bar K^2,-40i\bar K^2$; $c_3^*,c_4^*,c_5^*$ have 14, 159, 1148 terms.

## 4. Proof of (H)

Let $\mathcal R=\mathbb Q(i)[K^{\pm1},\bar K^{\pm1},g,\bar g,Q_j,\bar Q_j,\text{constants}]$, with bars independent and
derivation $D$ given by (11), its $\sigma$-image and $Q_j'=Q_{j+1}$; $\sigma$ swaps bars and maps $i\mapsto-i$. "Complexified" means
that every identity below holds as an identity of formal series in $Z,\bar Z$ over $\mathcal R$ (or
$\mathcal R[c_j^{(i)}]$). An arc gives the evaluation $\mathcal R\to\{\text{functions of }s\}$, $Q_j\mapsto Q^{(j)}$. This is
a differential homomorphism exactly when (11) holds; real data are the case $\bar K=\overline K$, etc. The rows are,
for $a+b=m$:
$$H_{ab}=[Z^a\bar Z^b]\,R_m\ (m=3,4),\qquad W_{ab}=[Z^a\bar Z^b]\,S_m\ (m=2,3),\qquad
\mathrm{C3}=K\bar K\,[Z\bar Z]\,R_2 , \tag{13}$$
taken after $c_j\mapsto c_j^*$ and $c_j^{(i)}\mapsto D^ic_j^*$. Here $[\cdot]$ is the monomial coefficient, without factorials.

*Proof.* Level $n$ = level $n-1$ and $S_{n-2}=0$ and $R_{n-1}=0$. Level 2 is (11). Assume level $n-1$, so (11) holds
and $c_j=c_j^*$ for $j<n$ on the arc. By (10), (12) the pure coefficients of $S_{n-2}$ are $-2in(n-1)\bar K^2(c_n-c_n^*)$
and its $\sigma$-image. They vanish iff $c_n=c_n^*$ ($K\bar K\ne0$). Then also $c_n'=Dc_n^*$, since the identity holds on
the whole arc and (11) makes the evaluation differential. With these substitutions, the remaining coefficients of
$S_{n-2}$ and all of $R_{n-1}$ are the polynomials (13). Checker (13): these equal the files, difference exactly 0,
for C3 and all twelve rows ($n\le5$); $W_{03}=W_{30}=0$ after $c_5^*$; $R,S$ and the files are $\sigma$-symmetric
($W_{21}=\sigma W_{12}$, $H_{4-a,a}=\sigma H_{a,4-a}$, …). $\square$

## 5. Genuine rows

**Lemma L (leading part of (4)).** If level $m+1$ holds on the arc, the degree-$m$ part of (4) is
$$\mathcal DS_m=[F_1,R_{m+1}] . \tag{14}$$
In general, degree $m$ of (4) is $\mathcal DS_m-[F_1,R_{m+1}]=\Lambda_m$. Here $\Lambda_m$ is linear in $R_k,\dot R_k$
($k\le m$) and $S_k,\dot S_k$ ($k\le m-1$), with coefficients built from $q_{\le m+1}$ and the constants.
*Proof.* By (9), $(B\cdot\nabla S)_m=\mathcal DS_m+\sum_{j\ge1}L_jS_{m-j}$. $(h_GS)_m$ only has $S_{k<m}$, since
$h_G(1,0)=0$, and $(w_GR)_m$ only has $R_{k\le m}$. In $a\{F,R\}$ (7), $[F_i,R_k]$ has degree $i+k-2$, so $R_{m+1}$
occurs only in $[F_1,R_{m+1}]$. $\dot F[R,\chi]$ and $\dot R[\chi,F]$ reach $R_k$ for $k\le m-1$ only. $\square$

**Lemma K (kernel).** If $K\bar K\ne0$ and $f$ is homogeneous of degree $d$, then $[F_1,f]=0$ iff $f=\lambda F_1^d$.
*Proof.* In the variables $F_1=K\bar Z+\bar KZ$, $Y=K\bar Z-\bar KZ$ (Jacobian $2K\bar K$), $K\partial_Z-\bar K\partial_{\bar Z}=-2K\bar K\,\partial_Y$. $\square$

Hence, once $S_m\equiv0$ along the arc, $R_{m+1}=\lambda F_1^{m+1}$, and one coefficient decides it. **(15)**
- $m=1$: $S_1=0$ is $c_3=c_3^*$, so $R_2=\frac{\mathrm{C3}}{2K^2\bar K^2}F_1^2=\mathrm{C3}\big(\tfrac{Z^2}{2K^2}+\tfrac{Z\bar Z}{K\bar K}+\tfrac{\bar Z^2}{2\bar K^2}\big)$. This holds identically in $\mathcal R$ (checker (15)).
- $m=2$: $S_2=W_{11}Z\bar Z$ after $c_4^*$. If $W_{11}\equiv0$ and level 3 holds, then $R_3=(H_{03}/K^3)F_1^3$.
- $m=3$: $S_3=W_{21}Z^2\bar Z+W_{12}Z\bar Z^2$ after $c_5^*$. If $W_{12}\equiv W_{21}\equiv0$ and level 4 holds, then $R_4=\frac{H_{22}}{6K^2\bar K^2}F_1^4$.

This proves (H′) from (H) and (14). The new real conditions are 1, 2, 3 at levels 3, 4, 5 (real data: $W_{11}$, C3,
$H_{22}$ and $\lambda$ real; $W_{21}=\overline{W_{12}}$). This is M126's count $n-2$.

**The relations (16), explicitly.** $[F_1,R]=2i(K\partial_Z-\bar K\partial_{\bar Z})R$ and
$\mathcal DS=S'+2(\bar QZ\partial_{\bar Z}+Q\bar Z\partial_Z)S$. Coefficientwise, $\mathcal DS_m-[F_1,R_{m+1}]=\Lambda_m$ reads:
$$\begin{aligned}
&m=2:& 2QW_{11}-2i(KH_{12}-3\bar KH_{03})&=\Lambda_{02}, & W_{11}'-4i(KH_{21}-\bar KH_{12})&=\Lambda_{11},\\
&m=3:& 2QW_{12}-2i(KH_{13}-4\bar KH_{04})&=\Lambda_{03}, & W_{12}'+4QW_{21}-2i(2KH_{22}-3\bar KH_{13})&=\Lambda_{12},
\end{aligned}\tag{16}$$
together with their $\sigma$-images ($\Lambda_{20},\Lambda_{30},\Lambda_{21}$). Here
$\Lambda_2=[F_2,R_2]-w_0\omega_GR_2$ is a multiple of C3 alone (12 terms; checker (16)). $\Lambda_3$ (282 terms) is linear in C3, C3$'$,
$W_{11}$, $W_{11}'$, $H_{30},\dots,H_{03}$. Solving (16) (with $\Lambda_{20}$ for $H_{30}$), modulo C3:
$$H_{12}=3\tfrac{\bar K}KH_{03}-\tfrac iKQW_{11},\qquad H_{21}=\tfrac{\bar K}KH_{12}-\tfrac i{4K}W_{11}',\qquad
H_{30}=\tfrac1{3K}\big(\bar KH_{21}-i\bar QW_{11}\big),$$
so $R_3=(H_{03}/K^3)F_1^3$ modulo C3, $W_{11}$, $W_{11}'$. Modulo the rows of level $\le4$ and C3$'$, $W_{11}'$:
$$H_{13}=\tfrac1{3\bar K}\big(2KH_{22}+\tfrac i2(W_{12}'+4QW_{21})\big),\qquad
H_{04}=\tfrac1{4\bar K}\big(KH_{13}+iQW_{12}\big),$$
and $\sigma$ gives $H_{31},H_{40}$. The first relation is M126 Prop. 7.1 ($e_{12}=3\frac{\bar K}Ke_{03}$ modulo
$\mathcal C_3,\mathcal C_3',\mathcal C_3'',w_{11},w_{11}'$); here only C3 and $w_{11}$ are needed.
**Checker (16)** first computes (4) at degrees 1, 2, 3 with symbols for the rows and their first derivatives. It
asserts that the result is linear in the rows and that the top-row coefficients are exactly the hand coefficients
above. Then it substitutes the file rows (derivatives by $D$) and finds (4) **exactly zero on the files** at each
degree. The negative control `row` (one monomial added to $H_{13}$) breaks it.

**Corollary (the eight rows of (T)).** Let $S$ be an irreducible $D$-invariant subvariety of the chart of
X88 §1, where the field $X$ is solved from C3 $=W_{11}=0$. Then the eight rows $6H_{03},W_{12},W_{21},H_{04},H_{13},H_{22},H_{31},H_{40}$
vanish in $\mathbb C(S)$ iff $H_{03},W_{12},W_{21},H_{22}$ do. *Proof.* Evaluation on the state space of M126
Prop. 7.1 (where $X$ is a vector field) is a differential homomorphism $\mathcal R\to\mathbb C(S)$ killing C3,
$W_{11}$ and their derivatives. On X88's section $K=1$ use the charged derivative: (16) is homogeneous in the frame
weight. $D$-invariance gives $W_{12}'=W_{21}'=0$ in $\mathbb C(S)$. Then
(16) for $m=2$ gives $[F_1,R_3]=0$, so $R_3=(H_{03}/K^3)F_1^3=0$; and (16) for $m=3$ gives $[F_1,R_4]=0$, so
$R_4=\frac{H_{22}}{6K^2\bar K^2}F_1^4=0$ (Lemma K over $\mathbb C(S)$). $\square$

**Lemma H″ ((16) at degree 3 on the files, explicitly; added at round 18's merge from M160 `result.md` §2, M160
REVIEW verdict 2, ACCEPTED, exact).** In the Laurent ring of X88's chart, all constants symbolic, let
$R_0,\dots,R_7$ be the eight rows $6H_{03},W_{12}/i,W_{21}/i,H_{04},H_{13},H_{22},H_{31},H_{40}$ and
$R_1'=DR_1+(a-2c)R_1$, $R_2'=DR_2-(a-2c)R_2$ the charged derivatives. Modulo $R_0$ (division in $\eta$; the $\eta^2$
coefficient $-16cdt^2$ of $R_0$ is a unit):
$$\begin{aligned}
E_3&:=R_3-\tfrac{t^2}6R_5=-\tfrac{t^2}{24}R_1'-tc\big(\tfrac{t^2}6R_2+\tfrac t4R_1\big), &
E_4&:=R_4-\tfrac{2t}3R_5=-\tfrac t6R_1'-\tfrac23t^2cR_2,\\
E_6&:=R_6-\tfrac2{3t}R_5=\tfrac16R_2'+\tfrac{2d}{3t}R_1, &
E_7&:=R_7-\tfrac1{6t^2}R_5=\tfrac{E_6}{4t}+\tfrac d{4t}R_2 .
\end{aligned}$$
The coefficients are Lemma K's $\binom4jK^{4-j}\bar K^j/(6K^2\bar K^2)$ at $K=1$, $\bar K=1/t$. The $h_{FFFF}$
coefficient of $R_j$ is $-c_j/(4t^2)$ ($c_3,\dots,c_7=t^2/6,2t/3,1,2/(3t),1/(6t^2)$), so each $E_j$ is free of
$h_{FFFF}$. The membership is pointwise: $H_{04},H_{13},H_{31},H_{40}$ equal $c_jH_{22}$ plus explicit combinations
of $R_0,R_1,R_1',R_2,R_2'$, which settles M145 REVIEW Errors 2 for the order-0 H rows (their derivatives follow by
differentiating). On an irreducible $D$-invariant $S$ with $6H_{03},W_{12},W_{21}$ in $I(S)$ the eight rows hold
with $h_{FFFF}$ replaced by $\Xi_5=h_{FFFF}+4t^2R_5$; every eight-row certificate stays valid after the substitution
$R_j=c_jR_5+\mathrm{RHS}_j+q_jR_0$ (the $\eta$-quotients $q_j$ are not stored). Checks: `swarm/M160/dom/h2_membership.sing`
(Singular, M148's chart rows) and `swarm/M160/review/h2_indep.py` (python-flint, X88's `raw.py` rows, own
$\eta$-division, failing control). Graph: [1ca70906].

**The smallest certified input.** For a formal proof of (T) it suffices to certify, from the PDE, the five
$\sigma$-classes C3, $W_{11}$, $H_{03}$, $W_{12}$, $H_{22}$: 35, 126, 363, 990, 2281 terms, 3795 in all. The thirteen
rows have 15 182 terms. Add the hand Lemmas L, K and $\sigma$. C3 and $W_{11}$ give the field $X$, and $H_{03}$ gives
$\Xi_4$ (X88 §1, `raw.py`, `crosscheck.txt`; X88 REVIEW verdict 7, exact; not restated here). **They need no
quintupole (17).** By (10) and (12), $c_5$ enters only the pure part of $S_3$ and, through
$\mathcal D\langle d_vq_5,d_vF_1\rangle+\langle d_vq_5,d_vG_1\rangle$ (pure in $Z,\bar Z$, then one step of $\mathcal D$),
only $H_{04},H_{13},H_{31},H_{40}$; and $h(F,G)_4$ has no $q_5$. Checker (17) builds $W_{12},W_{21},H_{22}$ with $c_5$ left free and finds them free of it and equal to the files. A formalizer
therefore needs $q_2,q_3,q_4$ ($c_3^*,c_4^*$: 14 and 159 terms) and $P_5$ (356 terms), but not $c_5^*$ (1148 terms).

## 6. What is hand, what is machine; conventions

**Hand:** (1), (2), (3) through order 3, (4), (5)–(9), Lemma B (10), level 2 (11), Lemma M (12), the induction of
§4, Lemmas L (14) and K, (15), the corollary.
**Machine** (exact identities over $\mathbb Q(i)$, Laurent in $K,\bar K$; `hierarchy_check.py`):
- (3) order 4: four coefficients of at most 6 terms.
- (10) the first entries of $X_n$.
- (12) three pivots; $P_n$, $c_n^*$ as above.
- (11) $D w_0=0$.
- (13) C3 and the twelve rows: 35; 126, 363, 331, 331, 363; 990, 990, 2417, 2269, 2281, 2269, 2417 terms. The
  fields have $F,G,H,W$ = 1521, 4470, 12 639, 2742 terms through degree 4 (3 for $W$).
- (16) the two identities on the files, with $\Lambda$ = 12 and 282 terms; the solved forms (sympy).
- (17) no quintupole in the genuine rows.
- (4) at degrees 0–3 on the engine (a consistency test, not used in the proof).

The engine imports no code, row or multipole of M126, X64 or X73. It reads the two files only after building
everything, and prints their sha256. Controls (`hierarchy_check_neg.txt`): `hFFGG` changes exactly the five
$L5\_H$ rows and breaks (4) at degree 3 and (17). `laplace` breaks (4) from degree 1, (15), C3, every row, (16) at
degree 3 and (17). `area` breaks (4) from degree 2, every row of levels 4–5, (16) at degree 3 and (17). `row`
breaks (13), the $\sigma$-symmetry and (16) at degree 3.

**Conventions** (match these against the statement):
- $s$ is arclength along $B$, and $(T,e_1,e_2)$ is a positively oriented parallel frame.
- $Z=\xi_1+i\xi_2$; a normal vector is $v_1+iv_2$; $K\leftrightarrow k$, $g\leftrightarrow Dk$, $Mv\leftrightarrow2Q\bar v$.
- The harmonic part of $q_n$ is $\tfrac12(c_n\bar Z^n+\bar c_nZ^n)$; $Q=c_2$, $C=c_3$, $O=c_4$.
- Rows are monomial coefficients as in (13), after $c_j\mapsto c_j^*$, $K',g'$ by (11), $Q^{(j)}=Q_j$, and $w_0=2i(K\bar g-\bar Kg)$.
  `L4_Hab`, `L5_Hab`: $Z^a\bar Z^b$ in $R_3$, $R_4$ (so $H_{03}=e_{03}$ is the $\bar Z^3$ coefficient). `L4_W11`: $Z\bar Z$ in $S_2$. `L5_W12`, `L5_W21`: $Z\bar Z^2$, $Z^2\bar Z$ in $S_3$.
- File variables: `K0`$=K$, `Kb0`$=\bar K$, **`u0`$=1/K$, `ub0`$=1/\bar K$** (Laurent; reduce by $Ku=\bar K\bar u=1$),
  `g0`, `gb0`, `Qj`$=Q^{(j)}$, `Qbj`, `I`$=i$.
- File constants: `hF`, `hFF`, `hFFF`, `hFFFF` are $\partial_F^kh(1,0)$. `omF`, `omG`, `lFF`, `lFG`, `lGG`, `mFFF`, …, `mGGG`
  are the derivatives of $L=\log(w/w_0)$, equal to those of $\log|w|$. All other derivatives of $h$ come from (3).
- Signs: $W=\det(\nabla F,\nabla G,B)$ and $[f,g]=\det(d_vf,d_vg,T)$ are the statement's orientation.
  $w_0=4\,\mathrm{Im}(\bar Kg)$ for real data. $h(1,0)=0$.
