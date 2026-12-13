from vlinear import Linear,source
from zero_norm import coeff
from sympy import factor
def test(src):
    q=Linear(src,2)
    g=q.g
    S=g['S']
    def show(n,v):
        print(n,len(v),factor(coeff(q,v,{})) if len(v)<13 else '')
    def p(rows,i,j):
        f=rows[i]
        val=q.pivot(f,j)
        show('solved '+j,val)
        q.replace({j:val})
        rows.update(q.plug(rows,{j:val}))
    q.norm()
    f=q.step(1,0)
    p(f,'M','c12')
    p(f,'N','I6')
    for u in [q.X,q.V,q.U]:show('first',u[1])
    for i in range(2,6):
        f=q.step(i,0)
        assert not any(f[k] for k in ('Ric','Q','C'))
        v={k+j:h.derivative(q.idx['S']) if j=='i' else h.subs(dict(S=0)) for k,h in f.items() for j in ['r','i'] if k in ('M','N')}
        if i==2:
            p(v,'Mr','I4')
            if v['Mi']:p(v,'Mi','b11')
            if v['Nr'].derivative(q.idx['j4']):p(v,'Nr','j4')
        if i==3 and v['Nr'].derivative(q.idx['e13']):p(v,'Nr','e13')
        for k,w in v.items():
            if w:show('row '+str(i)+k,w)
        for u in [q.X,q.V,q.U]:show('jet '+str(i),u[i])
if __name__=='__main__':test(source())
