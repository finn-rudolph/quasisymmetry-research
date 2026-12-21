"""Generate raw signed products for the selected lower residual coefficients.

swarm/sw run X324 -u swarm/X324/emit_products.py
Run replay_lean.sh and replay_arithmetic.sh first to import the chart and slot data.
Each output module groups a residual or consecutive columns of that residual.
"""
import sys
import traceback
from math import prod

import adjoint as ad
from emit_arithmetic import Contraction, CHART, SCRATCH, terms, header, footer, record
from emit_values import pack, HERE

GROUPS = {1:['C0','C1','C23','E','G','J01','J2','J34'],
          2:['C','E','G','J01','J23']}


def group(t,s):
    h,i,_,_ = s.key
    groups = [g for g in GROUPS[t.a] if g[0]==h and (len(g)==1 or str(i) in g[1:])]
    assert len(groups)==1
    return groups[0]


def catalog(t):
    out = header(t.ns,['FifthProducts','FifthSlots'+str(t.a)],'emit_products')
    for i,(d,z) in enumerate(t.factors):
        out.append(f'def fac{i} : Factor := ⟨{d}, {terms(d*z)}⟩')
    record('FifthCatalog'+str(t.a),'\n'.join(out+['']+footer(t.ns)))


def line(t,s,elem):
    z,ids = elem
    e = 6 if s.key[0]=='C' else 1
    # Undo the scale, including the 1/6 on terminal. One original term has
    # only a small integer and possibly a single A from b² reduction.
    ds = prod(t.factors[i][0] for i in ids)
    before = z*(e*ds)/s.denom
    d1,[(m,mult)] = pack(before,CHART)
    d2,[(n,cleared)] = pack(z,CHART)
    assert d1==d2==1 and m==n and m in (0,1)
    assert mult*s.denom == cleared*e*ds and ds>0
    assert 1<=len(ids)<=3 and abs(mult)<=12
    byA = 'true' if m==1 else 'false'
    return f'⟨{mult}, {byA}, ['+', '.join('fac'+str(i) for i in ids)+f'], {cleared}⟩'


def block(t,g):
    ss = [s for s in t.entries.values() if group(t,s)==g]
    e = 6 if g[0]=='C' else 1
    out = header(t.ns,['FifthCatalog'+str(t.a)],'emit_products')
    for s in ss:
        z = '[\n  '+',\n  '.join(line(t,s,k) for k in s.products)+']' if s.products else '[]'
        out += [f'def row{s.idx} : List Piece := '+z,'',
                f'theorem check{s.idx} : checkSlot {s.denom} {e} row{s.idx} slot{s.idx} = true := by',
                '  decide +kernel','']
    out += [f'structure Sums{g} (f : Forces) (y : ℕ → ℝ) : Prop where']
    for s in ss:
        out.append(f'  eq{s.idx} : sourceSum y row{s.idx} = {e} * {s.read}')
    out += ['','variable {f : Forces} {y : ℕ → ℝ}','']
    for s in ss:
        body = 'exact' if s.denom!=1 else 'simpa only [Nat.cast_one] using'
        eq = f'hs.eq{s.idx}' if e!=1 else f'(by rw [Nat.cast_one]; exact hs.eq{s.idx})'
        out += [f'theorem Sums{g}.slot_eq{s.idx} (hs : Sums{g} f y)',
                '    (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) :',
                f'    eval y slot{s.idx} = {s.denom} * {s.read} := by',
                f'  {body} slot_ok y h01 h23 {s.denom} {e} row{s.idx} slot{s.idx} check{s.idx} (by decide)',
                f'    ({s.read}) {eq}','']
    print(' ',g,len(ss),'slots,',sum(len(s.products) for s in ss),'summands,',
          sum(s.cost for s in ss),'term products')
    record(f'FifthBlock{t.a}{g}','\n'.join(out+footer(t.ns,'Sums'+g+'.slot_eq'+str(ss[0].idx))))


def assemble(t):
    imports = [f'FifthBlock{t.a}{g}' for g in GROUPS[t.a]]
    out = header(t.ns,imports,'emit_products')
    out += ['structure Sums (f : Forces) (y : ℕ → ℝ) : Prop where']
    for g in GROUPS[t.a]:
        out.append(f'  from{g} : Sums{g} f y')
    out += ['','theorem Sums.slots {f : Forces} {y : ℕ → ℝ} (h : Sums f y)',
            '    (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) : Slots f y where']
    for s in t.entries.values():
        out.append(f'  eq{s.idx} := h.from{group(t,s)}.slot_eq{s.idx} h01 h23')
    record('FifthBank'+str(t.a),'\n'.join(out+['']+footer(t.ns,'Sums.slots')))


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    SCRATCH.mkdir(exist_ok=True)
    for i in (sys.argv[1] if len(sys.argv)>1 else '12'):
        t = Contraction(int(i))
        manifest = HERE/f'raw_slots_{i}.txt'
        assert manifest.exists(), 'run emit_arithmetic.py first'
        records = manifest.read_text().splitlines()
        for s in t.entries.values():
            fields = records[s.idx+2].split()
            assert [str(s.idx),*map(str,s.key)]==fields[:5]
            assert list(map(int,fields[6:10]))==[s.denom,len(s.products),s.cost,len(s.value)]
        off = len(t.entries)+3
        assert len(records)==off+len(t.factors)
        for k,(d,z) in enumerate(t.factors):
            row = records[k+off].split()
            assert list(map(int,row[:4]))==[k,d,len(z),t.occ[k]]
            assert row[4:]==sorted(t.aliases[k])
        catalog(t)
        for g in GROUPS[t.a]: block(t,g)
        assemble(t)
    print('PASS. Source names, keys, all signed summands and integer clearing verified.')

if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
