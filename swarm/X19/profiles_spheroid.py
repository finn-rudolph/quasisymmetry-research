import sympy as s
from pathlib import Path
r,c,d=s.symbols('r c delta',real=True)
ss=1-c*c;D=r*r-d*c*c;E=r*r-d
simp=s.factor
F=simp(1/(D*ss)+1/(E*ss));G=simp(s.diff(F,c)/D)
hr=2*r/E;hc=-2*c/ss
Bh=simp(hc/D)
RHS1=2*Bh
RHS2=simp((2*r*s.diff(F,r)-2*c*s.diff(F,c))/D+2*s.diff(Bh,c)/D)
J=simp(s.diff(F,r)*s.diff(G,c)-s.diff(F,c)*s.diff(G,r))
P=simp((RHS1*s.diff(G,c)-RHS2*s.diff(F,c))/J)
U=simp((s.diff(F,r)*RHS2-s.diff(G,r)*RHS1)/J)
print('P=',P,flush=True);print('U=',U,flush=True)
# V=h-U/ss; only derivatives matter, h=2logR.
Vr=simp(hr-s.diff(U/ss,r));Vc=simp(hc-s.diff(U/ss,c))
grr=D/E;gcc=D/ss;gpp=E*ss
# div in (r,c,phi) sqrtg=D
resdiv=simp((s.diff(D*P,r)+s.diff(D*U,c))/D)
# Lie_v metric paired with B^c=1/D and B^phi=1/(E ss)
Lrc=grr*s.diff(P,c)+gcc*s.diff(U,r)
Lrphi=gpp*Vr
Lcc=P*s.diff(gcc,r)+U*s.diff(gcc,c)+2*gcc*s.diff(U,c)
Lcphi=gpp*Vc
Lpp=P*s.diff(gpp,r)+U*s.diff(gpp,c)
res=[resdiv,simp(Lrc/D+Lrphi/(E*ss)),simp(Lcc/D+Lcphi/(E*ss)),simp(Lcphi/D+Lpp/(E*ss))]
for i,x in enumerate(res):print('residual',i,x,flush=True)
p=Path('swarm/X19/runs/profiles_spheroid.txt');p.write_text('P='+str(P)+'\nU='+str(U)+'\n'+str(res)+'\n')
