"""Linear infinity and indicial matrices for the transverse hierarchy."""
from vlinear import Linear,source
from zero_norm import coeff
from vspecial import check
from flint import fmpq
import sympy as s
def indicial(q):
    j=s.Symbol('j')
    ans=[]
    for n in range(1,9):
        z=q.zero
        L=[q.X,q.V,q.U]
        y=[v[0] for v in L]
        for v in L:v[:]=[v[0]]+[z]*(n-1)
        q.extend()
        A=q.evaluate(n,chosen=['Q','C'])
        for v,w in zip(L,y):v[:]=[w]
        B=s.Matrix([[coeff(q,A[k].derivative(q.idx[i]),{}) for i in 'XVU'] for k in ['Ric','Q','C']])
        value=B.det()
        if q.div:value=value.subs(s.Symbol('S')**2,s.Rational(int(q.ratio.p),int(q.ratio.q)))
        ans.append((n,value))
    v=s.factor(s.interpolate(ans,j))
    print('Indicial',v)
    assert s.degree(v,j)<=6
    assert all(J.q==1 and (J<=0 or q.fast or J==5) for J in s.ground_roots(v,j))
def test(src,i):
    q=Linear(src,i)
    g=q.g
    def show(n,v):
        print(n,len(v),s.factor(coeff(q,v,{})) if len(v)<14 else '')
    def p(rows,i,j):
        f=rows[i]
        val=q.pivot(f,j)
        show('solved '+j,val)
        q.replace({j:val})
        rows.update(q.plug(rows,{j:val}))
        assert not rows[i]
    q.norm()
    indicial(q)
    f=q.step(1,0)
    assert not any(f[k] for k in ('Ric','Q','C'))
    if i==2:
        p(f,'M','c12')
        p(f,'N','I6')
        assert q.ratio<0
        f=q.step(2,0)
        assert not any(f[k] for k in ('Ric','Q','C'))
        v={k+j:h.derivative(q.idx['S']) if j=='i' else h.subs(dict(S=0)) for k,h in f.items() for j in ['r','i'] if k in ('M','N')}
        p(v,'Mr','I4')
        p(v,'Mi','b11')
        show('N2 real',v['Nr'])
        assert len(v['Nr'])==1 and v['Nr'].degrees()[q.idx['I2']]==2
        q.replace(dict(I2=q.zero))
        f=q.step(3,0)
        assert not any(f[k] for k in ('Ric','Q','C'))
        v=f['M'].derivative(q.idx['S'])
        show('M3 imaginary',v)
        assert v and v==v.subs({n:0 for n in q.names})
        return
    if i==3:return
    assert not any(f.values()) and not q.X[1] and not q.V[1]
    p({'link':q.U[1]-g['t']},'link','c12')
    f=q.step(2,0)
    assert not any(f[k] for k in ('Ric','Q','C'))
    assert q.V[2]==3*q.X[2]
    show('X2',q.X[2])
    show('U2',q.U[2])
    assert len(q.U[2])==1 and q.U[2].degrees()[q.idx['b11']]==1
    p(f,'M','I4')
    show('N2',f['N'])
    for n in (3,4):
        f=q.step(n,0)
        assert not any(f[k] for k in ('Ric','Q','C'))
        for v in [q.X,q.V,q.U]:
            assert all(v[-1].degrees()[q.idx[l]]<=0 for l in 'XVUS')
    print('Common real lifts through order four.')
    check(*src,q.h)
if __name__=='__main__':
    src=source()
    for i in (0,1,2,3):test(src,i)
    print('LINEAR_PASS')
