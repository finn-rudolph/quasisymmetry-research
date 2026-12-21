"""M296: second-order test at the second harmonic for the first-order six-row solutions.

V: solutions of sixrow_lin.py (even circle K=2, n=2,3).  Definite: solutions of def_lin2.py (K0=4, nu=1).
With t = eps*T (only positive frequencies matter at the top harmonic), K = K0(1+B t+U t^2), X or x = lam (c t+S t^2),
lam = i w.  For each row the t^2 coefficient is affine in (U,S):  a_U U + a_S S + rhs.  Six equations, two unknowns.
Reports the singular values of the 6x3 augmented matrix (rank 3 = obstructed at second order) and the relative
least-squares defect.  The first-order amplitude is normalised to max(|B|,|c|)=1.
Numerical: mpmath 80 digits, t-derivatives by central differences (h=1e-12), inputs good to about 1e-36."""
import os, sys, pickle, time
import mpmath as mp
import sympy as sp
mp.mp.dps=80
H=mp.mpf(10)**(-int(os.environ.get('SECOND_HEXP','12')))   # finite-difference step; SECOND_HEXP=9 is the step check

def series(kind,K0,nu,w):
    t,B,c,U,S=sp.symbols('t B c U S'); lam=sp.I*w
    D=lambda f: sp.expand(lam*t*sp.diff(f,t))
    tr=lambda f:(lambda g: sum(g.coeff(t,i)*t**i for i in range(3)))(sp.expand(f))
    Ks=K0*(1+B*t+U*t**2); xs=lam*(c*t+S*t**2)
    rs=tr((1-B*t+(B**2-U)*t**2)/K0)
    ps=tr(xs+D(Ks)*rs/2)
    out={}
    if kind=='V':
        Ys=tr((Ks*(D(xs)-xs**2)+rs)/2)
        out.update(K=Ks,r=rs,X=xs); pn,tn='p','t'
    else:
        k0=sp.sqrt(K0)
        ks=tr(k0*(1+B*t/2+(U/2-B**2/8)*t**2)); kis=tr((1-B*t/2+(3*B**2/8-U/2)*t**2)/k0)
        Ys=tr(Ks*(D(xs)-xs**2-nu**2*(1-tr(rs*rs)))/(2*nu))
        out.update(k=ks,ki=kis,x=xs); pn,tn='P','T'
    f,g=ps,Ys
    for i in range(9):
        out[f'{pn}{i}']=f; out[f'{tn}{i}']=g; f,g=tr(D(f)),tr(D(g))
    return out,(t,B,c,U,S)

def evaluator(R,names):
    terms=[(tuple((i,int(e)) for i,e in enumerate(m) if e),mp.mpf(int(co.p))/mp.mpf(int(co.q))) for m,co in R.to_dict().items()]
    def ev(vals):
        cache={}
        tot=mp.mpc(0)
        for mon,co in terms:
            v=co
            for i,e in mon:
                key=(i,e)
                if key not in cache: cache[key]=vals[i]**e
                v=v*cache[key]
            tot+=v
        return tot
    return ev

def test(tag,rows,names,kind,K0,nu,w,consts,Bv,cv,fixed):
    ser,(t,B,c,U,S)=series(kind,K0,nu,w)
    sc=max(abs(Bv),abs(cv)); Bv,cv=Bv/sc,cv/sc
    lams={n:sp.lambdify((t,U,S),s_.subs({B:Bv,c:cv}),'mpmath') for n,s_ in ser.items()}
    idx={n:i for i,n in enumerate(names)}
    def point(tv,Uv,Sv):
        vals=[mp.mpf(0)]*len(names)
        for n,v in fixed.items(): vals[idx[n]]=mp.mpf(v)
        for n,v in consts.items(): vals[idx[n]]=mp.mpf(v)
        for n,f in lams.items():
            if n in idx: vals[idx[n]]=mp.mpmathify(f(tv,Uv,Sv))
        return vals
    A=mp.zeros(len(rows),3); first=[]; base=[]
    for i,(key,R) in enumerate(rows.items()):
        ev=evaluator(R,names)
        g0=ev(point(mp.mpf(0),0,0)); base.append(abs(g0))
        c2={}
        for lab,(Uv,Sv) in dict(o=(0,0),U=(1,0),S=(0,1)).items():
            gp=ev(point(H,Uv,Sv)); gm=ev(point(-H,Uv,Sv))
            c2[lab]=(gp+gm-2*g0)/(2*H*H)
            if lab=='o': first.append(abs((gp-gm)/(2*H)))
        A[i,0]=c2['U']-c2['o']; A[i,1]=c2['S']-c2['o']; A[i,2]=c2['o']
    # rows are real or purely imaginary by parity: rotate each row to make it real
    for i in range(A.rows):
        big=max((A[i,j] for j in range(3)),key=abs)
        if abs(big)>0:
            ph=big/abs(big)
            for j in range(3): A[i,j]=A[i,j]/ph
    im=max(abs(mp.im(A[i,j])) for i in range(A.rows) for j in range(3)); mx=max(abs(A[i,j]) for i in range(A.rows) for j in range(3))
    Ar=mp.matrix(A.rows,3)
    for i in range(A.rows):
        nrm=max(abs(A[i,j]) for j in range(3))
        for j in range(3): Ar[i,j]=mp.re(A[i,j])/nrm        # row scaling
    sv=mp.svd_r(Ar,compute_uv=False)
    sv2=mp.svd_r(Ar[:,0:2],compute_uv=False)
    print(f'{tag}')
    print(f'   checks: max|row at base| {mp.nstr(max(base),3)}, max|first-order coefficient| {mp.nstr(max(first),3)}, max imaginary part after rotation {mp.nstr(im/mx,3)}')
    print('   singular values of the row-scaled 6x3 augmented matrix [a_U a_S rhs]:',[mp.nstr(x,6) for x in sv])
    print('   singular values of the 6x2 matrix [a_U a_S]:',[mp.nstr(x,6) for x in sv2])
    # scale-invariant measure: distance of the right side from the span of the two columns, relative to its norm
    Q_,R_=mp.qr(Ar[:,0:2]); rhs=Ar[:,2]
    proj=Q_[:,0:2]*(Q_[:,0:2].T*rhs)
    print('   relative least-squares defect |rhs - proj|/|rhs| (row-scaled):',mp.nstr(mp.norm(rhs-proj)/mp.norm(rhs),8))
    keys=list(rows.keys())
    for trip in ([0,1,2],):
        sub=mp.matrix(3,3)
        for a_,i in enumerate(trip):
            for j in range(3): sub[a_,j]=Ar[i,j]
        print(f'   determinant of rows {[keys[i] for i in trip]} (row-scaled):',mp.nstr(mp.det(sub),8))
    print('   => second-order obstruction at harmonic 2:', 'YES (rank 3)' if sv[2]>mp.mpf(10)**(-8)*sv[0] else 'NOT DETECTED',flush=True)

which=sys.argv[1] if len(sys.argv)>1 else 'both'
if which in ('V','both'):
    from swarm.X312.metric import rankone
    r,m=rankone("V"); rows=m.run(); names=r.names
    order=[(2,0),(3,2),(3,0),(4,3),(4,2),(4,0)]
    rws={k:rows[k] for k in order}
    for s in pickle.load(open(os.environ.get('V_FIRST','scratch/M296_review/v_first.pkl'),'rb')):
        n=s['n']; w=sp.sqrt(2*s['N'])
        test(f"V, even circle K=2, n={n}, e={s['consts']['e'][:14]}",rws,names,'V',sp.Integer(2),None,w,
             {k:v for k,v in s['consts'].items()},mp.mpf(s['B']),mp.mpf(s['c']),dict(I='0.25',b='1',ib='1'))
if which in ('D','both'):
    sys.path.insert(0,"swarm/X151")
    from speed import raw
    r,prev=raw(4); names=list(r.g.keys())
    rws={k:prev[k] for k in ['Q2','C32','Q3','C42','C43','Q4']}
    for s in pickle.load(open(os.environ.get('D_FIRST','scratch/M296_review/d_first.pkl'),'rb')):
        k0=sp.Rational(s['k0']); nu=sp.Rational(s['nu']); Nv=mp.mpf(s['N'])
        w=sp.Float(str(mp.sqrt(Nv)),60)
        test(f"definite, K0={k0**2}, nu={nu}, N={s['N'][:12]}",rws,names,'D',k0**2,nu,w,
             {k:v for k,v in s['consts'].items()},mp.mpf(s['B']),mp.mpf(s['c']),dict(nu=str(nu),ni=str(1/nu)))
print('done')
