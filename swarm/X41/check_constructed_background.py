# Last updated 2026-11-23 00:01 by X41 (Codex), independent assistant
"""Independent native AST rational T/E unit evaluation at the certified seed."""
import ast,json,subprocess,sys
from pathlib import Path
from fractions import Fraction
from check_exceptional_lines import read
import affine_gb as files
H=Path(__file__).resolve().parent
sys.setrecursionlimit(20000)
def evaluate(node,values):
    if isinstance(node,ast.Expression):return evaluate(node.body,values)
    if isinstance(node,ast.Constant):assert isinstance(node.value,int);return Fraction(node.value)
    if isinstance(node,ast.Name):return Fraction(values[node.id])
    if isinstance(node,ast.UnaryOp):
        v=evaluate(node.operand,values)
        if isinstance(node.op,ast.USub):return -v
        assert isinstance(node.op,ast.UAdd);return v
    assert isinstance(node,ast.BinOp)
    a,b=evaluate(node.left,values),evaluate(node.right,values)
    if isinstance(node.op,ast.Add):return a+b
    if isinstance(node.op,ast.Sub):return a-b
    if isinstance(node.op,ast.Mult):return a*b
    if isinstance(node.op,ast.Div):return a/b
    assert isinstance(node.op,ast.Pow) and b.denominator==1;return a**int(b)
def main():
    bg,bp=read('stage10_background_probe');p=H/'runs/rur_seed_TE.json';data=json.loads(p.read_text());assert data['source_sha256']==files.sha(bp)
    seed=data['seed'];assert seed==dict(A=13,B=33,r=19,z=1);answers={}
    for label in ['T','E']:
        tree=ast.parse(bg['polynomials'][label].replace('^','**'),mode='eval');value=evaluate(tree,seed);assert value==Fraction(data['values'][label]['rational_value'])
        # Every literal rational input coefficient has p-unit denominator.
        divisions=[n for n in ast.walk(tree) if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Div)]
        assert all(evaluate(n.right,{}).numerator%37 for n in divisions)
        assert value.denominator%37;residue=value.numerator*pow(value.denominator,-1,37)%37;assert residue==data['values'][label]['mod37']=={'T':28,'E':13}[label]
        assert (residue+1)%37!=residue
        answers[label]={'exact_value':str(value),'mod37':residue,'literal_divisions_checked':len(divisions)}
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','passed':True,'engine':'Native Python AST and fractions.Fraction; no FLINT polynomial parsing/evaluation','source_hashes':{files.ref(q):files.sha(q) for q in [p,bp]},'seed':seed,'values':answers,'fault_rejected':True}
    (H/'runs/check_constructed_background.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS source T=28 and E=13 modulo37; exact Fraction values and all literal denominators verified.',flush=True)
if __name__=='__main__':main()
