# Last updated 2026-11-22 22:47 by X41 (Codex), structural assistant
"""Independent finite-field evaluation of saved rational matrix coefficients."""
import ast,json,time,subprocess,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent;start=time.time();sys.setrecursionlimit(10000)
texts=(H/'runs/candidate_weighted_basis.singcert').read_text()+'\n'+(H/'runs/candidate_obstruction_matrices.singcert').read_text()
trees={}
for name in ['MX','MY','M1','M2']:
    q=re.search(r'matrix '+name+r'\[9\]\[9\]=(.*?);',texts).group(1).split(',');assert len(q)==81
    trees[name]=[ast.parse(s.replace('^','**'),mode='eval').body for s in q]
def determinant(M,p):
    M=[list(row) for row in M];det=1
    for k in range(9):
        j=next((j for j in range(k,9) if M[j][k]),None)
        if j is None:return 0
        if j!=k:M[k],M[j]=M[j],M[k];det=-det
        a=M[k][k];det=det*a%p;ia=pow(a,-1,p)
        for i in range(k+1,9):
            factor=M[i][k]*ia%p
            for j in range(k,9):M[i][j]=(M[i][j]-factor*M[k][j])%p
    return det%p
def mul(A,B,p):return [[sum(A[i][k]*B[k][j] for k in range(9))%p for j in range(9)] for i in range(9)]
controls=[]
for p,h,g,expected in [(37,1,19,True),(65521,1,6,False)]:
    def evaluate(t):
        if isinstance(t,ast.Constant):return int(t.value)%p
        if isinstance(t,ast.Name):return {'h':h,'g':g}[t.id]
        if isinstance(t,ast.UnaryOp):
            v=evaluate(t.operand);return -v%p if isinstance(t.op,ast.USub) else v
        if isinstance(t,ast.BinOp):
            a=evaluate(t.left)
            if isinstance(t.op,ast.Pow):assert isinstance(t.right,ast.Constant);return pow(a,int(t.right.value),p)
            b=evaluate(t.right)
            if isinstance(t.op,ast.Add):return (a+b)%p
            if isinstance(t.op,ast.Sub):return (a-b)%p
            if isinstance(t.op,ast.Mult):return a*b%p
            if isinstance(t.op,ast.Div):assert b;return a*pow(b,-1,p)%p
        raise ValueError(ast.dump(t))
    mats={k:[list(map(evaluate,v[i:i+9])) for i in range(0,81,9)] for k,v in trees.items()}
    for a,b in [('MX','MY'),('M1','MX'),('M1','MY'),('M2','MX'),('M2','MY'),('M1','M2')]:assert mul(mats[a],mats[b],p)==mul(mats[b],mats[a],p)
    pencil=[]
    for lam in range(10):pencil.append(determinant([[(mats['M1'][i][j]+lam*mats['M2'][i][j])%p for j in range(9)] for i in range(9)],p))
    zero=not any(pencil);assert zero==expected
    controls.append({'prime':p,'h':h,'g':g,'lambda_values':list(range(10)),'determinants':pencil,'identically_zero_by_degree9':zero,'all_six_commutators_zero':True})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'controls':controls,'scope':'Exact whole-matrix finite-field controls, not a substitute for the characteristic-zero source identities.'}
(H/'runs/candidate_matrix_controls.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS two known parameter controls, ten pencil evaluations each, all matrix commutators; seconds',round(time.time()-start,3),flush=True)
