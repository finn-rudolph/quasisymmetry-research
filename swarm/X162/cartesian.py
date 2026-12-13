"""X162. Independent real disk equations for the first-pair review.

Evaluate the four pairings via W^2, the Euler projection, the angular
projection and the area determinant using W in its last slot. Cartesian
polynomials throughout. No lane imports for the derivation. X151's
published differential combinations define four reduced rows and up to
two additional controls. The same disk also supports all ten equations.
"""
from functools import lru_cache
from pathlib import Path
import re
import traceback
from flint import fmpq_mpoly_ctx, fmpq_mpoly

osc = "a b c d a3 b3 c3 d3".split()
profiles = ("b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2").split()
higher = "c03 g50 g41 g32 g23 g14 g05 I6 pp4 j2 j4 a4 b4 c4 d4".split()
higher += [s+str(i) for s in "PT" for i in range(10,13)]
names = ("u v k ki nu ni x".split() + [f"{s}{i}" for s in "PT" for i in range(10)]
         + osc + profiles + higher)
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero, one = ring.constant(0), ring.constant(1)
u, v, k, ki, n, ni, x = ring.gens()[:7]
q = u*u + v*v
p, y0 = g["P0"], g["T0"]
tau = y0 + g["I2"] - n*ki**2
rates = {"k": k*(p-x), "ki":ki*(x-p), "x":x*x+n*n*(1-ki**4)+2*n*y0*ki**2}
for s in "PT":
    for i in range(12):
        rates[f"{s}{i}"] = g[f"{s}{i+1}"]
for a,b,m in [("a","b",1),("c","d",2),("a3","b3",1),("c3","d3",3),
              ("a4","b4",2),("c4","d4",4)]:
    rates[a], rates[b] = -m*n*g[b], m*n*g[a]


def red(f):
    return (f % (k*ki-1)) % (n*ni-1)


def D(f):
    assert not (f.derivative("T12") or f.derivative("P12"))
    deg = dict(zip(names,f.degrees()))
    return red(sum((f.derivative(s)*v0 for s,v0 in rates.items() if deg[s]>0),zero))


def R(f):
    return u*f.derivative("v") - v*f.derivative("u")


def coeff(f,m,j):
    # [u^(m-j)v^j] by dehomogenization only at final extraction.
    assert 0 <= j <= m
    h = f.subs({"u":1})
    for i in range(1,j+1):
        h = h.derivative("v")/i
    return h.subs({"v":0})


def convolution(s,t,m):
    return red(sum((w*t[m-i] for i,w in s.items() if m-i in t),zero))


def data(top,plateau):
    assert top in (4,5)
    b = {0:one,1:u}
    for m,prefix in zip(range(2,top+1),"bceg"):
        b[m] = sum((u**(m-i)*v**i*g[f"{prefix}{m-i}{i}"] for i in range(m+1)
                    if not (plateau and m==3 and i==3)),zero)
    # Invert b^2 by a finite binomial sum.
    U = {i:b[i] for i in range(1,top+1)}
    inv = {i:zero for i in U}
    inv[0] = one
    power = {0:one}
    for j in range(1,top+1):
        power = {i:convolution(power,U,i) for i in range(j,top+1)}
        for i,z in power.items():
            inv[i] += (-1)**j*(j+1)*z
    b2 = {i:convolution(b,b,i) for i in range(top+1)}
    assert [convolution(b2,inv,i) for i in range(top+1)] == [one]+[zero]*top

    j2,j4 = (zero,zero) if plateau else (g["j2"],g["j4"])
    om = {0:n,2:j2*q,4:j4*q*q}
    I = {2:g["I2"]*q,4:g["I4"]*q*q,6:g["I6"]*q**3}
    pp,pp2,pp4 = g["pp"],g["pp2"],g["pp4"]
    H = {0:one,2:-pp*q/2}
    s2 = convolution(inv,H,2)
    mean2 = (coeff(s2,2,0)+coeff(s2,2,2))/2
    # H = G + omega I, H_psi = -p_psi <S> + omega_psi I
    H[4] = (2*j2*g["I2"]-pp*mean2-pp2)*q**2/4
    S = {j:convolution(inv,H,j) for j in range(top+1)}
    mean4 = (3*coeff(S[4],4,0)+coeff(S[4],4,2)+3*coeff(S[4],4,4))/8
    H[6] = (2*j2*g["I4"]+4*j4*g["I2"]-pp*mean4-pp2*mean2-pp4)*q**3/6
    G = {i:red(h0-convolution(om,I,i)) for i,h0 in H.items()}
    ker = {1:g['a']*u+g['b']*v,
           2:g['c']*(u*u-v*v)+2*g['d']*u*v,
           3:q*(g['a3']*u+g['b3']*v)+g['c3']*(u**3-3*u*v*v)+g['d3']*(3*u*u*v-v**3),
           4:q*(g['a4']*(u*u-v*v)+2*g['b4']*u*v)+g['c4']*(u**4-6*u*u*v*v+v**4)
             +4*g['d4']*(u**3*v-u*v**3)}
    rhs = {1:pp*S[1],2:pp*(S[2]-q*mean2),3:pp*S[3]+pp2*q*S[1],
           4:pp*(S[4]-q*q*mean4)+pp2*q*(S[2]-q*mean2)}
    # Invert R on each zero-mean Fourier subspace polynomially in R.
    a1,a2 = -R(rhs[1]),-R(rhs[2])/4
    a3 = -(10*R(rhs[3])+R(R(R(rhs[3]))))/9
    a4 = -(20*R(rhs[4])+R(R(R(rhs[4]))))/64
    beta = {1:ni*a1,2:ni*a2,3:ni*a3-ni**2*j2*q*a1,4:ni*a4-ni**2*j2*q*a2}
    if plateau:
        for j in beta:
            beta[j] += ker[j]
    # Verify the entire pressure equation before taking its circle mean.
    Ipsi = {i-2:i*f//q for i,f in I.items()}
    Gpsi = {i-2:i*f//q for i,f in G.items() if i}
    pres = {0:pp,2:pp2*q,4:pp4*q*q}
    turns = {j:R(t) for j,t in beta.items()}
    for j in range(5):
        f = Gpsi.get(j,zero)+convolution(om,Ipsi,j)+convolution(pres,S,j)
        assert red(f-rhs.get(j,zero)) == 0
        assert red(D(beta.get(j,zero))+convolution(om,turns,j)-f) == 0
    assert coeff(beta[2],2,0)+coeff(beta[2],2,2)==0
    assert 3*coeff(beta[4],4,0)+coeff(beta[4],4,2)+3*coeff(beta[4],4,4)==0
    return S,beta,I,G,om


def dot(A,B):
    return sum((a*b for a,b in zip(A,B)),zero)


def volume(A,B,C):
    a,b,c=A
    d,e,f=B
    return dot((b*f-c*e,c*d-a*f,a*e-b*d),C)


def raw(top=4, *, plateau=True):
    S,beta,I,G,om = data(top,plateau)
    X, V, Xu, Xv, rot = {}, {0:(zero,zero,one)}, {}, {}, {}
    rows = {}

    def put(m,N,L,T):
        X[m] = (N,L,T)
        Xu[m] = tuple(f.derivative("u") for f in X[m])
        Xv[m] = tuple(f.derivative("v") for f in X[m])
        rot[m] = tuple(R(f) for f in X[m])
        frame = (k*T-tau*L,tau*N,-k*N)
        V[m] = tuple(red(D(f)+h+sum((a*rot[m-i][j] for i,a in om.items()
                                     if m-i in rot),zero))
                     for j,(f,h) in enumerate(zip(X[m],frame)))

    def euler(m):
        return red(sum((i*dot(val,V[m-i]) for i,val in X.items() if m-i in V),zero)
                   - q*convolution(S,beta,m-2))

    def angular(m):
        return red(sum((dot(val,V[m-i]) for i,val in rot.items() if m-i in V),zero)
                   - convolution(S,I,m))

    def longitudinal(m):
        return red(sum((dot(val,V[m-i]) for i,val in V.items() if m-i in V),zero)
                   - sum((a*(angular(m-i)+convolution(S,I,m-i))
                          for i,a in om.items() if i<=m),zero)-convolution(S,G,m))

    def jac(m):
        return red(sum((volume(A,B,V[m+2-i-j]) for i,A in Xu.items()
                        for j,B in Xv.items() if m+2-i-j in V),zero)-S[m])

    def terminal(m):
        f = red(angular(m+1)-R(euler(m+1))/(m+1))
        h,rem = divmod(f,q)
        assert not rem and u*h.derivative("u")+v*h.derivative("v") == (m-1)*h
        return h

    put(1,u*ki,k*(v-x*ni*u),zero)
    assert not any([euler(1), longitudinal(1), jac(0), terminal(1)])
    for m in range(2,top+1):
        T = -euler(m)/m
        put(m,zero,zero,T)
        N = red(ki*longitudinal(m)/2)
        put(m,N,zero,T)
        L = red(-k*jac(m-1)).integral("v")
        put(m,N,L,T)
        f = red(ki*ni*coeff(terminal(m),m-1,1)*(m+1)/(m*(m-1)))
        put(m,N,L+u**m*f,T)
        assert not any([euler(m), longitudinal(m), jac(m-1)])
        h = terminal(m)
        assert not coeff(h,m-1,1)
        rows["Q"+str(m)] = red((m-1)*n*coeff(h,m-1,0))
        for i in range(2,m):
            rows[f"C{m}{i}"] = coeff(h,m-1,i)
    return rows


def reduced(source, *, width=5):
    """Define differential consequences by multiplication only.

    Choose width=4 for Q,C,M,N, add B at 5 and A at 6.
    """
    base = Path("swarm/X151")
    assert width in (4,5,6)
    source = {s:source[s] for s in ("Q2","C32","Q3","C43","Q4","C42")[:width]}
    tab = dict(source)

    @lru_cache(None)
    def jet(label,j):
        return D(jet(label,j-1)) if j else tab[label]

    tab["Q"] = source["Q2"]
    tab["C"] = source["C32"]
    tab["M"] = source["Q3"]
    for line in (base/"row_lifts.txt").read_text().splitlines():
        first,rest = line.split(" ",1) if " " in line else (line,"")
        if re.fullmatch("[CM][QC][0-2]",first):
            label = {"C":"C32", "Q":"Q2"}[first[1]]
            tab[first[0]] += fmpq_mpoly(rest,ring)*jet(label,int(first[2]))
    for name in "CM":
        tab[name] = red(tab[name])
    for name,row in zip("NAB",["C43","C42","Q4"]):
        if row not in source:
            continue
        f = source[row]
        for line in (base/("drop"+row.lstrip("C")+".txt")).read_text().splitlines():
            h = re.fullmatch(r"([QCM])(1*) (.*)",line)
            if h:
                term = jet(h[1],len(h[2]))
                mult = h[3]
            elif line.startswith("jet "):
                _,j,mult = line.split(" ",2)
                term = jet("Q",int(j))
            else:
                continue
            f -= fmpq_mpoly(mult,ring)*term
        tab[name] = red(f)
    return {s:tab[s] for s in "QCMNAB" if s in tab}


def compare():
    # Comparison only. The derivation above has completed before this import.
    src = raw()
    tab = reduced(src,width=6)
    five = reduced(src)
    assert set(five)==set("QCMNB") and all(tab[k]==v for k,v in five.items())
    four = reduced(src,width=4)
    assert set(four)==set("QCMN") and all(tab[k]==v for k,v in four.items())
    print("Cartesian equations", {s:len(f) for s,f in src.items()})
    print("Multiplier consequences", {s:len(f) for s,f in tab.items()})
    import sys
    sys.path.insert(0,"swarm/X152")
    import transfer
    r,check = transfer.raw()
    target = transfer.reduced(r,check)
    for name,row in zip("NAB",["C43","C42","Q4"]):
        target[name] = transfer.lower(r,target,check[row],"drop"+row.lstrip("C"))
    alias = dict(ki="L",ni="h",x="X",nu="n",u="x",v="y")
    assert all(all(i<=0 for i in f.degrees()[-len(higher):])
               for f in list(src.values())+list(tab.values()))
    mp = [r.g[alias.get(s,s)] if s not in higher else r.z for s in names]
    errors = []
    for data,ref in [(src,check),(tab,target)]:
        for s,f in data.items():
            residual = f.compose(*mp)-ref[s]
            print(s,"residual terms",len(residual))
            if residual:
                print(s,str(residual)[:700])
                errors.append(s)
    assert not errors, errors
    print("PASS. All raw and reduced forced rows as free-jet identities.")


if __name__ == "__main__":
    try:
        compare()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
