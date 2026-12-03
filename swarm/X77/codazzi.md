# A rank-two vacuum shell with both mixed Ricci equations

**Evidence.** CLAIM with an explicit analytic construction and the curvature calculation below. The shell has compact tori, nonconstant strength on each torus, \(g(K,B)=1\), and independent \(dF,dG\) throughout. Both the symmetry and magnetic orbits close. The transverse sectional curvature is strictly negative.

Let \(s,\theta\) have period \(2\pi\), let \(x>0\), and choose a positive, nonconstant, real analytic periodic function \(R_0(\theta)\), for example \(2+\cos\theta\). Set
\[
 I=\log(xR_0(\theta)),\quad \phi=s+\theta,\quad
 f=xR_0(\theta)\cos\phi,\quad N=e^f,\quad D=N/x .
\]
Restrict \(I\) to any bounded open interval. The metric, fields and oriented area density are
\[
 g=dx^2+N^2ds^2+D^2d\theta^2,\qquad B=N^{-2}\partial_s,\qquad
 K=\partial_s-\partial_\theta+x\frac{R_0'}{R_0}\partial_x,
 \qquad \mu=N^2ds\wedge dx\wedge d\theta/x .
\]
In coordinates \((s,I,\phi)\), \(K=\partial_s\) and \(i_Ki_B\mu=dI\). Its flow preserves \(I,\phi\), hence \(f\), and also \(dx\wedge d\theta/x=dI\wedge d\theta\). Thus it preserves the volume. Both flows close, \([B,K]=0\), \(B^\flat=ds,\ \operatorname{div}B=0\) and \(g(B,K)=1\). In particular this is the full vacuum bundle system. The infinitesimal variation \((\mathcal L_Kg)_{xx}=2R_0'/R_0\) is nonzero somewhere. The metric on the transverse plane therefore has a genuine nonconstant fibre loop.

Write \(u=e^I\cos\phi,\ v=e^I\sin\phi\). Then \(F=|B|^2=e^{-2u},\ G=B(F)=2F^2v\). The map \((I,\phi)\mapsto(u,v)\) is locally invertible everywhere and so is \((u,v)\mapsto(F,G)\). Thus \(W\ne0\). In fact \(H=B(G)=2G^2/F-F^3\log F\). The magnitude of \(W\) is a single-valued function of \(F,G\) since these recover \((u,v)\) and the volume and \(B\) are invariant. The base levels are circles. Each has magnetic return angle zero modulo \(2\pi\).

For the mixed curvature use the leaves \(s=\mathrm{constant}\), \(n=N^{-1}\partial_s\). Their metric is \(q=dx^2+D^2d\theta^2\). The shape endomorphism with convention \(\nabla n\) is diagonal with principal curvatures \(0,k=f_s/N\). Contracted Codazzi in these coordinates reads
\[
 \operatorname{Ric}(n,\partial_x)=-\partial_x k-k\,D_x/D=-(Dk)_x/D,
 \qquad \operatorname{Ric}(n,\partial_\theta)=0 .
\]
Indeed \(\Gamma^\theta_{\theta x}=D_x/D,\ \Gamma^x_{x\theta}=0\). Now \(Dk=f_s/x=-R_0(\theta)\sin(s+\theta)\) is independent of \(x\), so both mixed equations hold everywhere. The Gaussian curvature of \(q\) is \(-D_{xx}/D\); its extrinsic curvature product is zero, so the ambient sectional curvature of \(n^\perp\) is
\[
 -D_{xx}/D=-(f_x-1/x)^2-1/x^2<0 .
\]
The model cannot supply the missing regular core. The invariant transverse area \(dx\,d\theta/x\) has infinite mass toward \(I=-\infty\), where \(u=v=0\) would lie. Its magnetic return is resonant on every torus. Both restrictions matter when comparing with (N).
