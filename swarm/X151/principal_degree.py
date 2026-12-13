from principal_basis import load,Tangent,sg,run
def degree(N=2,char=65521,alg="std",tim=55,format=1,only=0):
    ctx,names,F=load()
    D=Tangent(ctx).D
    x,p,t,a,b,s=ctx.gens()
    equations=[]
    for nm,f in F.items():
        if only and nm=="Q4":continue
        for i in range(N+1):
            h=f.compose(x,p,t,a,b,s*s) if format!=0 else f
            equations.append(str(h))
            f=D(f)
    order="dp" if format else "wp(1,1,1,1,1,2)"
    script=sg.ring(char,names,order)+"\n"+"ideal I="+",\n".join(equations)+";\n"
    if format==2:script+="I=I,2*x+p+3*t+5*a+13*b+7*s;\n"
    script+="ideal G="+alg+"(I);\n"
    script+=sg.emit("dim","dim(G)")+sg.emit("size","size(G)")+sg.emit("mult","mult(G)")
    if format:script+=sg.emit("hilb","hilb(G,2)")
    out=run(script,tim)
    for k,v in out.values.items():print(k,v[:700],flush=True)
if __name__=='__main__':
    import sys
    degree(*[v if j==2 else int(v) for j,v in enumerate(sys.argv[1:])])
