from fast_hard import *
def mix():
    r=begin(Infinity(3,2))
    g=r.g
    y=fast(r,3)
    for name,h in zip("XVU",[r.X[-1],r.V[-1],r.U[-1]]):
        print(name,len(h),r.show(h),flush=True)
    y=solve(r,y,"M","c30")
    y=r.plug(y,dict(c03=r.g["c21"]))
    r.replace(dict(c03=r.g["c21"]))
    y=solve(r,y,"C","j2")
    print("V3",r.show(r.V[-1]),flush=True)
    print("U3 from C43",y["C43"].derivative(r.idx["R"]),flush=True)
    y=fast(r,4)
    for name,h in zip("XVU",[r.X[-1],r.V[-1],r.U[-1]]):
        print(name,len(h),r.show(h),flush=True)
    print("C",r.show(y['C']),flush=True)
    print("R in C43",y["C43"].derivative(r.idx["R"]),flush=True)
if __name__=='__main__':mix()
