from vel import Vel,group
def main():
    v=Vel()
    g=v.g
    d=2-4*g["b20"]+2*g["b02"]-g["pp"]
    for f in (v.A,v.B,v.R):
        print("original l=0",f.subs({"l":0}),flush=True)
        for j,u in sorted(group(v,f,l=1).items()):
            print("l",j,[(i,len(x)) for i,x in sorted(group(v,u,e=1).items())],flush=True)
    v.shift(2)
    for name,f in {**v.field,'R':v.R}.items():
        h=f.subs({"l":0})
        parts=group(v,h,x=1,a=1,s=1)
        print(name,min(parts,default='-'),[(j,len(f)) for j,f in parts.items()])
        if name in ("x","a","s","R"):
            for m,c in h.to_dict().items():
                assert m[v.idx["t"]]==0 and m[v.idx["e"]]==2*m[v.idx["w"]]
if __name__=='__main__':main()
