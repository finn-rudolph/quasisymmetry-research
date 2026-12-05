"""Exact separating representation of the exceptional cubic-profile-minor rates."""
from ordinary_reduce import Plane
from ordinary_transport import calc
from qslib import singular as sg
import sys


def main(engine,a=2):
    a=int(a)
    spec,rows=calc(engine,(2,3),angular_only=True)
    pl=Plane(spec.K);r,h=pl.r,pl.h
    guard=(r+1)*(h+1)*(r*h-1)*(3*r*h-r-h-1)*(4*r*h+r+h)
    def linear(n):
        G=pl.groups(rows[n].n)
        return [G.get(t,pl.zero) for t in ((1,0,0),(0,1,0),(0,0,0))]
    A,B,C=linear("c_sum");D,F,G=linear("d_difference")
    polys=[pl.strip(f,guard) for f in (A*F-B*D,B*G-C*F,C*D-A*G)]
    code=['LIB "elim.lib";',sg.ring(0,["r","h"],order="dp",name="rateRing"),
          "ideal I="+",".join(map(str,polys))+";",
          "ideal K=std(sat(std(I),ideal("+str(guard)+")));",
          sg.emit("rate_length","vdim(K)"),sg.ring(0,["r","h","u"],order="dp",name="spaceRing"),
          "option(redSB); map inject=rateRing,r,h; ideal J=std(inject(K)+ideal(u-r-"+str(a)+"*h));",
          sg.ring(0,["r","h","u"],order="lp",name="lexRing"),
          "option(redSB); ideal B=std(fglm(spaceRing,J));",
          sg.emit("size","size(B)"),sg.emit("length","vdim(B)"),sg.emit("basis","B")]
    ret=sg.run("\n".join(code),timeout=420,max_rss_gb=2.45)
    if not ret.ok:print("unfinished",ret.reason);return 3
    print("separating form r +",a,"h")
    for k,v in ret.values.items():print(k,v,flush=True)
    print("complete");return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
