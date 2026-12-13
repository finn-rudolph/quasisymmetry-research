from principal_basis import load,Tangent,sg,run
def close(chart=0,N=2,char=65521,alg="std",timeout=60):
    ctx,names,F=load()
    x,p,t,a,b,s=ctx.gens()
    op=Tangent(ctx)
    D=op.D
    fixes=[{"x":1},{"p":1},None,{"x":0,"p":1},{"x":1,"p":0,"t":0}][chart]
    vars=[v for v in names if v not in fixes]
    equations=[]
    for j,f in F.items():
        for i in range(N+1):
            h=f.subs(fixes)
            if h:equations.append(str(h))
            f=D(f)
    shift=x if chart in (0,4) else a-b*t
    vector=[]
    for j,name in enumerate(names):
        if name in fixes:continue
        h=(op.values[j]-(2 if j==5 else 1)*shift*ctx.gens()[j]).subs(fixes)
        vector.append("("+str(h)+")*diff(G[i],"+name+")")
    order="wp("+",".join("2" if v=="s" else "1" for v in vars)+")"
    script=sg.ring(char,vars,order)+"\n"+"ideal I="+",\n".join(equations)+";\n"
    script+="option(redSB);ideal G="+alg+"(I);\n"
    script+="ideal J;int i;poly h;int loop=1;int n=0;\n"
    script+="while (loop>0 && n<10){n++;J=0;for(i=1;i<=size(G);i++){h=reduce("+"+".join(vector)+",G);if(h!=0){J=J,h;}}"
    script+="loop=size(J);if(loop>0){G="+alg+"(G+J);}}\n"
    script+=sg.emit("iterations","n")+sg.emit("dim","dim(G)")+sg.emit("size","size(G)")+sg.emit("vdim","vdim(G)")
    script+='LIB "primdec.lib"; list R=minAssGTZ(G);\n'
    script+=sg.emit("num","size(R)")+'string st="";for(i=1;i<=size(R);i++){if(dim(std(R[i]))>0){st=st+" | "+string(std(R[i]));}}\n'+sg.emit("curves","st")
    out=run(script,timeout)
    for k,v in out.values.items():print(k,v[:2600],flush=True)
if __name__=='__main__':
    import sys
    close(*[v if j==3 else int(v) for j,v in enumerate(sys.argv[1:])])
