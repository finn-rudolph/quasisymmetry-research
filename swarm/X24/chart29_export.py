"""Exact 29-parameter polynomial chart of Z5 at X24's generic rational Z2.
Run only via swarm/sw run X24. Writes only swarm/X24/runs/.
"""
import json,sys,time
from pathlib import Path
import numpy as np
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0,'swarm/M19')
from cart import Cart, Ring
sys.path.insert(0,'swarm/X24')
from core_export import fixed_value

names=[f'k3_{i}' for i in range(10)]+[f'k4_{i}' for i in range(11)]+[f'k5_{i}' for i in range(12)]
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
zero=C.constant(0);one=C.constant(1)
def scalar(v):
    v=sp.Rational(v)
    return fmpq(int(v.p),int(v.q))
def pol(v): return v if hasattr(v,'to_dict') else C.constant(scalar(v))
def objarray(vals):
    vals=list(vals);a=np.empty(len(vals),dtype=object)
    for i,v in enumerate(vals):a[i]=v
    return a

class PRing(Ring):
    def zero(self): return objarray(C.constant(0) for _ in range(self.n))
    def mul(self,a,b):
        out=self.zero();ii=np.flatnonzero(a);jj=np.flatnonzero(b)
        for i in ii:
            mi=self.mons[i]
            for j in jj:
                mj=self.mons[j];m=tuple(mi[k]+mj[k] for k in range(3))
                if sum(m)<=self.N:out[self.idx[m]]=out[self.idx[m]]+a[i]*b[j]
        return out
    def inverse(self,a):
        assert a[0]==one
        out=self.zero();out[0]=one;nz=[i for i in np.flatnonzero(a) if i]
        for k,m in enumerate(self.mons[1:],1):
            v=zero
            for i in nz:
                mm=tuple(m[j]-self.mons[i][j] for j in range(3))
                if min(mm)>=0:v=v+a[i]*out[self.idx[mm]]
            out[k]=-v
        return out
class PCart(Cart):
    def compose(self,coef,ppow):
        out=self.R.zero()
        for k in range(len(coef)):
            if coef[k]:
                for j,v in enumerate(ppow[k]):
                    if v:out[j]=out[j]+coef[k]*v
        return out

S=PCart(5,p=None,ring=PRing(5));S.dt=object
R=S.R
X=objarray(zero for _ in S.cols)
for i,(kind,lev,comp,mi) in enumerate(S.cols):
    if lev<=2:
        mon=R.mons[mi] if kind in ('p','B') else (mi,)
        X[i]=C.constant(fixed_value(kind,lev,comp,mon,'generic'))


def symbol(lev):
    """Build M19's constant integer symbol directly, without finite differences."""
    rr=S.level_rows(lev);cc=S.level_cols(lev)
    rows={(S.rows[r][0],S.rows[r][2],R.mons[S.rows[r][3]]):k for k,r in enumerate(rr)}
    A=sp.zeros(len(rr),len(cc))
    def add(kind,comp,m,j,val):
        A[rows[(kind,comp,tuple(m))],j]+=val
    def deriv(kind,comp,m,j,axis,val):
        if m[axis]:
            mm=list(m);mm[axis]-=1;add(kind,comp,mm,j,val*m[axis])
    for j,c in enumerate(cc):
        name,_,comp,mi=S.cols[c]
        if name=='p':deriv('E3',0,R.mons[mi],j,2,1)
        elif name=='B':
            m=R.mons[mi]
            deriv('E2',0,m,j,comp,1)
            if comp==0:
                deriv('E1',1,m,j,2,1);deriv('E1',2,m,j,1,-1)
                add('E3',0,m,j,1)
            elif comp==1:
                deriv('E1',0,m,j,2,-1);deriv('E1',2,m,j,0,1)
            else:
                deriv('E1',0,m,j,1,1);deriv('E1',1,m,j,0,-1)
                deriv('Q',0,m,j,1,-2);deriv('Q',0,m,j,2,4)
        elif name=='d':add('E1',2,(lev-2,0,0),j,1)
    _,J=A.rref();_,I=A[:,J].T.rref()
    P=A.extract(I,J).inv()
    free=[j for j in range(A.cols) if j not in J]
    K=sp.zeros(A.cols,len(free))
    for k,j in enumerate(free):
        K[j,k]=1
        col=-P*A.extract(I,[j])
        for a,piv in enumerate(J):K[piv,k]=col[a]
    return rr,cc,A,I,J,P,K


def matpoly(M,v):
    return [sum((scalar(M[i,j])*v[j] for j in range(M.cols) if M[i,j]),zero) for i in range(M.rows)]


def solve_level(lev,params):
    global X
    rr,cc,A,I,J,P,K=symbol(lev)
    base=S.residual(X)[rr]
    part=matpoly(-P,[pol(base[i]) for i in I])
    ans=[zero for _ in cc]
    for i,j in enumerate(J):ans[j]=part[i]
    kv=matpoly(K,[C.gen(i) for i in params])
    for i,col in enumerate(cc):X[col]=ans[i]+kv[i]
    assert not any(S.residual(X)[S.rowlev<=lev]),f'level{lev} equations do not vanish'
    print('level',lev,'symbol',A.shape,'rank',len(J),'kernel',len(params),flush=True)
    return {'level':lev,'symbol_shape':list(A.shape),'symbol_rank':len(J),'kernel':len(params),
            'constant_pivot_determinant':str(A.extract(I,J).det())}

eliminated=[]

def eliminate(conditions,indices):
    global X
    A=sp.Matrix([[sp.Rational(str(f.derivative(i).coefficient(0))) if f.derivative(i) else sp.S.Zero
                  for i in indices] for f in conditions])
    for f in conditions:
        for i in indices:assert f.derivative(i).is_constant()
    _,piv=A.rref();assert len(piv)==len(conditions)
    chosen=[indices[i] for i in piv]
    const=[f-sum((f.derivative(j)*C.gen(j) for j in chosen),zero) for f in conditions]
    rhs=matpoly(-A[:,piv].inv(),const)
    sub=list(C.gens())
    for i,v in zip(chosen,rhs):sub[i]=v
    X=objarray(pol(v).compose(*sub) for v in X)
    for f in conditions:assert not f.compose(*sub)
    eliminated.extend(chosen)
    print('eliminated',chosen,'compatibility rows',len(conditions),flush=True)
    return {'parameters':chosen,'condition_count':len(conditions),
            'transfer_matrix':[[str(v) for v in row] for row in A.tolist()],
            'constant_pivot_determinant':str(A[:,piv].det())}


def main():
    start=time.time();stats=[]
    stats.append(solve_level(3,range(10)))
    phi=S.phi(X)
    stats.append(eliminate([phi[0]],list(range(10))))
    stats.append(solve_level(4,range(10,21)))
    phi=S.phi(X)
    stats.append(eliminate([phi[R.idx[m]] for m in ((1,0,0),(0,1,0),(0,0,1))],list(range(10,21))))
    stats.append(solve_level(5,range(21,33)))
    assert not any(S.residual(X)), 'final Z5 identity failure'
    keep=[i for i in range(33) if i not in eliminated]
    assert len(keep)==29
    expressions=[];maxdeg=0;terms=0;den_lcm=sp.Integer(1)
    for i,v in enumerate(X):
        v=pol(v);dd=[]
        for m,c in v.to_dict().items():
            assert all(m[j]==0 for j in eliminated)
            mm=[int(m[j]) for j in keep];deg=sum(mm);maxdeg=max(maxdeg,deg)
            dd.append([mm,str(c)])
            den_lcm=sp.ilcm(den_lcm,sp.Rational(str(c)).q)
        terms+=len(dd)
        kind,lev,comp,mi=S.cols[i]
        expressions.append({'column':i,'kind':kind,'level':lev,'component':comp,
                            'monomial':list(R.mons[mi]) if kind in ('p','B') else [mi],
                            'terms':dd})
    assert maxdeg<=2
    f=S.fields(X);G=S.adv(f['B'],f['F']);W=2*G[R.idx[(0,1,0)]]-4*G[R.idx[(1,0,0)]]
    ww=[]
    for m,c in W.to_dict().items():
        assert all(m[j]==0 for j in eliminated)
        ww.append([[int(m[j]) for j in keep],str(c)])
    data={'format':'X24 exact Q Z5 polynomial chart v1','seed':'generic',
          'parameters':[names[i] for i in keep],'eliminated_parameters':[names[i] for i in eliminated],
          'coefficients':expressions,'ranktwo_W':ww,'G0':2,'statistics':stats,
          'max_coefficient_degree':maxdeg,'total_terms':terms,
          'coefficient_denominator_lcm':str(den_lcm),
          'excluded_characteristics_for_saved_chart':list(map(int,sp.factorint(den_lcm))),
          'proof_check':'Every M19 stage1..5 residual polynomial vanishes identically over Q in all29 parameters.',
          'coverage':'Every Z5 over this fixed generic second jet is represented: only constant nonzero pivots used.',
          'limits':'No assertion that these Z5 jets extend through stage10 or to fields.'}
    out=Path('swarm/X24/runs/chart29_generic.json')
    raw=json.dumps(data,separators=(',',':'));assert len(raw.encode())<1900000
    out.write_text(raw+'\n')
    print(json.dumps({'parameters':29,'degree':maxdeg,'terms':terms,'bytes':len(raw.encode()),
                      'all_residuals_identically_zero':True,'seconds':round(time.time()-start,3)}),flush=True)

if __name__=='__main__':main()
