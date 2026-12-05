"""Transport the Q2-reduced necessary rows to the independent l,z Euler chart.

Clear the actual large-quadrupole denominator before composing, and retain
the real and imaginary coefficients separately. Both signs J^2=-1 give
necessary identities, because pressure and the original equations are defined
over Q and the reduction may be performed on either nonzero component.
"""
from euler_rows import collect_rows,euler_ring
from reduced_faces import derive


def converted_rows():
    src,rows=derive()
    r,jets=euler_ring("spin",3,complex_frame=True)
    g=r.g
    x,l,z,J,h=(g["x0"],g["l0"],g["z0"],g["J"],r.ki**2)
    p,t=l+x,z+h
    R,F=r.red(p+J*t),r.red(p**2+t**2)
    env=dict(g)
    env.update(s=r.red(x-J*h),R0=R,F0=F,F1=r.red(r.ni*r.D(F)))
    for j in range(1,6):
        env[f"R{j}"]=r.red(r.ni*r.D(env[f"R{j-1}"]))
    send=[env.get(s,r.zero) for s in src.names]
    p=rows["C32"]
    depth=max(0,int(p.degrees()[src.idx["Ri"]]))
    num=src.red(p*src.g["R0"]**depth)
    assert num.degrees()[src.idx["Ri"]]<=0
    assert all(num.degrees()[src.idx[name]]<=0 for name in src.names if name not in env)
    out=r.red(num.compose(*send,ctx=r.ctx))
    im=out.derivative(r.idx["J"])
    re=r.red(out-J*im)
    assert im.degrees()[r.idx["J"]]<=0 and re.degrees()[r.idx["J"]]<=0
    print("C32 multiplied by R^",depth,flush=True)
    return r,jets,{"C32r":re,"C32i":im}


def build():
    r,jets,rows=converted_rows()
    collect_rows(r,jets,[rows],"converted_3")


if __name__=="__main__":
    build()
