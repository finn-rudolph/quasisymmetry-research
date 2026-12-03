"""Complete real-ratio and nonreal-ratio charts for a first Jordan field at i, round axis."""

import argparse
import math
from fractions import Fraction as Q

from jordan_null import Poly, aux, compose, integrate, inverse_radius, mon, setup


class Local:
    """Laurent polynomial in the selected variables of a FLINT coefficient ring."""
    cast_base = None
    units = None
    modulus = None

    def __init__(self, f, shifts=None, extract=False):
        if self.modulus is not None:
            f = f % self.modulus
        shifts = [0]*len(self.units) if shifts is None else list(shifts)
        if f and extract:
            degrees = f.term_content().degrees()
            for j, (i, root) in enumerate(self.units):
                n = int(degrees[i])
                if n:
                    f = f // root**n
                    shifts[j] += n
        self.f = f
        self.e = tuple(shifts if f else [0]*len(self.units))

    @classmethod
    def cast(cls, x):
        return x if isinstance(x, cls) else cls(cls.cast_base(x), extract=True)

    def __bool__(self):
        return bool(self.f)

    def __add__(self, other):
        other = self.cast(other)
        if not self.f: return other
        if not other.f: return self
        acc = []
        for obj in (self,other):
            f = obj.f
            for k, (_, gen) in enumerate(self.units):
                diff = obj.e[k]-min(self.e[k],other.e[k])
                if diff: f *= gen**diff
            acc.append(f)
        return Local(acc[0]+acc[1], map(min, zip(self.e,other.e)), extract=True)

    __radd__ = __add__

    def __neg__(self): return Local(-self.f,self.e)
    def __sub__(self, other): return self + (-self.cast(other))
    def __rsub__(self, other): return self.cast(other) + (-self)

    def __mul__(self, other):
        other = self.cast(other)
        return Local(self.f*other.f, [a+b for a,b in zip(self.e,other.e)])

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        assert other.f and other.f.is_constant(), str(other.f)
        return Local(self.f/other.f,[a-b for a,b in zip(self.e,other.e)])

    def __rtruediv__(self, other): return self.cast(other)/self
    def __pow__(self, n): return Local(self.f**n,[n*a for a in self.e])


def lower(m, W, fields, u, wr, wi):
    """Original Eqs (2) for the real and imaginary amplitude and its closure."""
    ar,ai,zr,zi = fields
    R,Ri=mon(1)+mon(1,1),inverse_radius()
    tr,ur,nr=aux(W,ar,zr)
    ti,ui,ni=aux(W,ai,zi)
    ar += integrate((mon(u)-mon(wr,0,1))*Ri+ti+R*nr.dx(),-zr*Ri+wr+ui+R*nr.dy(),m-1)
    ai += integrate(-mon(wi,0,1)*Ri-tr+R*ni.dx(),-zi*Ri+wi-ur+R*ni.dy(),m-1)
    zr += (-ar.dx()-nr).hom(m-2).int_y()
    zi += (-ai.dx()-ni).hom(m-2).int_y()
    tr,ur,nr=aux(W,ar,zr)
    ti,ui,ni=aux(W,ai,zi)
    cr=(tr.dy()-ur.dx()-zi.dx()*Ri+zi*Ri*Ri+ni.dy()+Ri*wi).hom(m-2)
    ci=(ti.dy()-ui.dx()+zr.dx()*Ri-zr*Ri*Ri-nr.dy()-Ri*wr).hom(m-2)
    return [ar,ai,zr,zi],cr,ci


def trace(W): return W.dx().dx()+W.dy().dy()
def action(W,u,w): return (W.dx().dx()-W.dy().dy())*u + W.dx().dy()*(2*w)


def poisson(source, m):
    top = Poly()
    for j in range(m-1):
        i=m-2-j
        val=source.get((i,j),Poly.scalar(0))-(i+2)*(i+1)*top.get((i+2,j),Poly.scalar(0))
        top += mon(val/((j+2)*(j+1)),i,j+2)
    return top


def gs_base(W,S,V,n):
    R,Ri=mon(1)+mon(1,1),inverse_radius()
    q,r=W.dx(),W.dy()
    grad=q*q+r*r
    return (-Ri*q+compose(S,W)*(1+grad)+compose(V,W)*(R*R-1-grad)).hom(n)


def update(m, W, fields, S, V, u, wr, wi, d, extra, mixed):
    fields, cr, ci = lower(m,W,fields,u,wr,wi)
    n=m-2
    z=Poly.scalar(0)
    def at(poly,j): return poly.get((n-j,j),z)
    gs0=gs_base(W,S,V,n)
    k=n//2
    pc=mon(1) if m%2==0 else mon(2,1)
    for _ in range(k): pc*=W.hom(2)

    if mixed:
        # u=1, Im(w)=wi !=0. The imaginary closure determines every mixed
        # monomial, up to the two components of h=[x^(m-1)]Z.
        top=Poly()
        for (i,j),v in ci.items(): top+=mon(-v/(4*wi*(i+1)*(j+1)),i+1,j+1)
        whr=mon(-1/(4*wi),m-1,1)
        whi=mon(-(m-1)*d/(8*wi),m-2,2)
        re=cr+action(top,u,wr)*2
        rhr=action(whr,u,wr)*2+mon((m-1)*n*d,m-3,1)
        rhi=action(whi,u,wr)*2-mon(m-1,n)
        gs=gs0+trace(top)
        ghr,ghi=trace(whr),trace(whi)
        if m==3:
            hr,hi=extra[0],extra[1]
        else:
            hr=-at(gs,1)/at(ghr,1)
            assert not at(ghi,1) and not at(pc,1)
            if m==4:
                hi=-(at(re+2*gs,2)+hr*at(rhr+2*ghr,2)+2*extra[2]*at(pc,2))/at(rhi+2*ghi,2)
            else:
                hi=-(at(re,2)+hr*at(rhr,2))/at(rhi,2)
        top += whr*hr+whi*hi
        gs += ghr*hr+ghi*hi
        re += rhr*hr+rhi*hi
        if m==3: prof=at(re-2*gs,0)/(2*at(pc,0))
        elif m==4: prof=extra[2]
        elif m%2: prof=-at(gs,n-1)/at(pc,n-1)
        else: prof=-at(re+2*gs,n)/(2*at(pc,n))
        gs += pc*prof
        top+=mon(-at(gs,0)/(m*(m-1)),m)+mon(-at(gs,n)/(m*(m-1)),0,m)
        re+=mon(-2*at(gs,0),n)+mon(2*at(gs,n),0,n)
        gs+=mon(-at(gs,0),n)+mon(-at(gs,n),0,n)
        defects=[("real",re),("gs",gs)]
    else:
        # u,w real with u²+w²=1.  The imaginary closure has just two
        # fresh columns, supported in distinct slots.
        hr=-at(ci,0)/(m-1)
        hi=-at(ci,1)/((m-1)*n*d)
        ci+=mon((m-1)*hr,n)+mon((m-1)*n*d*hi,n-1,1)
        cr+=mon(-(m-1)*hi,n)+mon((m-1)*n*d*hr,n-1,1)
        top=poisson(-gs0,m)
        wp=poisson(-pc,m)
        re=cr+action(top,u,wr)*2
        if m==3: prof=extra[0]
        elif m==4: prof=extra[1]
        else:
            # Choose a row combination of the Laplacian to give a scalar
            # multiple of u²+w² for the profile column, also at u=0.
            lap=trace(re)
            e=2 if m%2 else 1
            ca=-2*e*(d/2)**k*(n*(n-1)-2*k)
            cb=-2*e*(d/2)**k*4*k*(n-2)
            prof=-u*lap.get((n-2,0),z)/ca-wr*lap.get((n-3,1),z)/cb
        top+=wp*prof
        re+=action(wp,u,wr)*(2*prof)
        fx=-(u*at(re,0)-wr*at(re,1)/n)/(4*m*(m-1))
        fy=-(wr*at(re,0)+u*at(re,1)/n)/(4*m*(m-1))
        harm=Poly()
        for j in range(m+1): harm+=mon((fx if j%2==0 else fy)*((-1)**(j//2)*math.comb(m,j)),m-j,j)
        top+=harm
        re+=action(harm,u,wr)*2
        defects=[("imag",ci),("real",re)]
    (S if m%2==0 else V)[k]=prof
    fields[2]+=mon(hr,m-1)
    fields[3]+=mon(hi,m-1)
    rows=[(m,label,j,v) for label,pol in defects for (_,j),v in sorted(pol.items()) if v]
    return W+top,fields,rows


def build(n,cast,d,u,wr,wi,extra,mixed,auto_s=False):
    Poly.scalar=staticmethod(cast)
    Poly.degree=n
    W=mon(d/2,2)+mon(d/2,0,2)
    fields=[mon(u,1)+mon(wr,0,1),mon(wi,0,1),mon(wr,1)-mon(u,0,1),mon(wi,1)]
    S=[cast(0)]*n; V=S.copy(); S[0]=-2*d
    out=[]
    for m in range(3,n+1):
        Poly.degree=m
        if auto_s and m==4:
            scores=[]
            for trial in [cast(0),cast(1)]:
                _,_,trial_rows=update(m,W,fields,list(S),list(V),u,wr,wi,d,
                                      [extra[0],extra[1],trial],True)
                scores.append(next((v for _,label,j,v in trial_rows if label=="real" and j==0),cast(0)))
            extra=[extra[0],extra[1],-scores[0]/(scores[1]-scores[0])]
        W,fields,rows=update(m,W,fields,S,V,u,wr,wi,d,extra,mixed)
        out.extend(rows)
    return W,fields,S,V,out


def direct(n,u,wr,wi,result):
    W,(ar,ai,zr,zi),S,V,rows=result
    Poly.degree=n+2
    R,Ri=mon(1)+mon(1,1),inverse_radius()
    tr,ur,nr=aux(W,ar,zr); ti,ui,ni=aux(W,ai,zi)
    br=R*ni-ai+mon(wi/2,0,1)
    bi=ar+mon(u/2)-mon(wr/2,0,1)-R*nr
    srr=br.dx()-br*Ri-ai*Ri-mon(wi/2,0,1)*Ri-tr
    sri=bi.dx()-bi*Ri+ar*Ri+(mon(-u/2)+mon(wr/2,0,1))*Ri-ti
    szr=br.dy()-zi*Ri+wi/2-ur
    szi=bi.dy()+zr*Ri-wr/2-ui
    target={key:Poly({(m-2-j,j):v for m,kind,j,v in rows if kind==key and v})
            for key in ["real","imag","gs"]}
    q,r=W.dx(),W.dy(); sl=q*q+r*r
    gs=trace(W)-q*Ri+compose(S,W)*(1+sl)+compose(V,W)*(R*R-1-sl)
    assert not (gs.tr(n-2)-target["gs"])
    assert not ((srr.dy()-szr.dx()).tr(n-2)+target["real"])
    assert not ((sri.dy()-szi.dx()).tr(n-2)+target["imag"])
    assert not (ar.dx()+zr.dy()+nr).tr(n-2)
    assert not (ai.dx()+zi.dy()+ni).tr(n-2)


def main():
    par=argparse.ArgumentParser()
    par.add_argument("chart",choices=["mixed","aligned"])
    par.add_argument("--n",type=int,default=7)
    par.add_argument("--p",type=int,default=0)
    for key in ["d","u","r","t"]: par.add_argument("--"+key,type=Q)
    par.add_argument("--std",action="store_true")
    par.add_argument("--low",action="store_true",help="print the first three universal equations")
    par.add_argument("--secs",type=int,default=8)
    opts=par.parse_args(); mixed=opts.chart=="mixed"
    names=(["r","t","d","j","h","s"] if mixed else ["u","r","d","v","s"])
    fixed={k:getattr(opts,k) for k in list(names) if k in ["d","u","r","t"] and getattr(opts,k) is not None}
    names=[k for k in names if k not in fixed]
    basic,roots=setup(names,opts.p)
    Local.cast_base=staticmethod(basic)
    Local.units=[(i,roots[i]) for i,k in enumerate(names) if k in ["d","t"]]
    raw_values=dict(zip(names,roots)) | {k:basic(v) for k,v in fixed.items()}
    circle=None if mixed else raw_values["u"]**2+raw_values["r"]**2-1
    Local.modulus=circle if circle else None
    cast=Local.cast
    vals=dict(zip(names,map(cast,roots))) | {k:cast(v) for k,v in fixed.items()}
    u=cast(1) if mixed else vals["u"]
    wr=vals["r"]; wi=vals["t"] if mixed else cast(0)
    extra=([vals[k] for k in ["j","h","s"]] if mixed else [vals[k] for k in ["v","s"]])
    W,fields,S,V,rows=build(opts.n,cast,vals["d"],u,wr,wi,extra,mixed)
    point={"d":Q(2),"u":Q(3,5),"r":Q(4,5),"t":Q(3),"v":Q(-2),"s":Q(4),"j":Q(1),"h":Q(3)} | fixed
    if not mixed and point["u"]**2+point["r"]**2!=1:
        raise ValueError("fixed real strain projection must permit the test unit-circle point")
    args=[point[k] for k in (["j","h","s"] if mixed else ["v","s"])]
    test=build(opts.n,Q,point["d"],Q(1) if mixed else point["u"],point["r"],point["t"] if mixed else Q(0),args,mixed)
    direct(opts.n,Q(1) if mixed else point["u"],point["r"],point["t"] if mixed else Q(0),test)
    ref={(m,l,j):v for m,l,j,v in test[-1] if v}
    # FLINT substitution accepts ordinary integers over Fp or fmpq over Q.
    if opts.p:
        poly_point={k:x.numerator*pow(x.denominator,-1,opts.p)%opts.p for k,x in point.items() if k in names}
    else:
        from flint import fmpq
        poly_point={k:fmpq(x.numerator,x.denominator) for k,x in point.items() if k in names}
    polys=[]
    print('direct original Jordan equations and GS: PASS, through',opts.n-2,flush=True)
    for m,l,j,val in rows:
        scale=Q(1)
        for (i,_),e in zip(Local.units,val.e): scale*=point[names[i]]**e
        assert val.f.subs(poly_point)==basic(ref.get((m,l,j),0)/scale)
        polys.append(val.f)
        print(m,l,j,len(val.f),int(val.f.total_degree()),flush=True)
        if opts.low and m<=4: print(val.f.factor(),flush=True)
    if opts.std:
        from qslib import singular
        guard=V[0].f
        for i,_ in Local.units: guard*=roots[i]
        ss=singular.ring(opts.p,names+["inv"],name="jring")+singular.ideal(polys)
        if circle: ss+="I=I,"+singular.poly(circle)+";"
        ss+="I=I,inv*("+singular.poly(guard)+")-1; ideal G=std(I);"+singular.emit("G","G")
        ans=singular.run(ss,timeout=opts.secs,max_rss_gb=1.5)
        print(ans.summary(),flush=True)
        if not ans.ok:
            print('UNFINISHED: no basis returned',str(ans.error_lines[:3])[:400]);raise SystemExit(3)
        print('basis',ans.value('G'),flush=True)
    print('PASS',flush=True)


if __name__=="__main__": main()
