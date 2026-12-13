from hnormal import *
def main(fam=2,N=8,pt=1):
    q=Normal()
    q.prepare(fam,1,True)
    F=list(q.iterate(N))
    M=q.matrix(F,sp.Rational(pt),extra={'m':0} if fam==2 else {})
    d=sp.Symbol("d")
    print(q.cols,flush=True)
    if fam==1:
        print('all',M.nullspace(),flush=True)
        print('first5 det',M.extract(range(5),[0,1,2,3,5]).det(method='domain-ge'),flush=True)
        return
    V=M[:,:-1]
    dets=[]
    for n in range(4,N+1):
        R=V[[0,1,2,3,n],:5]
        z=sp.factor(R.det(method='domain-ge'))
        dets.append(z)
        print(n,z,flush=True)
    print('gcd',sp.factor(sp.gcd_list(dets)),flush=True)
    if dets[0]:
        vals=V[:5,:5].inv(method='DM')*(-V[:5,5])
        for h in vals:print('sol',sp.factor(h))
        print('g',sp.factor(vals[3]**2-vals[4]**2))
        print('ker?',(V[:,:5]*vals+V[:,5:6]).applyfunc(sp.cancel))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
