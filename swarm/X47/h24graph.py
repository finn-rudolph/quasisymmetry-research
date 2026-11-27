# Last updated 2026-11-27 08:36 by X47
"""Compare the adapted wall-24 system with its exact six base points at h=0."""
import argparse
from flint import fmpq, fmpq_poly, nmod_poly
from qslib import singular
from hcwall_thin import at24
from hcjets import residue
from hregci import remove,p_unit,integral

P=65521
CO=[14,0,327,0,29070,0,369360]

def exact(path,regular):
    R,rows,guards=at24(path,1,relative=False)
    x,z,s,a,r,h=R.gens()
    c=fmpq(1,24)
    constants=[f.subs({'h':0}) for f in rows]
    U=[g.derivative('r') for g in constants]
    V=[f-r*g for f,g in zip(constants,U)]
    assert all(not g.degrees()[4] for g in U+V if g)
    unit=remove(U[0]/(24*z-1),guards)
    assert unit.is_constant() and p_unit(unit.leading_coefficient())
    from structure import polynomials
    _,_,rr=polynomials(regular)
    E=R.from_dict({m+(0,0):c for m,c in rr[0].terms()})
    comparisons=[U[0]*v-u*V[0] for u,v in zip(U,V)]
    cof=[f/E if f else f for f in comparisons]
    pivot=remove(cof[6],guards)
    assert pivot.is_constant() and p_unit(pivot.leading_coefficient())
    assert all(integral(f) for f in rows+cof)
    print('G0(0),G6(0) generate the other constants after inverting only 24z-1 in addition to guards',flush=True)
    S=fmpq_poly([0,1]);D=fmpq_poly(CO)
    def inv(f):
        h,g,_=f.xgcd(D)
        assert h.degree()==0
        return (g/h[0])%D
    X=(68688*S**4+2874*S**2-289)*inv(1944*S*(24*S**2+1))%D
    A=-inv(27*S)
    zer=fmpq_poly([])
    def powers(base,n):
        vals=[fmpq_poly([1])]
        for _ in range(n):vals.append(vals[-1]*base%D)
        return vals
    methods=[powers(v,max(f.degrees()[i] for f in constants)) for i,v in [(0,X),(2,S),(3,A)]]
    for row in constants:
        values={}
        for (i,j,k,l,n,t),q in row.terms():
            assert not t
            val=q*c**j*methods[0][i]*methods[1][k]*methods[2][l]
            values[n]=(values.get(n,zer)+val)%D
        assert not any(values.values())
    print('all adapted rows at h=0 vanish exactly on the degree-six graph, for arbitrary r',flush=True)

def data(path):
    R,rows,_=at24(path,1,relative=False)
    assert len(rows)==17
    x,z,s,a,r,h=R.gens()
    H=nmod_poly(CO,P)
    dr=H.derivative()
    assert H.gcd(dr).degree()==0
    S=nmod_poly([0,1],P)
    def inv(f):
        u,g,_=f.xgcd(H)
        assert u.degree()==0
        return g*pow(int(u[0]),-1,P)%H
    X=(68688*S**4+2874*S**2-289)*inv(1944*S*(24*S**2+1))%H
    A=-inv(27*S)
    zeros=nmod_poly([],P)
    C=residue(fmpq(1,24))
    def evaluate(f):
        result={}
        for (j,k,l,m,n,t),q in f.terms():
            if t:continue
            c=residue(q)*pow(C,int(k),P)%P
            coefficient=c*(X**int(j)%H)*(S**int(l)%H)*(A**int(m)%H)%H
            result[n]=(result.get(n,zeros)+coefficient)%H
        return {int(i):f for i,f in result.items() if f}
    assert all(not evaluate(f) for f in rows)
    M=[[evaluate(f.derivative(i)) for i in (0,1,2,3,5)] for f in rows]
    scale=A*inv(S)%H
    for row in M:
        dx,dz,ds,da,dh=row
        row[2]={j:(ds.get(j,zeros)-scale*da.get(j,zeros))%H for j in set(ds)|set(da)}
    return H,M

def run(args):
    exact(args.normal,args.regular)
    H,M=data(args.normal)
    print('base polynomial factors modulo p',[(str(f),int(n)) for f,n in H.factor()[1]],flush=True)
    def charp(f):
        return '('+str(f).replace('x','s')+')'
    def expr(entry,factor):
        terms=[charp(c%factor)+(f'*r^{e}' if e else '') for e,c in entry.items() if c%factor]
        return '+'.join(terms) or '0'
    for f,n in H.factor()[1]:
        ring=f'ring T=({P},s),(r),dp; minpoly={charp(f/f.leading_coefficient())};'
        sc=[ring,'matrix M[17][5]='+','.join(expr(cell,f) for row in M for cell in row)+';',
            'matrix C[17][3];int b;for(b=1;b<=17;b++){C[b,1]=M[b,1];C[b,2]=M[b,3];C[b,3]=M[b,5];}',
            singular.emit('pivot_06','string(C[1,1]*C[7,2]-C[7,1]*C[1,2])'),
            singular.emit('pivot_01','string(C[1,1]*C[2,2]-C[2,1]*C[1,2])'),
            'ideal H3=std(minor(C,3));',singular.emit('h_deriv_obstruction','string(H3)'),
            'ideal L4=std(minor(M,4));',singular.emit('all_four','string(L4)'),
            'ideal J=minor(M,5);option(redSB);ideal G=std(J);',
            singular.emit('all_five','string(G)'),'matrix N[17][4];int i;int j;',
            'for(i=1;i<=17;i++){for(j=1;j<=4;j++){N[i,j]=M[i,j];}}',
            'ideal L3=std(minor(N,3));',singular.emit('base_three','string(L3)'),
            'ideal L2=std(minor(N,2));',singular.emit('base_two','string(L2)'),
            'ideal J=minor(N,4);ideal G=std(J);',singular.emit('first_four','string(G)')]
        ans=singular.run('\n'.join(sc),timeout=45,max_rss_gb=1.8,cores='4-7')
        print('factor',f,ans.summary(),ans.values if ans.ok else (ans.reason,ans.output[-400:]),flush=True)
        if not ans.ok:raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('normal');p.add_argument('regular');run(p.parse_args())
