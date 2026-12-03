"""Bound the degree of the second syzygy and solve by linear algebra over Q(r)."""
from itertools import combinations_with_replacement
from pathlib import Path
import argparse
import sympy as sp
import critical_axis_second as ca
from qslib import singular


def bounded(rows,m,branch,nf=False,degree=1,ratio=0,export=False):
    pr=ca.PROFILE; n=len(rows)
    body='ring B=(0,r),(U,V,z,X),dp; short=0;\n'
    p0=[];p1=[[] for _ in pr];ws=[]
    for row,(p,q,h) in rows.items():
        s,w=ca.expression(p,m)
        p0.append(s);ws.append(w)
        for j,prof in enumerate(pr):
            s,_=ca.expression(q,m,prof,w+2-ca.DEFICITS[j])
            p1[j].append(s)
    body+='ideal P='+','.join(p0)+'; matrix S=matrix(syz(P)); ideal G=std(P);\n'
    body+='ideal ctl=ideal(matrix(P)*S);\n'+singular.emit('check1','size(ctl)')+'\n'
    mons=['1',*['*'.join(mm) for d in range(1,degree+1) for mm in combinations_with_replacement(('U','V','z','X'),d)]]
    body+='ideal monset='+','.join(mons)+'; int nterm=ncols(S)*size(monset); matrix Mu[ncols(S)][nterm]; int k,i,j;\n'
    body+='for(k=1;k<=size(monset);k++){for(i=1;i<=ncols(S);i++){Mu[i,(k-1)*ncols(S)+i]=monset[k];}}\n'
    body+='int ct=0;poly h;poly sup;\n'
    for j,v in enumerate(p1):
        body+=f'ideal Q{j}='+','.join(v)+f'; matrix A{j}=matrix(Q{j})*S; matrix N{j}=reduce(module(A{j}*Mu),module(matrix(G))); sup=0;\n'
        body+=f'for(i=1;i<=nterm;i++){{h=N{j}[1,i];while(h!=0){{sup=sup+leadmonom(h);h=h-lead(h);}}}}\n'
        body+=f'ideal basis{j}; k=0;while(sup!=0){{k++;basis{j}[k]=leadmonom(sup);sup=sup-lead(sup);}} ct=ct+k;\n'
    body+='matrix K[ct][nterm];ct=0;\n'
    for j in range(len(pr)):
        body+=f'matrix B{j}; if(size(basis{j})>0){{B{j}=coeffs(ideal(N{j}),basis{j}); for(i=1;i<=nrows(B{j});i++){{for(k=1;k<=nterm;k++){{K[ct+i,k]=B{j}[i,k];}}}} ct=ct+nrows(B{j});}}\n'
    body+='matrix Null=matrix(syz(module(K)));\n'+singular.emit('macaulay','nrows(K)')+'\n'+singular.emit('columns','ncols(K)')+'\n'
    body+='matrix T=Mu*Null; matrix J=S*T;\n'+singular.emit('nullspace','ncols(Null)')+'\n'
    for j in range(len(pr)):
        body+=f'matrix H{j}=lift(module(matrix(P)),module(A{j}*T)); ideal ctl{j}=ideal(matrix(P)*H{j}-A{j}*T);\n'
        body+=singular.emit('lift'+str(j),'size(ctl'+str(j)+')')+'\n'
    if export:
        body+='for(i=1;i<=nrows(J);i++){for(k=1;k<=ncols(J);k++){if(J[i,k]!=0){print("POL "+string(i)+" "+string(k)+" "+string(J[i,k]));}}}\n'
    coords=['(1+r)/(8*r)','0','(1+r)/(64*r^2)','-6*r'] if branch=='axial' else ['0','(1+r)/8','0','-6']
    body+='ring C=(0,r),(y),dp; short=0; map ev=B,'+','.join(coords)+'; matrix M=ev(J);\n'
    body+=singular.emit('nc','ncols(M)')+'\n'
    for j,var in enumerate([*[f'H{x}' for x in range(len(pr))],'J']):
        body+=f'matrix E{j}=ev({var}); int i{j},k{j}; for(i{j}=1;i{j}<=nrows(E{j});i{j}++){{for(k{j}=1;k{j}<=ncols(E{j});k{j}++){{if(E{j}[i{j},k{j}]!=0){{print("VAL "+string(i{j}+{n*j})+" "+string(k{j})+" "+string(E{j}[i{j},k{j}]));}}}}}}\n'
    if ratio:
        body=body.replace('(0,r)', '0').replace('ring B=0,(U,V,z,X),dp;','ring B=0,(U,V,z,X),dp; poly r='+str(ratio)+';').replace('ring C=0,(y),dp;','ring C=0,(y),dp; poly r='+str(ratio)+';')
    import hashlib
    from pathlib import Path
    identity=hashlib.sha256(body.encode()).hexdigest()
    save=Path(__file__).resolve().parent/'scratch'/f'critical_axis_linear_{identity}.cache'
    if save.exists():
        print('reusing exact checked matrix',identity,flush=True)
        data=save.read_text().splitlines()
        return [[sp.sympify(x,locals={'r':sp.Symbol('r')}) for x in line.split(' | ')] for line in data],ws
    out=singular.run(body,timeout=50,max_rss_gb=2)
    print(out.summary(),flush=True)
    if not out.ok:
        print(out.error_lines[:10],flush=True)
        raise SystemExit(3)
    print(out.values,flush=True)
    assert all(out.values[k]=='0' for k in ['check1',*[f'lift{j}' for j in range(len(pr))]])
    if export:
        lines=[line for line in out.output.splitlines() if line.startswith('POL ')]
        dest=Path(__file__).resolve().parent/'scratch'/'critical_axis_witness_candidates.txt'
        dest.write_text('Rows '+str(list(rows))+'\n'+'\n'.join(lines)+'\n')
        print('witness candidates',len(lines),'bytes',dest.stat().st_size,flush=True)
    r=sp.Symbol('r')
    L=sp.zeros(int(out.values['nc']),(len(pr)+1)*n)
    for line in out.output.splitlines():
        if line.startswith('VAL '):
            _,i,j,v=line.split(' ',3)
            idx=int(i)-1
            L[int(j)-1,idx]=(1 if idx>=len(pr)*n else -1)*sp.sympify(v.replace('^','**'),locals={'r':r})
    DM,pivs=L.to_DM().rref()
    RR=DM.to_Matrix()
    print('evaluated rank',len(pivs),flush=True)
    forms=[list(RR.row(i)) for i in range(len(pivs))]
    save.write_text("".join(" | ".join(map(str,row))+"\n" for row in forms))
    return forms,ws


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['axial','reflected'])
    ap.add_argument('--rows',nargs='+',default=['H30','W30','W31','H40','H41','H42'])
    ap.add_argument('--degree',type=int,default=1)
    ap.add_argument('--export-witness',action='store_true')
    args=ap.parse_args()
    ca.basis_for=lambda rows,m,branch,nf=False:bounded(rows,m,branch,nf,args.degree,export=args.export_witness)
    ca.equations(args.rows,args.branch)
