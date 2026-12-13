from diagval import *
def lin(r,fs,env):
    tab=[];syms={}
    for j in range(1,4):
        for f in fs:
            ff=r.sub(f,**env(j))
            row={}
            for mon,h in ff.to_dict().items():
                if mon not in syms:syms[mon]=len(syms)
                row[syms[mon]]=s.Rational(str(h))
            tab.append(row)
    A=s.Matrix([[f.get(j,0) for j in range(len(syms))] for f in tab])
    R,P=A.rref()
    print(A.shape,len(P))
    variables=list(map(lambda mon:str(r.ctx.from_dict({mon:1})),syms))
    w=variables.index("e*m^6")
    print("weights",s.linsolve((A.T,s.eye(len(syms))[:,w])))
    for j in range(len(P)):
        print(' '.join(str(a)+'*'+variables[b] for b,a in enumerate(R.row(j)) if a))
if __name__=='__main__':
    r=Diag(Reduced(full=True))
    env=env0(r)
    L=r.g['L']
    for n,u,b,F in r.apply(4):
        d=r.red(F[0]-9*L*F[1]/2)
    lin(r,[d],env)
