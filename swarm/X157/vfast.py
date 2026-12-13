from vrows import source,sub
import sys
sys.path.append('swarm/X153')
from fast_space import PolyLog
from flint import fmpq
def use(src):
    r,F=src
    # pass pp as unused I6 to avoid automatic X151 replacement
    return r,{j:sub(r,f,pp=r.g['I6']) for j,f in F.items()}
class Log(PolyLog):
    def __init__(self,src,case=3):
        super().__init__(case,2,use(src))
        self.replace(dict(nu=self.one,ni=self.one,b20=(2-self.D)/4))
    def evaluate(self,N,chosen=None):
        f=super().evaluate(N,chosen)
        f["Ric"]=f["Ric"].subs(dict(nu=1,ni=1))
        if N==2:f['Ric']+=1
        return f
    def show_f(self,f):
        for k,h in f.items():
            if h: print(len(self.X)-1,k,len(h),h if len(h)<75 else '...')
    def solve(self):
        from verify_fast import indicial
        indicial(self)
        g=self.g
        d,B,X,U,V,A,t,P,Z,R,H,W,Y,J=[g[k] for k in 'd b11 X U V A t P Z R H W Y J'.split()]
        self.norm()
        first=self.current(A,P,t)
        self.show_f(first)
        assert first['N']==-32*P
        self.replace(dict(P=self.zero))
        second=self.current(X,Z+P*W,U)
        for k,v in [('Ric','X'),('Q','P'),('C','U')]:
            val=self.pivot_at(second,k,v)
            print('solve',v,val)
        self.show_f(second)
        assert not any(second[k] for k in ('Ric','Q','C'))
        assert self.V[2]==Z+W*(d+4)*A**2/2 and second['N']==d*A**2*16/5
        assert self.X[2]==-A*A and not self.U[2]
        f=self.current(X+P*W,V+Y*W,R+H*W+J*W**2)
        for k,v,l in [('Ric','P',1),('Ric','X',0),('Q','Y',1),('Q','V',0),('C','J',1),('C','H',0)]:
            self.pivot_at(f,k,v,l)
        self.show_f(f)
        assert not any(f[k] for k in ('Ric','Q','C'))
        assert self.unlog(f['N'],1)==16*(d+4)*A**3/3 and not self.unlog(self.U[3],2)
        self.replace(dict(A=self.zero))
        f=self.evaluate(3)
        print('A=0, U3',self.U[3])
        self.show_f(f)
        return self
    def finish(self):
        # X153 fast-point obstruction with rank-one rows.
        from vrows import group
        g=self.g
        d,B,X,U,V,A,t,P,Z,R,H,W,Y,J=[g[k] for k in 'd b11 X U V A t I6 Z R H W Y J'.split()]
        I=g['I2']
        c=g['c30']
        assert not self.X[1] and not self.V[1]
        assert self.U[3]==R+(4-9*d-24*c)*W/8
        assert self.evaluate(3)['M']==-24*g['j4']
        self.replace(dict(j4=self.zero))
        rows={}
        for j in range(4,10):
            f=self.next(j,verbose=False) if j==4 else self.higher(j,verbose=False)
            assert f==self.evaluate(j)
            assert not f['Ric'] and not f['Q'] and not f['C']
            assert all(a[j].degrees()[self.idx['W']]<=j//3 for a in (self.X,self.V,self.U))
            for k in 'MN':rows[k+str(j)]=f[k]
        # The reconstruction above uses W derivatives in the jet rule.
        # N4,M5 force the first log. The next scalar forces d.
        m5=rows['M5']
        L=rows['N4']-fmpq(16,15)*m5
        J7=rows['M7']-fmpq(8,3)*Z*m5
        L6=rows['N6']-fmpq(32,15)*rows['M7']-fmpq(16,15)*Z*m5
        der=lambda h,s:h.derivative(self.idx[s])
        h3=(4-9*d-24*c)/8
        assert L==fmpq(32,15)*h3*(9*I-3*P+t)
        assert der(m5,'W')==12*h3*(3*I-P+t)
        assert der(J7,'W')==h3*(34*d+48*c+16)
        off=self.map(L6,t=self.zero,I6=3*I,c30=-(34*d+16)/48)
        assert off==(512*d**2+1415*d+1008)/75
        assert 1415**2-4*512*1008<0
        print('Log exclusion identities pass.',off)
        on=self.map(L6,c30=self.one/6-3*d/8)
        assert on==d*(8*d+7)/15
        print('on zero-log locus',on)
        for h in [fmpq(0),-fmpq(7,8)]:
            def E(q):
                return self.map(q,c30=self.one*(fmpq(1,6)-3*h/8),d=self.one*h)
            assert der(E(J7),'R')==self.one*(16*h+24)
            R0=self.pivot(E(J7),'R')
            Z2=Z**2-self.map(E(m5),R=R0)/24
            assert Z2.degrees()[self.idx['Z']]<=1
            w=dict(t=1,Z=2,H=-1)
            for p,maxw in [(Z2,4),(R0,3)]:
                assert max(group(self,p,**w))<=maxw
                assert all(z<=0 or k in ('t','Z','I6','I4','I2') for k,z in zip(self.names,p.degrees()))
            assert der(E(rows['M6']),'H')==12*(7*I-2*P+4*t)
            const=E(rows['M6']).subs(dict(H=0))
            assert all(not der(const,s) for s in 't Z R W'.split())
            print('M6 constant',const)
            print('d',h,'Z squared and R solved')
            leads=[]
            for k in ('N8','M9'):
                v=self.map(E(rows[k]),R=R0)
                while v.degrees()[self.idx['Z']]>=2:
                    a,b=divmod(v,Z**2)
                    v=a*Z2+b
                r=group(self,v,**w)
                assert max(r)==5 and r[5].degrees()[self.idx['H']]<=0
                assert not der(v,'R') and not der(v,'W')
                print(k,'top',r[5])
                leads.append(r[5])
            A1,A2=leads
            det=A1*der(A2,'Z')-A2*der(A1,'Z')
            assert det and det==t**8*det.subs(dict(t=1))
            print('det',det)
        print('FAST_PASS')
if __name__=='__main__':Log(source()).solve().finish()
