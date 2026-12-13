"""Match X151's fourth-order extension to all ten actual disk equations.

Start with the X162 variable-transform reconstruction and add its computed
degree-four change to the terminal rows. The X87 exporter used by X151
instead inserts the free harmonic before solving the fifth shape. This
check leaves both shear coefficients and c03 free, as in the local theorem.
"""
import traceback
import cartesian as src


def test():
    rows = src.raw(top=5,plateau=False)
    a,b,c,d = [src.g[s] for s in ("a4","b4","c4","d4")]
    changes = dict(Q5=(4*src.p*(a+4*c)+8*src.n*(b+5*d))/3,
                   C52=-4*d,C53=(-2*a+8*c)/3,C54=(-b+2*d)/3)
    for name,val in changes.items():
        rows[name]+=val
    print("Variable-transform equations plus quartic increments",len(rows),flush=True)

    from swarm.X87.boozer import AxisRing,Geometry,Sources
    axes = ["k","ki","nu","ni","x"]+[s+str(i) for s in "PT" for i in range(13)]
    axes += ["a4","b4","c4","d4"]
    r = AxisRing(axes)
    g = r.g
    k,h,n,z,x,p,Y = [g[s] for s in "k ki nu ni x P0 T0".split()]
    r.k,r.ki,r.nu,r.ni = k,h,n,z
    r.rules = [k*h-1,n*z-1]
    r.sigma,r.tau = -x*z,Y+g["I2"]-n*h*h
    r.derivatives.update(k=k*(p-x),ki=h*(x-p),
                         x=n*n*(1+r.sigma*r.sigma+h**4)+2*n*h*h*(r.tau-g["I2"]))
    for s in "PT":
        for i in range(12):
            r.derivatives[s+str(i)]=g[s+str(i+1)]
        r.last_jets.append(s+"12")
    for m,a,b in [(2,"a4","b4"),(4,"c4","d4")]:
        r.derivatives[a],r.derivatives[b]=-m*n*g[b],m*n*g[a]

    # The derivative must commute with setting all lower amplitudes zero.
    missing={s for s in src.names if s not in g}
    assert missing==set(src.osc)
    mp=[g.get(name,r.zero) for name in src.names]
    for name,w in zip(src.names,mp):
        if name not in {"P12","T12"}:
            assert not r.red(r.D(w)-src.D(src.g[name]).compose(*mp)),name
    rhs=Sources(r)
    co=r.u**2-r.v**2
    si=2*r.u*r.v
    add=(g["a4"]*co+g["b4"]*si)*r.q + g["c4"]*(co**2-si**2)+2*g["d4"]*co*si
    assert r.mean(add,4)==0 and r.red(r.D(add)+n*r.angle(add))==0
    assert rhs.S[0]==1
    # Among all source coefficients used through m=5, only betaS[4]
    # changes, since lower degrees of the transported difference vanish.
    rhs.beta[4]+=add
    rhs.betaS[4]+=add
    field=Geometry(r,rhs)
    field.first()
    for m in range(2,6):
        for name,ref in field.level(m).items():
            f=rows.pop(name)
            assert all(not f.derivative(s) for s in missing)
            diff=f.compose(*mp)-ref
            print(name,"terms",len(ref),"residual",len(diff),flush=True)
            assert not diff
    assert not rows
    print("PASS. X87/X151 all ten rows with both quartic modes and transform jets.")


if __name__=="__main__":
    try:
        test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
