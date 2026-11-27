Last updated 2026-11-27 15:28 by X51

# D3. Pricing the corners of the g edge

These are generator-level measurements at 65521 (CLAIM, one prime). I used the five EC9 stage-9 core rows and the 52 M60 stage-11 core rows, with the coefficient files and hashes printed by `price_faces.py`. The compactification weights are \((1,2,1,1,3)\) in EC9 order and \((2,1,3,2,2)\) in M60 order. The measurements concern selected sections over \(\mathbf F_{65521}\), with geometric interpretations checked directly for the displayed linear, quadric and twisted-cubic equations. In particular a dimension of a leading boundary gives the dimension of a necessary system, with reachability determined by the divided or saturated equations. Specializing a row can lower its weighted degree. For B in M60 I checked both orders of these operations and obtained the same support at the selected point.

| M93 item | Sample and leading structure | What a closure would require |
|---|---|---|
| B, B4 at \(g_0=0\) | At \((h,s)=(12345,34567)\), EC9 has a projective plane and a twisted component, each of dimension two. M60 has a surface and two curves in weighted projective space. | Treat \(\tau\), the jet pole parameter, and \(g_0\) jointly. First reprice the B4 charts with \(g_0\) a unit, then add relative orders and ties at \(g_0=0\). A uniform divided unit would need at least one new blow-up near the measured F end. |
| C2b, B4 intersect B5 and \(g_0=0\) | At \(h=g=0,\ s=34567\), both leading supports are of projective dimension three, with two components. In EC9 the components are \(d=0\) and a cubic in \((c,d,e_{4,4})\). In M60 they are \(nr_2=0\) and a cubic in \((s_1,nr_2,nr_3,ni_2)\). | Joint chart for \(h_0,g_0,\tau\), plus a section whose pivots survive \(h_0=0\). The h-corner low-jet quotient D2 requires bounded lows. |
| D, B1 at \(g_0=0\) | At \(h=12345,g=s=0\) and finite core the reduced support is one smooth 4-dimensional affine quadric in each model. Their equations agree under D0. | Change the M40 section to M101's \(e_{7,0}\) section, carry the \(s\)-pivot beginning at level 3, and test relative \(s:g\) and the symmetric family at \(s_0=0\). In M60 the order-eight s-edge is already unfinished in the larger runs of M93. |
| E, B3 at \(g_0=0\) | With \(s=34567\) and \(h\to\infty\), the finite-core leading section is empty at the chosen point in both models. In the single joint chart with \(h\) of weight one and core weights as above, normalizing leading \(h=1\), the boundary in both models has one affine plane of dimension two. | A joint compactification in parameters and jets is required. The pure \(h\)-pole sample covers neither \(s\) poles nor other rates of core poles. EC9 has no usable grading (prior/structure.txt). |

At the chosen point the EC9 leading cone for B has components
\[
(c,e_{4,4})=0,\qquad
(d^2-26588c,\ cd-26588e_{4,4},\ c^2-de_{4,4})=0.
\]
The M60 surface is cut out by
\[
nr_2^2+26588(s_1+ni_2),\quad nr_2(s_1+ni_2)+14243nr_3,\quad
(s_1+ni_2)^2-3nr_2nr_3.
\]
The other two components have \(nr_3=0\). One has \(ni_2=s_1=0\), the other has \(s_1=10482ni_2\) and \(nr_2^2=-15006ni_2\). The chartwise dimensions are in `price_faces.txt`. The charts obtained by imposing a leading coordinate equal to one are read on their weighted affine covers.

With \(e_{6,4}\) fixed and \(e_{3,1}\) tending to infinity on F, its EC9 direction has \(e_{4,2}/e_{3,1}=-(5h^2/3+1)\), and its other leading coordinates vanish. It is a point of the two-dimensional plane. In M60 the same direction in the chosen weights has \(s_1=1,ni_2=-1,nr_2=nr_3=0,ni_3=5h^2/3+1\). It is a point of the surface. The direction is nonisolated in both models. In every M60 chart meeting it (\(s_1,ni_2,ni_3\)) the rank of the first transverse columns of the homogenized generators is zero, including the \(\tau\) and \(g\) columns. So none of those charts has a unit first-divided minor at this end. In all five M60 charts the bare projective boundary is occupied, and the prior-art test found no power \(\tau^k\) through \(k=40\) in the specialized generator ideal. A subsequent blow-up needs its own rank test. At the additional twisted-component sample the ranks of the top, top plus \(\tau\), and top plus \(\tau,g\) matrices are all two in all five charts. Thus each chart contains a sampled point where neither transverse column raises the rank.

Prices are heuristic. B and C2b belong with the B4 campaign, whose \(ni_3\) vertex with \(g_0\) a unit already required an unfinished 192 GB run. A useful next price is a pair of relative-order sections and one ideal-level chart on each dominant component, on 16 cores and 64–192 GB for a few hours per chart. A closure needs those charts uniformly in the residue parameters and the characteristic-zero lift condition. D belongs with B1 and E with B3. The sample gives no improvement to their whole-boundary price.
