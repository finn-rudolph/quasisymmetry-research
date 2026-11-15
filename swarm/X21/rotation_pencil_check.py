"""Independent exact checks of X19's saved polynomial pencil, no stage assembly reuse."""
import json, time, subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq, fmpq_mpoly_ctx
root=Path('swarm/X21'); root.joinpath('runs').mkdir(exist_ok=True)
started=time.time(); prime=100019
saved=json.loads(Path('swarm/X19/runs/pencil_minors.json').read_text())
blocks=json.loads(Path('swarm/X19/runs/pencil_L11.json').read_text())['blocks']
ctx=fmpq_mpoly_ctx.get(['a','b','c']); var=ctx.gens()
pencil=[[sum((ctx.constant(fmpq(blocks[k][i][j]))*var[k] for k in range(3)),ctx.constant(0)) for j in range(20)] for i in range(23)]
a,b,c=var
assert all(pencil[i][j]==0 for j in (10,11) for i in range(23) if i not in (10,11))
assert pencil[10][10]*pencil[11][11]-pencil[10][11]*pencil[11][10] == (a-ctx.constant(fmpq(2,3))*c)**2+ctx.constant(fmpq(9,100))*(b-ctx.constant(fmpq(40,9))*c)**2
cols=[j for j in range(20) if j not in (10,11)]
def determinant(mat):
    mat=[r[:] for r in mat]; last=ctx.constant(1); sign=1
    for k in range(len(mat)-1):
        piv=next((i for i in range(k,len(mat)) if mat[i][k]),None)
        if piv is None: return ctx.constant(0)
        if piv!=k: mat[k],mat[piv]=mat[piv],mat[k];sign=-sign
        new=mat[k][k]
        for i in range(k+1,len(mat)):
            for j in range(k+1,len(mat)):
                mat[i][j]=(new*mat[i][j]-mat[i][k]*mat[k][j])//last
        for i in range(k+1,len(mat)):mat[i][k]=ctx.constant(0)
        last=new
    return sign*mat[-1][-1]
for idx,minor in enumerate(saved['minors']):
    calc=determinant([[pencil[i][j] for j in cols] for i in minor['rows']])
    # Parse only the generated polynomial grammar using restricted arithmetic variables.
    # Coefficients are integers/rationals. Reconstruct via FLINT parser to avoid float division.
    import sympy as sp
    aa,bb,cc=sp.symbols('a b c')
    parsed=sp.Poly(sp.sympify(minor['poly'].replace('^','**'),locals={'a':aa,'b':bb,'c':cc}),aa,bb,cc)
    claimed=ctx.from_dict({powers:fmpq(str(coef)) for powers,coef in parsed.terms()})
    assert calc==claimed,(idx,'det mismatch')
    assert all(Fraction(str(coef)).denominator%prime for coef in parsed.coeffs())
print('25 independently recomputed exact maximal minors; strain block checked',flush=True)
polys='\n'.join('poly q%d=%s;'%(i,m['poly']) for i,m in enumerate(saved['minors']))
names=','.join('q%d'%i for i in range(25))
source='''ring r=0,(a,b,c),dp;
option(redSB);
'''+polys+'\nideal I='+names+''';
ideal K=13095*b^2+249340*a-278976*b,7275*a*b-142480*a-8603*b,36375*a^2-107335*a+44244*b,c-1;
print("Q_CANDIDATE_REMAINDERS");print(reduce(I,std(K)));
print("Q_INFINITY_REMAINDERS");print(reduce(I,std(ideal(c,b-1,120*a-23))));
ring s='''+str(prime)+''',(a,b,c),dp;
ideal I=imap(r,I); ideal G=std(I);
print("MOD_DIM");print(dim(G));
print("MOD_MULT");print(mult(G));
print("MOD_HILB");print(hilb(G,2));
quit;
'''
f=root/'rotation_pencil_verify.sing';f.write_text(source)
r=subprocess.run(['taskset','-c','0-5','timeout','60','Singular','-q',str(f)],capture_output=True,text=True)
(root/'runs/rotation_pencil_singular.txt').write_text(r.stdout+r.stderr)
assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
assert '?' not in r.stdout and 'error' not in r.stdout.lower(),r.stdout
parts=r.stdout.split('Q_CANDIDATE_REMAINDERS\n')[1].split('Q_INFINITY_REMAINDERS\n')
assert all(x in '0,\r\n ' for x in parts[0]),parts[0]
assert all(x in '0,\r\n ' for x in parts[1].split('MOD_DIM\n')[0]),parts[1]
assert 'MOD_DIM\n1\n' in r.stdout and 'MOD_MULT\n4\n' in r.stdout,r.stdout
record={'prime':prime,'exact_minors_recomputed':25,'strain_block_identity':True,'candidate_reductions_Q':'zero','dimension_mod_p':1,'degree_mod_p':4,'seconds':round(time.time()-started,3)}
(root/'runs/rotation_pencil_check.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record),flush=True)
