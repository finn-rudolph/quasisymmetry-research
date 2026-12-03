"""Exact elimination in squared strength, using determinantal minors of each parity block."""
from time import monotonic
from flint import fmpq_poly as QP
from solovev_plane import data,pencil,sparse
from solovev_blocks import all_minors,split,shape_coords,numeric_rank

x=QP([0,1])
def as_univariate(f):
    dd=f.to_dict()
    assert all(i==0 for i,j in dd)
    return QP([dd.get((0,k),0) for k in range(1+max((j for i,j in dd),default=0))])

def only_physical(f):
    if not f:return f
    for guard in (x,x-4):
        while True:
            v,r=divmod(f,guard)
            if r:break
            f=v
    return f/f.leading_coefficient()

def gcd_on_fibre(gens, fac):
    """gcd in (Q[c]/(fac))[a]; return degree, -1 means all vanish."""
    polys=[]
    for f in gens:
        maxd=f.degrees()
        pol=[QP([f[i,j] for j in range(maxd[1]+1)])%fac for i in range(maxd[0]+1)]
        while pol and not pol[-1]:pol.pop()
        if pol:polys.append(pol)
    def normalize(poly):
        g,v,_=poly[-1].xgcd(fac)
        assert g.degree()==0
        inv=(v/g[0])%fac
        return [w*inv%fac for w in poly]
    def rem(A,B):
        A=A[:]
        while len(A)>=len(B):
            c=A[-1]
            shift=len(A)-len(B)
            for j,w in enumerate(B):
                A[j+shift]=(A[j+shift]-c*w)%fac
            while A and not A[-1]:A.pop()
        return A
    if not polys:return -1,None
    D=normalize(polys[0])
    for f in polys[1:]:
        E=normalize(f)
        while E:
            D,E=E,rem(D,E)
            if E:E=normalize(E)
        if len(D)==1:break
    return len(D)-1,D

def handle(gens):
    start=monotonic()
    G=None
    bydeg=sorted(gens,key=lambda f:(f.degrees()[0],f.total_degree(),len(f)))
    # Vary both polynomials; a common x-root of all pairwise resultants is necessary.
    for j in range(1,len(bydeg)):
        for i in (0,j-1) if j>=3 else range(j):
            p,q=bydeg[i],bydeg[j]
            r=as_univariate(p.resultant(q,0))
            if not r:continue
            r=only_physical(r)
            G=r if G is None else G.gcd(r)
            print('pair',i,j,'resultant degree',r.degree(),'gcd degree',G.degree(),'seconds',round(monotonic()-start,2),flush=True)
            if G.degree()==0:return True
        if G is not None and G.degree()<=40:
            fs=[h for h,e in G.factor()[1]]
            good=True
            for h in fs:
                deg,dd=gcd_on_fibre(gens,h)
                if deg>0 and all(not z for z in dd[:-1]):
                    print('fibre common root a=0 only at',h,flush=True)
                    continue
                if deg:
                    print('unexcluded',h,'fibre degree',deg,'polynomial',dd,flush=True)
                    good=False
                else:
                    print('fibre cleared',h,flush=True)
            return good
    return False

if __name__=='__main__':
    rows,cols=pencil.matrix(data())
    done,mat=sparse(rows,cols-23)
    total=done
    for k,M in enumerate(split(mat)):
        need=numeric_rank(M)
        gs=all_minors(M,need)
        print('block',k,'size',len(M),len(M[0]),'required',need,'minors',len(gs),flush=True)
        if handle([shape_coords(f) for f in gs]):total+=need
    if total!=cols-23:
        print('Unexcluded fibres remain.',flush=True);raise SystemExit(3)
    print('PASS for a*c*(c-4a)!=0.',flush=True)
