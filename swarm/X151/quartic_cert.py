"""Arbitrary transported fourth-degree beta on both P5 families.
Derive changes from X87 E1--E5 itself, then verify all required coefficients.
"""
from ellipse_cert import build, unit, full
from quartic_half import tests
from swarm.X87.boozer import AxisRing,Geometry,Sources
def forced(mult):
    r=AxisRing(["w","L","omi","k","om","A","p2","q2","p4","q4"])
    g=r.g
    w,L,oi,k,o,A=(g[s] for s in ("w","L","omi","k","om","A"))
    r.rules=[w*w-o**2*(2*A-k*k-L*L),L*k-1,oi*o-1]
    r.derivatives.update(w=o**2*(-k+L**3),k=w,L=-L**2*w)
    r.k,r.ki,r.nu,r.ni=k,L,mult*o,oi/mult
    r.sigma=L*w*oi
    r.tau=g["I2"]+(1-mult)*o*A-o*L**2
    h=Sources(r)
    a=k**2-A
    b=-k*w*oi
    assert r.red(a*a+b*b-A*A+1)==0
    assert r.D(a)==r.red(-2*o*b) and r.D(b)==r.red(2*o*a)
    extra=r.zero
    z={}
    for m in (2,4):
        c,s=r.one,r.zero
        for i in range(m*mult//2):
            c,s=r.red(a*c-b*s),r.red(a*s+b*c)
        x=g["p"+str(m)]*c-g["q"+str(m)]*s
        y=g["p"+str(m)]*s+g["q"+str(m)]*c
        assert r.D(x)==r.red(-m*r.nu*y) and r.D(y)==r.red(m*r.nu*x)
        C,S=r.one,r.zero
        for j in range(m):
            C,S=C*r.u-S*r.v,C*r.v+S*r.u
        extra=extra+(x*C+y*S)*r.q**((4-m)//2)
        z[m]=y
    assert r.mean(extra,4)==0
    assert r.red(r.D(extra)+r.nu*r.angle(extra))==0
    assert h.S[0]==1
    h.beta[4]=h.beta[4]+extra
    h.betaS[4]=h.betaS[4]+extra
    assert r.red(sum(h.beta[j]*h.S[4-j] for j in range(5))-h.betaS[4])==0
    geo=Geometry(r,h)
    geo.first()
    rows={}
    for level in range(2,6):rows.update(geo.level(level))
    return r,rows,z

def check(mult,base):
    r,rows,z=forced(mult)
    e=r.g
    w,L,oi,k,o,A=(e[s] for s in ("w","L","omi","k","om","A"))
    mute={name:0 for name in ("p2","q2","p4","q4")}
    # Compare all polynomial coefficients against the particular branch.
    extra={}
    count=0
    for nm,p in rows.items():
        raw=p.subs(mute)
        # Embed the original Laurent rows into the expanded ring.
        orig=r.zero
        for (key,j,l),poly in base.raw.items():
            if nm!=key:continue
            assert poly.degrees()[base.idx['Ai']]<=0
            h=poly.compose(*[e.get(t,r.zero) for t in base.names],ctx=r.ctx)
            orig+=h*w**l*(k**j if j>=0 else L**(-j))
            count+=1
        assert raw==orig
        diff=p-raw
        if nm not in ('Q5','C52','C53','C54'):assert not diff
        else:extra[nm]=diff
    assert count==len(base.raw)
    print('matched particular coefficients',mult,count,flush=True)
    assert extra['C52']==-4*z[4]
    j=2*mult
    assert all(a+l<2*j for (key,a,l),p in base.eqs.items() if key=='C52')
    assert all(extra['C52'].degrees()[r.idx[name]]<=0 for name in ('p2','q2'))
    def coeff(p,j,l):
        y=r.zero
        for mon,b in p.to_dict().items():
            if mon[r.idx["k"]]-mon[r.idx["L"]]!=j or mon[r.idx["w"]]!=l:continue
            exp=list(mon)
            for t in ['k','L','w']:exp[r.idx[t]]=0
            y+=r.ctx.from_dict({tuple(exp):b})
        return y
    a=coeff(extra['C52'],2*j,0)
    b=coeff(extra['C52'],2*j-1,1)
    print('C52 top',j,a,b,flush=True)
    assert a==-4*2**(j-1)*e['q4'] and b==4*2**(j-1)*oi*e['p4']
    p={key:h.subs(dict(p4=0,q4=0)) for key,h in extra.items()}
    f=-z[2]/3
    df=r.red(r.ni*r.D(f))
    assert p['C52']==0 and p['C53']==df and p['C54']==f
    assert p['Q5']==r.red(-8*r.nu*f+2*(mult-1)*L*w*df)
    if mult==1:
        u=coeff(p['C54'],2,0)
        x=coeff(p['C54'],0,0)
        d=coeff(p['C53'],1,1)
        print('full left vector shift in 4A times the unscaled combination',-A*o*d+2*x+4*A*u,flush=True)
        assert not r.red(-A*o*d+2*x+4*A*u)
        assert not coeff(p['Q5'],-4,0)
    else:
        assert not coeff(p['C52'],4,0)

def main():
    a=build(1)
    check(1,a)
    unit(**full(a))
    b=build(2)
    check(2,b)
    tests(b)
    print("QUARTIC_BETA_NO_MOVING_GERM",flush=True)
if __name__=='__main__':main()
