from heads import *
def go(src):
    raw=norm(*src,2)
    R,S,A,U,t=s.symbols('R S A U t')
    f={k:s.expand(y.subs({x:1,p:1-R+t*A,u:S*t*A,v:S**2*t*A,h:-R+t*(A+S*U),H[1]:S*t*(A+S*U),H[2]:S**2*t*(A+S*U),g:g*(1+2*t*U)})) for k,y in raw.items()}
    m=s.Matrix([[f[k].coeff(t,1).coeff(a) for a in (A,U)] for k in 'QCMN'])
    E0=solve(f['Q'].coeff(t,0),E)
    print(E0)
    m=m.subs(E,E0)
    print(m[:3,:].applyfunc(s.factor))
    for rr,gg in [(1,g),(s.Rational(2,3),-1),(s.Rational(7,16),s.Rational(1,32)),(1,0),(s.Rational(1,2),0)]:
        print('case',rr,gg)
        mat=m.subs({R:rr,g:gg})
        dets=[]
        for j in [1,2,3]:
            a=s.factor(mat[[0,j],:].det())
            print(j,a)
            dets.append(a)
        if not gg: print('matrix',mat.applyfunc(s.factor))
        if gg==g:
            print('at S=0',mat.subs(S,0).applyfunc(s.factor))
            for i1 in (1,2):
                print('resultant',s.factor(s.resultant(dets[0],dets[i1],g)))
    # unscaled Y/k at g=0. Normalize h derivatives using g=0 decoupled C
    for rr in (1,s.Rational(1,2)):
        r0=raw['C'].subs({x:1,p:1-rr,u:0,v:0,g:0,h:S-rr,H[1]:0,H[2]:0,E:E0.subs({R:rr,g:0})})
        print('zero g',rr,s.factor(r0))
    r,F=src
    for name,f in F.items():
        print('ROW',name)
        for j,vars0 in enumerate(['a b','c d','a3 b3 c3 d3']):
            osc=delta(r,f,vars0)
            if not osc:continue
            w=dict(k=1,L=-1)
            w.update({'T'+str(a):1 for a in range(10)})
            for degree,part in group(r,osc,{x0:1 for x0 in vars0.split()}).items():
                v0=group(r,part,w)
                print(j+1,degree,'loss',dict(Q=2,C=3,M=2,N=4)[name]-max(v0),'terms',len(v0[max(v0)]))
                if name in 'MN':print(v0[max(v0)] if len(v0[max(v0)])<55 else '...')
if __name__=='__main__':
    try:go(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
