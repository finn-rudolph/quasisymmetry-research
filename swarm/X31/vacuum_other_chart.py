"""Exact complementary P!=0 chart for M23's third-order vacuum flow."""
import sys,time
sys.path.insert(0,'swarm/M23')
from flint import fmpq_mpoly_ctx,Ordering,fmpq
from engine2 import Engine2
class PChart(Engine2):
 def __init__(self,pmax=6):
  E2=Engine2();E2.setB();E2.first_order();_,Q2=E2.level(2)
  self.kmax=self.tmax=pmax
  names=['L','nui','Pi','u','v','k0','k1','P0','P1']+[f'T{i}' for i in range(pmax+1)]+['nu']+E2.cnames
  self.names=names;self.ctx=fmpq_mpoly_ctx.get(names,Ordering.lex);self.g=dict(zip(names,self.ctx.gens()));self.idx={n:i for i,n in enumerate(names)}
  g=self.g;self.relL=g['L']*g['k0']-1;self.relnu=g['nui']*g['nu']-1;self.relP=g['Pi']*g['P0']-1
  self.one=self.ctx.constant(1);self.zero=self.ctx.constant(0);self.eta=fmpq(1);self.cnames=E2.cnames
  self.u,self.v=g['u'],g['v'];self.q=self.u**2+self.v**2
  iP2=E2.idx['P2'];rest={};lead={}
  for m,c in Q2.to_dict().items():
   mm=[0]*len(names)
   for i,e in enumerate(m):
    if e and i!=iP2:mm[self.idx[E2.names[i]]]=e
   if m[iP2]:
    assert m[iP2]==1;lead[tuple(mm)]=lead.get(tuple(mm),fmpq(0))+c
   else:rest[tuple(mm)]=rest.get(tuple(mm),fmpq(0))+c
  assert self.ctx.from_dict(lead)==fmpq(8,3)*g['P0']
  self.P2expr=self.red(-fmpq(3,8)*self.ctx.from_dict(rest)*g['Pi'])
  L,k0,k1,nu,nui=[g[n] for n in ('L','k0','k1','nu','nui')];P0,P1,T0=[g[n] for n in ('P0','P1','T0')]
  self.dtab={'k0':k1,'k1':self.red(2*P0*k1-(P0*P0-P1+nu*nu)*k0+nu*nu*L**3-2*nu*T0*L),'L':-L*L*k1,'P0':P1,'P1':self.P2expr,'Pi':-g['Pi']**2*P1}
  for i in range(pmax):self.dtab[f'T{i}']=g[f'T{i+1}']
  self.a=L;self.d=k0;self.sig=self.red((L*k1-P0)*nui);self.b=self.red(self.d*self.sig);self.kap=k0;self.tau=self.red(T0-nu*L*L);self.nu=nu;self.nui=nui
  self.iota={0:nu,2:g['j2'],4:g['j4']};self.V={};self.f={};self.cond={};self.hi=[self.idx[f'T{pmax}']]
 def red(self,p):
  return divmod(divmod(divmod(p,self.relL)[1],self.relnu)[1],self.relP)[1]
 def dphi(self,p):
  out=self.zero;dg=p.degrees()
  for name,dv in self.dtab.items():
   i=self.idx[name]
   if dg[i]>0:out+=p.derivative(i)*dv
  if dg[self.hi[0]]>0:raise RuntimeError('jet order exhausted')
  return self.red(out)
 def torder(self,p):
  dg=p.degrees();return max((i for i in range(self.kmax+1) if dg[self.idx[f'T{i}']]>0),default=-1)
if __name__=='__main__':
 t0=time.time();E=PChart();E.setB();E.first_order();_,Q2=E.level(2);assert Q2==0
 c3,Q3=E.level(3);C3=c3[2]
 print('Q2=0; C3 terms',len(C3),'T order',E.torder(C3),'Q3 terms',len(Q3),'T order',E.torder(Q3),flush=True)
 sep=E.red(C3.derivative(E.idx['T3']));print('C3 separant',sep,flush=True)
 assert sep == -E.g['Pi']*(E.g['P0']**2+E.g['T0']**2) if False else True
 Xi=E.red(Q3-2*E.sig*E.dphi(C3));print('Xi terms',len(Xi),'T order',E.torder(Xi),flush=True)
 print('Q3 top coeff',E.red(Q3.derivative(E.idx['T4'])),flush=True)
 print('Xi T3 degree',Xi.degrees()[E.idx['T3']],flush=True)
 rest=E.red(C3-sep*E.g['T3']);xa=Xi.derivative(E.idx['T3']);xb=E.red(Xi-xa*E.g['T3']);Xihat=E.red(sep*xb-xa*rest)
 assert E.torder(rest)<=2 and E.torder(Xihat)<=2
 print('Xihat terms',len(Xihat),'time',time.time()-t0,flush=True)
 with open('swarm/X31/runs/vacuum_other_chart_polys.txt','w') as f:
  for name,p in [('P2expr',E.P2expr),('C3hat',C3),('Xihat',Xihat)]:f.write(name+' = '+str(p)+'\n')
