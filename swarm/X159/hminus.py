"""Rank defects at d=-3/4."""
from hfull import *
from hproj import combine
from hproj import basis

def rows(q,depth,count=7,mp=None):
    if mp is None:mp={'y':1}
    h=[f.subs(mp) for f in jets(q,count,depth=depth)]
    mat=[]
    for f in h:
        l=q.cut(f,1)
        mat.append([l.derivative(q.idx[k]) for k in q.cols])
    return h,mat
def ratm(mat):
    mo=sorted({(k,tuple(m)) for r in mat for k,v in enumerate(r) for m in v.to_dict()})
    L=sp.Matrix([[sp.Rational(str(r[k].to_dict().get(m,0))) for k,m in mo] for r in mat])
    return L,mo
def rank(q,mat):
    L,mo=ratm(mat)
    piv=L.rref()[1]
    info=[(q.cols[mo[i][0]],str(q.ctx.from_dict({mo[i][1]:1}))) for i in piv]
    print('cols',L.shape,'rank',len(piv),'piv',info)
    A=L[:,piv]
    j=A.T.rref()[1]
    P=sp.eye(L.rows)-A*A[j,:].inv()*sp.eye(L.rows)[j,:]
    return P
def run():
    q=fullnormal(setup(),2,val=fmpq(-3,4))
    g=q.g
    v,z=g['v'],g['z']
    h,mat=rows(q,2)
    P=rank(q,mat)
    Z=basis(q,combine(q,P,[q.map(f,a=-5*v/4,b=3*v/4,s=3*v/16,u=v,K=8*z*v/3,c=q.zero) for f in h]))
    print('projected',Z)
    assert v*v*z in Z
    # Direction on H2 at finite inverse curvature.
    r=sp.symbols('m')
    for k,f in zip(q.cols,mat[0]):
        print(k,f)
if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

