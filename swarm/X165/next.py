from probe import *
def high(r,f):
    F=r.red(f['C']-3*r.g['T0']*f['Q']/2)
    keys={}
    for m,wt in F.to_dict().items():
        k=m[r.idx['k']]-m[r.idx['L']]+2*sum(m[r.idx['T'+str(j)]] for j in range(6))
        h=sum((m[r.idx['P'+str(j)]]+m[r.idx['T'+str(j)]])*(1+j) for j in range(6))
        keys.setdefault((k,h),dict())[m]=wt
    for (k,h) in sorted(keys):
        if k>=6 and h>=4 or h>=5: print('k h',k,h,r.R.from_dict(keys[(k,h)]))
def slow(src):
    raw=head(*src,2)
    t,Z,L,K=s.symbols('e Z L K')
    # g small, expansion at X=1, g=eps, U=3g+Zg^2, h=-1+18g+L g^2, h'=18*30g^2,
    # G'=2G(h+1-U)=30G^2
    at={x:1,p:3*t+Z*t**2,h:-1+18*t+L*t**2,g:t,E:-s.S.Half,B:0,F:0,C:s.S.One/6}
    for j in range(1,3):
        at[P[j]]=90*t**2 if j==1 else 0
        at[H[j]]=540*t**2 if j==1 else 0
    eq={}
    for name,poly in raw.items():
        pol=s.expand(poly.subs(at))
        print(name,pol.coeff(t,0),pol.coeff(t,1))
        eq[name]=s.factor(pol.coeff(t,2))
    print('res',eq)
    print('sol',s.solve(list(eq.values()),(Z,L,d)))
if __name__=='__main__':
    try:
        src=build()
        high(*src)
        slow(src)
        print('done')
    except Exception:traceback.print_exc();raise SystemExit(3)
