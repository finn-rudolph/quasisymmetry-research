# 41. Rigidity of an angular filling

**Exact source.** [9bf982ee, statement](../../knowledge/graph/9bf982ee.md),
[public result 41](../../rounds/R24/formalization/companions.md#public-results),
[overview, pp. 1–2](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex).

> Even if the phases are supplied separately, the axis is a circle and a single rotation group about a fixed line preserves B and every given torus.

See [X162, proof](../../swarm/X162/proof.md) and [review, links 1–13](../../swarm/X162/REVIEW.md#verdicts)
for the angular hypothesis and [X164, audit](../../swarm/X164/audit.md) and
[review, filling scope](../../swarm/X164/REVIEW.md#verdicts) for constant pressure.
The [public contract, items 1–7](../../rounds/R24/formalization/README.md#contract-for-english-and-lean)
fixes the conventions below.

**Theorem.** In every angular filling, the given magnetic axis is a circle.
Every rotation about the line through its center normal to its plane preserves
the domain, the vector field and each of the given tori.

## Angular fillings

Use oriented Euclidean three-space with the standard inner product and
$e_1\times e_2=e_3$ in the standard basis. An angular filling consists of
$U,\Gamma,B,p,s,I$ with the following properties.

**Solid and equilibrium.** The open set $U$ is the image of a smooth embedding
of $S^1\times D^2$, where $D^2$ is the open unit disk. Equivalently, there is a
smooth map on $\mathbb R\times D^2$ onto $U$ with invertible differential
everywhere. Two inputs have the same image exactly when their disk coordinates
agree and their first coordinates differ by an integer multiple of $2\pi$.
The embedding need not parametrize the magnetic axis or the flux surfaces in any
particular way. On all of $U$ the vector field $B$ and real pressure $p$ are
smooth and satisfy
$$
 B\ne0,\qquad \operatorname{div}B=0,\qquad
 J=\operatorname{curl}B,\qquad J\times B=\nabla p.
$$

**Axis and regular levels.** The set $\Gamma\subset U$ is the image of an
embedded closed field line. In magnetic time this means a regular $C^1$ curve
$\gamma:\mathbb R\to U$ of period $L>0$, injective on $[0,L)$, with
$\gamma'(u)=B(\gamma(u))$ for every $u$. On $V=U\setminus\Gamma$ the smooth
real function $s$ has image a nonempty open interval $I$, possibly unbounded,
and satisfies
$$
 \nabla s\ne0,\qquad B\cdot\nabla s=0.
$$
For each $t\in I$, the full level $S_t=\{x\in V:s(x)=t\}$ is a compact connected
embedded torus. Any two points of $S_t$ have equal pressure. Pressure can repeat
between tori and can be constant throughout $U$.

The label increases outwards. Precisely, for every $t\in I$ the set
$$
 D_t=\Gamma\cup\{x\in V:s(x)\le t\}
$$
is compact in $U$ and contains a neighborhood of $\Gamma$. Every open
neighborhood of $\Gamma$ contains some $D_t$ and hence all smaller ones.
The label need have no prescribed behavior on the axis itself.

**Joint Boozer charts.** On $S_t$ a chart is a $C^1$ map
$X:\mathbb R^2\to S_t$ onto the entire torus, with independent partial
derivatives everywhere and
$$
 X(u)=X(v)\quad\Longleftrightarrow\quad u-v\in(2\pi\mathbb Z)^2.
$$
Write $u=(\theta,\phi)$ and $X_i=\partial_i X$ for $i=\theta,\phi$.
In a *joint Boozer chart* both pairs of coefficients
$$
 b_i=B(X)\cdot X_i,\qquad
 c_i=\frac{\nabla s(X)\cdot(B(X)\times X_i)}{|\nabla s(X)|^2}.
$$
are constant in both angles.
In particular $c$ includes the density for the label $s$. Its sign corresponds
to inserting $B$ into the first slot of the oriented leaf area form divided
by $|\nabla s|$.

**Primitive representations.** On **each** $S_t$ there must exist a joint
Boozer chart $X$, integers $M,N$ with $\gcd(|M|,|N|)=1$, and a nonconstant
$2\pi$-periodic function $b:\mathbb R\to\mathbb R$ such that
$$
 |B(X(\theta,\phi))|=b(M\theta-N\phi)
 \qquad\text{for all }(\theta,\phi)\in\mathbb R^2.
$$
Call $(X,M,N,b)$ a primitive representation on this level. All four choices
can be made separately on each torus. The period of $b$ need not be least.
Closed magnetic lines, even on whole intervals, and a phase constant along
magnetic lines are allowed.

## The rotation conclusion

There are $o\in\mathbb R^3$, a unit vector $e$ and $r>0$ such that
$$
 \Gamma=\{x:(x-o)\cdot e=0,\ |x-o|=r\}.
$$
For every $v\in\mathbb R$ form the linear and spatial rotations
$$
 Q_v y=(\cos v)y+(\sin v)(e\times y)+(1-\cos v)(y\cdot e)e,
 \qquad T_v x=o+Q_v(x-o).
$$
Then
$$
 T_v(U)=U,\qquad B(T_v x)=Q_v B(x)\quad(x\in U),\qquad
 T_v(S_t)=S_t\quad(t\in I).
$$

## Witnesses

Use the [two tests in the plan](../../rounds/R24/formalization/README.md#scope-and-test-cases).
In cylindrical coordinates $(R,\varphi,z)$ put
$$
 q=R^2,\quad s=(q-1)^2+qz^2,\quad U=\{s<1/4\},\quad
 \Gamma=\{q=1,\ z=0\},\quad I=(0,1/4).
$$
Here $R>0$ throughout $U$. For every $p_0\in\mathbb R$ the following are angular
fillings.

* **Resonant.** Take $B=e_\varphi/R$ and $p=p_0$. The curl vanishes throughout
  $U$. The rotation conclusion holds with $(o,e,r)=(0,e_z,1)$. On each level
  there is a [preferred](PreferredHelicity.md) primitive representation with
  $(M,N)=(1,0)$ and $X_\phi=q(X)B(X)$ everywhere. Thus the lines close with
  constant phase while the strength varies across lines.
* **Varying pressure.** Take
  $B=-2Rz\,e_R+e_\varphi/R+(4(q-1)+2z^2)e_z$ and $p=p_0-10s$.
  The curl is $-10R\,e_\varphi$ on $U$ and $\nabla p\ne0$ throughout $V$.
