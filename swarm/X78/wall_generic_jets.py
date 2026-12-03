"""Polynomial-log harmonics at a nonzero stationary square-root amplitude."""
import argparse
from wall_exceptional_jets import Jets
from wall_exceptional import ROWS
from qslib import singular


def main(order, degree, keys, cutoff):
    m=Jets(None,2,order,{2:degree})
    amp=m.g['amp']; b=m.g['b']
    equations={('open',0,0):m.g['invb']*b*amp*(amp**2-1)*(amp**2-4)-1}
    for name in ('slope',*keys):
        values=m.slope() if name=='slope' else m.evalrow(name)
        for j,row in enumerate(values):
            for k,h in m.coefficients(row).items():
                if h:equations[name,j,k]=h
        print(name,[len(p) for p in values],flush=True)
    names=list(m.ring.names());g=list(m.ring.gens())
    while equations:
        options=[]
        for k,f in equations.items():
            for i,d in enumerate(f.degrees()):
                if d==1 and (df:=f.derivative(i)).is_constant() and df:
                    options.append((len(f),-i,k,df))
        if not options:break
        _,ii,key,df=min(options,key=lambda a:a[:2])
        i=-ii; env=list(g); env[i]=g[i]-equations.pop(key)/df.leading_coefficient()
        print('eliminate',names[i],key,flush=True)
        equations={k:h for k,f in equations.items() if (h:=f.compose(*env))}
    involved=[i for i in range(len(g)) if any(f.degrees()[i]>0 for f in equations.values())]
    print('remaining',len(equations),[names[i] for i in involved],flush=True)
    body=singular.ring(0,[names[i] for i in involved])+'\n'
    body+='ideal I='+','.join(str(f) for f in equations.values())+';ideal G=std(I);\n'
    body+=singular.emit('dim','dim(G)')+'\n'+singular.emit('size','size(G)')+'\n'
    body+='if(reduce(1,G)==0){ideal one=1;matrix A=lift(I,one);matrix check=matrix(I)*A;\n'
    body+=singular.emit('unit','check[1,1]==1')+'\n}else{short=0;int j;for(j=1;j<=size(G);j++){if(size(G[j])<41){print("BASIS "+string(G[j]));}}}'
    out=singular.run(body,timeout=cutoff,max_rss_gb=1.9)
    print(out.summary(),flush=True)
    if not out.ok:print(out.error_lines[:8],flush=True);raise SystemExit(3)
    print(out.values,flush=True)
    for ln in out.output.splitlines():
        if ln.startswith('BASIS'):print(ln)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=2);ap.add_argument('--log',type=int,default=1)
    ap.add_argument('--rows',nargs='+',default=ROWS);ap.add_argument('--seconds',type=int,default=60)
    a=ap.parse_args();main(a.order,a.log,a.rows,a.seconds)
