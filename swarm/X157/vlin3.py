from vlinear import Linear,source
from zero_norm import coeff
from sympy import factor
def test(src,i):
    q=Linear(src,i)
    g=q.g
    def show(n,v):
        print(n,len(v),factor(coeff(q,v,{})) if len(v)<14 else '')
    def p(rows,i,j):
        f=rows[i]
        val=q.pivot(f,j)
        show('solved '+j,val)
        q.replace({j:val})
        rows.update(q.plug(rows,{j:val}))
    q.norm()
    f=q.step(1,0)
    assert not any(f.values())
    # set U1=t
    p2=q.U[1]-g['t']
    p({'link':p2},'link','c12')
    f=q.step(2,0)
    show('U2',q.U[2])
    p(f,'M','I4')
    show('N2',f['N'])
    w=q.step(3,0)
    p(w,'N','e13')
    show('M3',w['M'])
    # M3 is B times linear constraint. Assume B != 0
    w['M']=w['M']//g['b11']
    p(w,'M','t')
    e=q.map(f['N'],t=q.U[1])
    show('N2 mod',e)
    q.replace(dict(I2=q.zero))
    for j in (4,5,6):
        f=q.step(j,0)
        for k,y in f.items():
            if y:show('row '+str(j)+k,y)
if __name__=='__main__':
    src=source()
    for i in (0,1):test(src,i)
