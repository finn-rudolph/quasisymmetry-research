"""Boundary derivative of every scaled row before imposing differential equations.

Test one perturbation of arbitrary exponent d, simultaneously in all three
state variables. At the powers used in the two local certificates, the first
omitted jets can interact only with the constant state.
"""
from scaled import FilteredRing, ScaledGeometry


def verify(mult):
    r=FilteredRing(["T","ni","nu","J","d","Z","Xnew","Lnew","Znew"])
    g=r.g
    T,J,nu=g["T"],g["J"],g["nu"]
    r.truncate_at("T",1,[g["ni"]*nu-1,J**2+1])
    r.nu,r.ni=nu,g["ni"]
    r.k=r.ki=r.one
    r.sigma,r.tau=r.zero,g["I2"]-nu
    l=-J/mult+T*g["Lnew"]
    r.derivatives["T"]=r.red(-nu*l*g["d"]*T)
    geo=ScaledGeometry(r,l,g["I2"]+nu*(g["Z"]+T*g["Znew"]),
                       h=r.zero,tilt=J+T*g["Xnew"])
    for m in range(2,6):
        for nm,p in geo.level(m).items():
            print(mult,nm,p,flush=True)
            assert p==0


if __name__=="__main__":
    verify(1)
    verify(2)
    print("BOUNDARY_PRECISION_CERTIFIED")
