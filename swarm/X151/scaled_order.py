from scaled_res import *
def low(maxm=4):
    r,F=get(2,maxm)
    e=r.g
    rows={j:coeff(r,p,2) for j,p in F.items()}
    z=e['z2']
    r.derivatives['h']=r.zero
    for name,f in list(r.derivatives.items()):
        r.derivatives[name]=coeff(r,f,0)
    L=rows.pop('C32')
    f=r.red(z+4*r.ni**3*L)
    assert f.degrees()[r.idx["z2"]]<=0
    r.derivatives['z1']=r.red(r.nu*f)
    env=dict(e)
    maxj=max(j for j in range(2,14) if any(w.degrees()[r.idx[f'z{j}']]>0 for w in rows.values()))
    for j in range(2,maxj+1):
        env["z"+str(j)]=f
        if j<maxj:f=r.red(r.ni*r.D(f))
    print("spin",maxj,[len(env["z"+str(j)]) for j in range(2,maxj+1)],flush=True)
    def sub(p):
        for j in range(maxj,1,-1):
            z=e["z"+str(j)]
            h,u=divmod(p,z)
            while h:
                p=u+r.red(h*env["z"+str(j)])
                h,u=divmod(p,z)
        return p
    rows={k:sub(y) for k,y in rows.items()}
    return r,rows
def show(maxm=4):
    r,F=low(maxm)
    for name,f in F.items():
        a=group(r,f,x=1,l0=1,z1=1)
        print(name,[(j,len(z)) for j,z in a.items()],flush=True)
        if len(f)<46:print("exact row",f,flush=True)
        else:print("top",a[max(a)] if len(a[max(a)])<32 else '...',flush=True)
    return r,F
if __name__=='__main__':show(*map(int,sys.argv[1:]))
