# Last updated 2026-11-22 23:00 by X41 (Codex), independent assistant
"""Independent native Python sparse-polynomial controls for exact certificates.
Two finite-field slices supplement the separate global Q identity replay.
"""
import ast,json,re,subprocess
from pathlib import Path
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    bp=HERE/'runs/candidate_weighted_basis.singcert';hp=HERE/'runs/candidate_obstruction_matrices.singcert';text=bp.read_text()+'\n'+hp.read_text();records=[]
    def split(s):
        pieces=[];depth=0;start=0
        for i,c in enumerate(s):
            depth+=c=='(';depth-=c==')'
            if c==',' and depth==0:pieces.append(s[start:i]);start=i+1
        pieces.append(s[start:]);return pieces
    sources={}
    for name in ['II','GG','TT','MX','MY','HH1','HH2','M1','M2']:
        match=re.search(r'(?:ideal|poly|matrix) '+name+r'(?:\[[0-9]+\])*\s*=([^;]+);',text);assert match,name;sources[name]=[ast.parse(s.strip().replace('^','**'),mode='eval').body for s in split(match[1])]
    for p in (65521,65519):
        def tidy(d):return {m:c%p for m,c in d.items() if c%p}
        def add(a,b):
            out=dict(a)
            for m,c in b.items():out[m]=out.get(m,0)+c
            return tidy(out)
        def scale(a,c):return tidy({m:v*c for m,v in a.items()})
        def mul(a,b):
            out={}
            for (x,y),u in a.items():
                for (xx,yy),v in b.items():m=(x+xx,y+yy);out[m]=out.get(m,0)+u*v
            return tidy(out)
        def power(a,n):
            assert n>=0;out={(0,0):1}
            while n:
                if n&1:out=mul(out,a)
                n//=2
                if n:a=mul(a,a)
            return out
        def evaluate(node):
            if isinstance(node,ast.Constant):assert isinstance(node.value,int);return tidy({(0,0):node.value})
            if isinstance(node,ast.Name):return {'h':{(0,0):1},'g':{(0,0):6},'X':{(1,0):1},'Y':{(0,1):1}}[node.id]
            if isinstance(node,ast.UnaryOp):assert isinstance(node.op,(ast.UAdd,ast.USub));return scale(evaluate(node.operand),-1 if isinstance(node.op,ast.USub) else 1)
            assert isinstance(node,ast.BinOp)
            if isinstance(node.op,ast.Pow):assert isinstance(node.right,ast.Constant) and isinstance(node.right.value,int);return power(evaluate(node.left),node.right.value)
            a,b=evaluate(node.left),evaluate(node.right)
            if isinstance(node.op,ast.Add):return add(a,b)
            if isinstance(node.op,ast.Sub):return add(a,scale(b,-1))
            if isinstance(node.op,ast.Mult):return mul(a,b)
            assert isinstance(node.op,ast.Div) and set(b)=={(0,0)};return scale(a,pow(b[(0,0)],-1,p))
        d={name:[evaluate(node) for node in values] for name,values in sources.items()};assert len(d['II'])==2 and len(d['GG'])==3 and len(d['TT'])==6
        for j in range(3):assert add(add(mul(d['II'][0],d['TT'][j]),mul(d['II'][1],d['TT'][3+j])),scale(d['GG'][j],-1))=={}
        def leading(f):return max(f,key=lambda m:(m[0]+2*m[1],m[1]))
        assert {leading(f) for f in d['GG']}=={(0,2),(3,1),(6,0)}
        def reduce(f):
            f=dict(f);rem={};steps=0
            while f:
                steps+=1;assert steps<10000;m=leading(f);c=f[m]
                for g in d['GG']:
                    e=leading(g)
                    if m[0]>=e[0] and m[1]>=e[1]:
                        term={(m[0]-e[0],m[1]-e[1]):c*pow(g[e],-1,p)%p};f=add(f,scale(mul(term,g),-1));break
                else:rem[m]=f.pop(m)
            return rem
        basis=[{(i,0):1} for i in range(6)]+[{(i,1):1} for i in range(3)];columns=0
        for matrix,poly in [('MX',{(1,0):1}),('MY',{(0,1):1}),('M1',d['HH1'][0]),('M2',d['HH2'][0])]:
            assert len(d[matrix])==81 and all(set(q)<={(0,0)} for q in d[matrix])
            for i in range(9):
                right={}
                for j in range(9):right=add(right,mul(basis[j],d[matrix][9*j+i]))
                assert not reduce(add(mul(poly,basis[i]),scale(right,-1)));columns+=1
        wrong={}
        for j in range(9):wrong=add(wrong,mul(basis[j],d['MX'][9*j]))
        assert reduce(add(add({(1,0):1},scale(wrong,-1)),{(0,0):-1}))
        records.append({'prime':p,'h':1,'g':6,'exact_lift_columns':3,'multiplication_columns':columns,'fault_injection_rejected':True});print('NATIVE_SPARSE_CONTROL_PASS',p,'columns',columns,flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','passed':True,'sources':{files.ref(bp):files.sha(bp),files.ref(hp):files.sha(hp)},'records':records,'scope':'Independent AST parser and native Python sparse multiplication/division at two good primes. Controls supplement global exact Q identity replay; no global theorem inferred from slices.'}
    (HERE/'runs/check_candidate_basis_native.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
