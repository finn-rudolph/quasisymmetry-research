"""Leading derivative of the normalized first mixed row on a rational tie."""
from math import gcd
from irregular_weight import *

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--low-only",action="store_true")
    ap.add_argument("--max-e",type=int,default=23)
    args=ap.parse_args()
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    o=V["omF"];h=V["hF"];g=V["omG"]
    counts={}
    for e in range(3,args.max_e+1):
        for p in range(2,e):
            for m in range(1,p):
                if gcd(gcd(e,p),m)>1:continue
                for four,test in [(False,2*(p-m)==e),(True,2*p==e+m and 2*m!=e)]:
                    if not test:continue
                    if args.low_only and not (four and 2*m<e):continue
                    if not four:
                        root=(4-o)*X**2;init=3*p-3*m
                    elif 2*m<e:
                        root=-(2*s+fmpq(3,2)*h*g)*X;init=3*p-2*m
                    else:
                        root=-(720*s+480*h*g)*X/302;init=e+3*p-4*m
                    extra=p-m
                    cap=max(init+extra,3*p-m if four and 2*m<e else 0)
                    ray=Ray(e,p,m,four,cap)
                    pp=ray.raw(pol,3)
                    mm=ray.raw(mix,3) if four and 2*m<e else {}
                    ray.cap=max(extra,cap-min(k for k,fac in pp),cap-min((k for k,fac in mm),default=cap))
                    A,B=ray.solve(ray.raw(c,1),ray.raw(w,2))
                    ray.cap=cap
                    pf,mf=ray.eval([pp,mm],A,B)
                    assert min(pf)==init
                    ray.cap=extra
                    q=ray.E({k-init:v for k,v in pf.items()},A,B,0)
                    kk=min(q);co=q[kk]
                    def red(f):
                        out=zero
                        for ex,cf in f.terms():
                            ee=list(map(int,ex));power,ee[3]=divmod(ee[3],2)
                            out+=C.from_dict({tuple(ee):cf})*root**power
                        return out
                    answer=red(co)
                    if not four:
                        assert answer==170*X**4*(o-4)**2
                        label="omega_F different from 4"
                    elif 2*m>e:
                        assert answer==fmpq(32640,151)*X**5*(2*h*g+3*s)
                        label="omega_F=4 with m>1/2"
                    else:
                        assert answer==-2*X**3*h*g
                        label="omega_F=4 with m<1/2"
                        L=V["lGG"]+g**2
                        cubic=3*V["lGG"]*g+V["mGGG"]+g**3
                        T=6*V["lFG"]*g+13*L+3*V["mFGG"]
                        assert min(mf)==3*p-3*m and mf[min(mf)]==4*b*X**3*cubic
                        def freeze(**params):
                            env={**V,**params}
                            vals={k:p0 for k,vv in mf.items() if (p0:=vv.compose(*(env[k] for k in VARS)))}
                            k=min(vals);return k,red(vals[k])
                        U={"mGGG":-3*V["lGG"]*g-g**3}
                        k0,co=freeze(**U)
                        assert k0==3*p-2*m and co==4*b*X**2*T
                        U["mFGG"]=-2*V["lFG"]*g-fmpq(13,3)*L
                        k0,co=freeze(**U)
                        if 3*m<=e:
                            assert k0==3*p-m and co.derivative(2)==8*X*s
                        else:
                            assert k0==3*p+e-4*m and co==44*X**4*b*L
                            k0,co=freeze(lGG=-g**2,mGGG=2*g**3,mFGG=-2*V["lFG"]*g)
                            assert co==4*X**2*z*(43*h*g+55*s),(e,p,m,co)
                    counts[label]=counts.get(label,0)+1
    print("Eliminated primitive tie directions",counts,flush=True)
    print("EXIT 0")
if __name__=="__main__":main()
