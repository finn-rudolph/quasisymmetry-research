"""Second-order polynomial-log consistency over the degree-five amplitude field.

B is the square of the nonzero amplitude a. Scale x1,l1 by beta*a, z1 by
beta, and z2 by a, then remove the common powers of a,beta modulo parity.
The parameter called gamma below is beta^2, kept arbitrary and nonzero.
"""
import argparse
from wall_exceptional_jets import Jets
from wall_exceptional import ROWS
from qslib import singular

MINPOLY='80*A^5+217*A^4-3096*A^3-16976*A^2+66560*A+1536'
FIRST=[('slope',1,'x1_0'),('C3',0,'omG'),('H30',0,'lGG'),('H40',0,'mGGG'),('C3',1,'z1_0'),
       ('L4_W11',1,'hFFF'),('W30',1,'hFFFF'),('H43',1,'hFF'),('H30',1,'l1_0')]


def generate(log,prime,root,rows,fixed_B=None):
    m=Jets(None,2,2,{2:log})
    names=list(m.ring.names());gens=list(m.ring.gens())
    ai=names.index('amp');bi=names.index('b')
    amp=m.g['amp'];beta=m.g['b']; env=list(gens)
    for stem in ('x','l','z'):
        env[names.index(stem+'1_0')]*=beta*(amp if stem!='z' else m.one)
    for k in range(log+1):
        env[names.index('z2_'+str(k))]*=amp
    eq={}
    for name in ('slope',*rows):
        src=m.slope() if name=='slope' else m.evalrow(name)
        for j,f in enumerate(src):
            for k,form in m.coefficients(f.compose(*env)).items():
                out={}; parity=None
                for e,q in form.terms():
                    e=list(e)
                    if parity is None:parity=e[ai]%2
                    assert e[bi]%2==j%2 and e[ai]%2==parity,(name,j,k)
                    e[bi]//=2;e[ai]//=2
                    out[tuple(e)]=q
                if out:eq[name,j,k]=m.ring.from_dict(out)
    labels=list(eq); used=[n for n in names if n not in ('amp','v')];used[used.index('b')]='gamma'
    def poly(f):
        return str(f).replace('invb','guard').replace('b','gamma').replace('amp','A')
    used[used.index('invb')]='guard'
    if fixed_B is not None:
        header=singular.ring(prime,used)+'\nnumber A='+str(fixed_B)+';\n'
    elif prime:
        def ev(q):
            return (80*q**5+217*q**4-3096*q**3-16976*q**2+66560*q+1536)%prime
        if root is None:root=next(q for q in range(prime) if not ev(q))
        assert not ev(root)
        header=singular.ring(prime,used)+'\nnumber A='+str(root)+';\n'
    else:
        header='ring S=(0,A),('+','.join(used)+'),dp; minpoly=('+MINPOLY+')/80; short=0;\n'
    n=len(eq)+1
    code=header+f'matrix E[1][{n}];\n'
    for j,(k,f) in enumerate(eq.items(),1):
        code+=f'E[1,{j}]='+poly(f)+';\n'
    code+=f'E[1,{n}]=gamma*guard-1;\n'
    code+='''proc wallPivot(matrix M,int index,poly x)
{
 poly f=M[1,index];
 poly d=diff(f,x);
 if(d==0 or deg(d)>0){ERROR("unusable elimination pivot");}
 poly h=x-f/leadcoef(d);
 if(f!=d*(x-h)){ERROR("substitution identity");}
 int j;
 for(j=1;j<=ncols(M);j++){if(M[1,j]!=0){ M[1,j]=subst(M[1,j],x,h); }}
 if(M[1,index]!=0){ERROR("failed substitution");}
 return(M);
}
'''
    pivots=FIRST if fixed_B is None else FIRST[:-2]+[('H30',1,'hFF'),('H40',1,'l1_0')]
    for key,j,v in pivots:
        idx=labels.index((key,j,0))+1
        code+=f'E=wallPivot(E,{idx},{v}); print("PIVOT {key} {j} {v}");\n'
    code+='''int i,j,small,bi,bj;poly f,d;
while(1)
{
 small=0;bi=0;bj=0;
 for(i=1;i<=ncols(E);i++)
 {
  f=E[1,i];
  if(f!=0)
  {
   if(deg(f)==0){print("CONSTANT "+string(i)+" "+string(f));break;}
   for(j=1;j<=nvars(basering);j++)
   {
    d=diff(f,var(j));
    if(d!=0 and deg(d)==0 and (small==0 or size(f)<small))
    {small=size(f);bi=i;bj=j;}
   }
  }
 }
 if((f!=0 and deg(f)==0) or small==0){break;}
 print("PIVOT "+string(bi)+" "+string(var(bj))+" size "+string(small));
 E=wallPivot(E,bi,var(bj));
}
ideal I=ideal(E);I=simplify(I,2);
'''
    code+=singular.emit('remaining','size(I)')+'\nideal G=std(I);\n'+singular.emit('dim','dim(G)')+'\n'+singular.emit('size','size(G)')+'\n'
    code+='if(reduce(1,G)==0){ideal one=1;matrix T=lift(I,one);matrix ct=matrix(I)*T;\n'
    code+=singular.emit('unit','ct[1,1]==1')+'\n}else{for(i=1;i<=size(G);i++){print("GB "+string(size(G[i]))+" "+string(G[i]));}}\n'
    return code,labels


def run(log,prime,root,keys,time,fixed_B=None):
    code,labels=generate(log,prime,root,keys,fixed_B)
    print('rows',labels,'prime',prime,'B',fixed_B or 'quintic','log degree',log,flush=True)
    o=singular.run(code,timeout=time,max_rss_gb=2.3)
    print(o.summary(),o.values if o.ok else o.error_lines[:16],flush=True)
    for line in o.output.splitlines():
        if line.startswith(('PIVOT ','CONSTANT ','GB ')):print(line[:400],flush=True)
    if not o.ok: print(o.error_lines[:10],flush=True);raise SystemExit(3)
    if o.values.get('unit')=='1':print('Verified characteristic-zero I*lift(I,1)=1' if not prime else 'Verified finite-field unit',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--log',type=int,default=1)
    p.add_argument('--B',type=int,choices=[2],help='Set B=2 in place of the irreducible degree-five field')
    p.add_argument('--prime',type=int,default=0);p.add_argument('--root',type=int)
    p.add_argument('--rows',nargs='+',default=ROWS);p.add_argument('--time',type=int,default=75)
    a=p.parse_args();run(a.log,a.prime,a.root,a.rows,a.time,a.B)
