"""When k^2 T tends to zero, rule out smaller poles of T.
Use R=p+JT, q=p-JT, and u=lim x/(J n h).
"""
from zero_norm import J,n,sy,coeff,env0,R,Z,a,D
from signed import raw,group,weights
from b0_special import main as special

def shifted(r,f):
    return r.red(f.compose(*[r.g[t] if t!="s" else r.g["s"]-2*r.g["J"]*r.nu*r.ki**2 for t in r.names]))
def initial(r,F):
    g=r.g
    # reuse P_j names for R_j
    env={**g,**{f'P{j}':(g[f'P{j}']+g[f'q{j}'])/2 for j in range(11)}}
    return [F[k].compose(*[env[t] for t in r.names]) for k in ("Q2","C32","Q3")]

def output(r,H,u,cut):
    env=env0()
    env["s"]=(-2*J*n if cut==2 else 2*J*n*R/a) if u==-1 else sy.Symbol("S")
    pp=J*n*R
    qq=J*n*Z
    for j in range(11):
        env[f'P{j}']=pp
        env[f'q{j}']=qq
        pp*=(a+2*j)*J*n*u
        qq*=-(cut-2*j)*J*n*u
    res=[]
    for j,f in enumerate(H):
        for t in [0,2,1]:
            w=weights(2 if cut==2 else t if u==-1 else 0,t,-cut,2)
            p=group(r,f,**w)
            assert max(p)==t+4-cut+[0,2,6][j]
        h=coeff(r,p[max(p)],env)
        res.append(h)
    return res

def last(fs,u):
    I,B,S,pp,h,g=sy.symbols("I2 b11 S pp b02 b20")
    W=sy.Symbol("W")
    extra=J*(I**2-3*J*B)*S/n if u==1 else 0
    p=[sy.cancel(z.subs({pp:2*h-4*g-D-extra,Z:W/n**2})/(R*n**(i+2))) for i,z in enumerate(fs)]
    M,y=sy.linear_eq_to_matrix(p,[W,D])
    mat=M.row_join(y)
    assert all(z.free_symbols.issubset({a}) for z in mat)
    det=sy.factor(mat.det())
    print("u",u,"matrix",mat,flush=True)
    print("det",det,flush=True)
    if u==1:
        assert sy.Poly(sy.fraction(det)[0],a).ground_roots()=={0:1,2:2}
    else:
        assert sy.Poly(sy.fraction(det)[0],a).ground_roots()=={-2:1,1:1,4:1}
        sol=sy.solve([f.subs(a,1) for f in p],(W,D))
        print("at a=1",sol,flush=True)
        assert sol=={W:-sy.S.One/84,D:0}

def main():
    ring,F=raw()
    H=initial(ring,F)
    a2=output(ring,H[:2],-1,2)
    B,I,K=sy.symbols('b11 I2 K')
    a2=[sy.expand(z).subs(I**2,K+3*J*B) for z in a2]
    M,y=sy.linear_eq_to_matrix(a2,[K,Z])
    assert not any(y)
    det=sy.factor(M.det())
    print('u=-1, q=O(k^2) determinant',det,flush=True)
    assert sy.Poly(det,a).ground_roots()=={-2:1}
    Hminus=[shifted(ring,f.subs(dict(I2=0,b11=0))) for f in H]
    last(output(ring,Hminus,-1,4),-1)
    last(output(ring,H,1,4),1)
    special()
    print('EXACT_SMALL_RESIDUE_CHECK_PASS')
if __name__=='__main__':main()
