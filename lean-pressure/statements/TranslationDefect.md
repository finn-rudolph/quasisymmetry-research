# B4.1d. Defect identities for a translation

**Exact source.** [M280 split §3, B4.1d](../../swarm/M280/split.md#3-the-companions)
and [its proof](../../swarm/M280/proofs/B4.1.md#b41d), the version of
[X186 §2, equation (1)](../../swarm/X186/proof.md#2-the-rotational-jet-and-the-departure)
on the entire band for [cb833b77](../../knowledge/graph/cb833b77.md).

On a [regular band with a translation](FamilyTranslation.md#setting)
$(\Phi,Z)$ set $\sigma=D(\log F)Z$, $F=|B|^2$.
Use $[Z,B]=DB\,Z-DZ\,B$. All identities below hold on $V$.

Then $[Z,B]=\sigma B$ and $\operatorname{div} Z=-\sigma$.
There is one smooth real function $\lambda$ on $V$ such that for every
$\xi\in\mathbb R^3$
$$
 \langle DB\,Z,\xi\rangle+\langle B,DZ\,\xi\rangle
   =\lambda\langle\nabla s,\xi\rangle,\qquad
 (D\lambda\,B)\nabla s=-\sigma\nabla p .
$$
For every $x\in V$,
$$
 \int_0^{2\pi}\sigma(\Phi_v x)\,dv=
 \int_0^{2\pi}\lambda(\Phi_v x)\,dv=0 .
$$
For any fixed $o,e\in\mathbb R^3$ put $v(x)=Z(x)-e\times(x-o)$.
Then $\operatorname{div} v=-\sigma$ and for every $\xi\in\mathbb R^3$
$$
 \langle Dv\,B,\xi\rangle+\langle B,Dv\,\xi\rangle
 =\lambda\langle\nabla s,\xi\rangle-\sigma\langle B,\xi\rangle.
$$
The coefficient $\lambda$ is relative to $ds$. With the speed $w$
of [B4.1a](FamilyTranslation.md#theorem) it equals $-w h_a$ where
X186 uses $d\Psi=w\,ds$ and $w\ne0$.

## Witness

Use the [resonant band](FamilyTranslation.md#witness) for every constant
pressure. There is a joint family with a translation by $(1,0)$, in
the first angle, for which $\sigma$ is nonzero somewhere on **each**
surface. Indeed the orbit runs through a nonconstant strength profile.
