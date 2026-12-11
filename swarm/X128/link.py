"""Verify the jet-table bridge to the two actual frozen Lean rows over Q."""
from ast import literal_eval
from hashlib import sha256
import re
from rows import CTX, SOURCE, ROOT, ff, v, normalize, read

TARGET = ROOT / 'lean/QS/Statements/CurvePoleCells.lean'
HASH = '732df071c46d348159c19ea203eaf42ca25a43b57475cca1f20dd0ec42fb3264'

def check():
    assert sha256(TARGET.read_bytes()).hexdigest()==HASH
    fields = ff.field()
    fld = {k:p.compose(*CTX.gens()[:len(ff.SOURCE)],ctx=CTX) for k,p in fields.items()}
    coords = ff.COORD + ff.INVERSE
    rates = [fld['D_'+k] for k in ff.COORD]
    rates.extend(-v[inv]**2*fld['D_'+base] for inv,base in zip(ff.INVERSE,'tcd'))
    def D(f):
        return normalize(sum((rate*f.derivative(SOURCE.index(n)) for n,rate in zip(coords,rates)),CTX.constant(0)))
    sub = dict(v)
    for un,rn in [('u','r'),('v','s')]:
        jet = v[un]
        for j in range(2,6):
            jet = normalize(D(jet)+v[un]*jet)
            sub[rn+str(j)] = jet
    lean = ff.FROZEN.read_text()
    for name in ('R1_W12','R2_W21'):
        js = read('rows_jet.txt',name,CTX)
        chart = read('rows_chart.txt',name,CTX)
        assert normalize(js.compose(*[sub[k] for k in SOURCE],ctx=CTX))==normalize(chart), name
        pattern = rf'def {name} : TermTable where\s+scale := 1 / (\d+)\s+chunks := \[([^\]]+)\]'
        scale, blocks = re.search(pattern,lean).groups()
        terms = {}
        for block in blocks.split(','):
            rows = literal_eval(re.search(rf'def {block.strip()} : List .*? :=\s+(\[[^\]]+\])',lean)[1])
            for cf,code in rows:
                e = [0]*len(SOURCE)
                while code:
                    code,i = divmod(code-1,24)
                    e[i] += 1
                assert tuple(e) not in terms
                terms[tuple(e)] = ff.fmpq(cf,int(scale))
        assert CTX.from_dict(terms)==chart
        print(name,'jet to chart to frozen table:',len(js),len(chart),flush=True)

if __name__=='__main__':
    check()
