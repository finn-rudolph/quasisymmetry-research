from hseries import *
from qslib import singular as sg
from flint import fmpq_mpoly
import tempfile
tempfile.tempdir=str(Path(__file__).parent.resolve()/'temp')
Path(tempfile.tempdir).mkdir(exist_ok=True)
def run(pols,vs,char=0,t=30,method="std",show=1):
    order='dp'
    script=sg.ring(char,vs,order=order)+'\n'
    script+='ideal II='+',\n'.join(str(f) for f in pols if f)+';\noption(redSB); ideal GG='+method+'(II);\n'
    script+=sg.emit('dim','dim(GG)')+sg.emit('size','size(GG)')
    if show:script+=sg.emit('basis','GG')
    res=sg.run(script,timeout=t,max_rss_gb=1.45)
    print('Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:print(res.errors[-250:],res.output[-250:]);raise SystemExit(3)
    for k,v in res.values.items():print(k,v[:520],flush=True)
    return res.values
class Table:
 def __init__(self,N=24):
    q=Horizon().extend()
    self.s=s=Series(q,N)
    self.N=N
    L=s.solve()
    self.L=L
    self.g=s.g
    self.ctx=s.ctx
    A,B,W,J,Y,C,d,h=self.ctx.gens()
    g=A*A+B*B
    assert L[10].derivative(s.idx['C'])==s.one*fmpq(-3,4)
    self.C0=C+L[10]*fmpq(4,3)
    self.V0={**s.g,'C':self.C0}
    def sub(f):return f.compose(*(self.V0[w] for w in s.names))
    self.Rs=R=[sub(f) for f in L]
    r=R[12]
    assert r.derivative(s.idx['h'])==Y**2*g
    S=[]
    for i,f in enumerate(R):
        assert f.degrees()[s.idx['h']]<=1
        q,rem=divmod(f.derivative(s.idx['h']),Y**2*g)
        assert not rem,(i,rem)
        S.append(f-q*r)
    self.S=S
 def test(self,case,N=24,char=0,t=30):
    g=self.g
    A,B,W,J,Y,C,d,h=self.ctx.gens()
    gr=A*A+B*B
    P=self.S[8:N+1]
    ex=[];env={}
    if case==1:
        # Y !=0, nonisotropic, no J, C=0
        env=dict(Y=1,J=0)
        vs=['A','B','W','d','h']
        ex=[self.C0,gr*h-1]
    elif case==2:
        # Y !=0, nonisotropic, with J
        env=dict(Y=1,B=0,W=0)
        vs=['A','J','d','h']
        ex=[self.C0,A*h-1]
    elif case==3:
        # Y !=0, isotropic at A != 0
        env=dict(A=1,J=0)
        vs=['B','W','Y','d','h']
        ex=[gr,Y*h-1,self.Rs[12]]
    elif case==4:
        # A=B=0, Y !=0
        env=dict(A=0,B=0,Y=1)
        vs=['W','J','d']
        ex=[self.Rs[12]]
    elif case==5:
        # Y=0, A!=0
        env=dict(A=1,Y=0)
        vs=['B','W','J']
        ex=[self.Rs[12]]
    elif case==6:
        env=dict(A=0,B=1,Y=0,J=0)
        vs=['W']
        ex=[self.Rs[12]]
    elif case==7:
        env=dict(A=0,B=0,Y=0)
        vs=['W','J']
        ex=[self.Rs[12]]
    pols=[f.subs(env) for f in P+ex]
    assert all(not v or j in vs for f in pols if f for j,v in zip(self.s.names,f.degrees()))
    print('case',case,vs,'N',N,'sizes',list(map(len,pols)),flush=True)
    return run(pols,vs,char,t)
def main(N=24,char=0,T=25,*cases):
    b=Table(N)
    for case in cases or [4,5,6,7,2,3,1]:
        b.test(case,N,char,T)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
