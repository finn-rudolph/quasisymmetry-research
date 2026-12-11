"""Stage the balanced integer sums of the frozen C1 derivative checker.

    swarm/sw run X134 lean/gen/derivative_replay.py
"""
import argparse
import re
from dataclasses import dataclass
from series_replay import Writer, DATA, LEAN, TERM, integer

ROWS = (2,4,5,7,8)
OPENS = 'QS.Cert QS.Cert.DerivReplay QS.Cert.Data.NZeroC1'
PREFIX = 'QS.Cert.'


def packed(expr):
    return 'unpack (eval% pack '+expr+')'


@dataclass
class Node:
    proof: str
    value: str
    count: int
    height: int
    imports: set


def public(row):
    mod=f'NZeroC1Row{row}Accept'
    return (f'namespace QS\n\npublic theorem {mod}.proof : {mod} :=\n  Cert.NZeroC1Deriv{row}.accepted\n\nend QS',
            [f'QS.Proofs.NZeroC1Deriv{row}'])


def generate(w,row):
    group,order=divmod(row,3)
    assert order in (1,2)
    src=(DATA/f'NZeroC1Group{group}.lean').read_text()
    den=int(re.search(rf'^def den{row} : ℤ := (\d+)',src,re.M)[1])
    fields=(DATA/'NZeroC1Field.lean').read_text()
    bias=int(re.search(r'^def bias : ℕ := (\d+)',fields,re.M)[1])
    root=f'NZeroC1Deriv{row}'; raw=root+'Input'; var=root+'Vars'; source=f'row{row-1}'
    chunks=[]
    for p in sorted(DATA.glob(f'NZeroC1Row{row-1}Block*.lean')):
        chunks+=re.findall(rf'^def ({source}Block\d+_\d+) : CPoly',p.read_text(),re.M)
    chunks.sort(key=lambda n:tuple(map(int,re.search(r'Block(\d+)_(\d+)',n).groups())))
    assert chunks
    data_options=['set_option maxRecDepth 100000'] if len(chunks)>16 else []
    rawdefs=['set_option maxRecDepth 32000']
    if len(chunks)>16:
        parts=[f'part{i}' for i in range(len(chunks))]
        rawdefs += [f'def {part} : CPoly := delta% {chunk}' for part,chunk in zip(parts,chunks)]
    else:
        parts=['delta% '+c for c in chunks]
    rawdefs.append('def source : CPoly := List.flatten [\n  '+',\n  '.join(parts)+']')
    w.write('Data',raw,['Mathlib.Util.TermReduce',f'QS.Data.NZeroC1Group{group}'],rawdefs,
            opens=OPENS.replace('QS.Cert.DerivReplay ',''))
    srcname='QS.Cert.Data.'+raw+'.source'
    scaled=f'(shiftP den{row} 0 {source})'
    fieldterms=[]
    for j in range(7):
        part=fields.split(f'def f{j}_0 :')[1].split(f'def f{j} :')[0]
        fieldterms.append([(int(c) if tag=='ofNat' else -1-int(c),int(m)) for tag,c,m in TERM.findall(part)])
    assert len(sum(fieldterms,[]))==229
    # Keep native compilation and each of the seven derivative-variable checks independent.
    nodes=[]
    for j,terms in enumerate(fieldterms):
        mod=var+str(j); val=f'QS.Cert.Data.{mod}.value'; pr=f'QS.Cert.{mod}.checked'
        w.write('Data',mod,['QS.Lib.CertDerivReplay','QS.Data.'+raw],
                [*data_options,f'def value : CPoly := '+packed(f'(var {bias} {order} {j} (shift {den} 0 {srcname}))')],opens=OPENS,native=True)
        w.write('Proofs',mod,['QS.Data.'+mod],['set_option maxRecDepth 100000',
                f'theorem checked : derivVar bias {order} {j} {scaled} = {val} :=\n  beq_iff_eq.mp (by decide +kernel)'],
                ns='QS.Cert.'+mod,opens=OPENS)
        for c,m in terms:
            args=f'{integer(c)} (nat_lit {m})'
            nodes.append(Node(f'(Node.leaf {j} {val} {pr} {args})',f'(shift {args} {val})',1,0,{mod}))
    serial=0
    def stage(a):
        nonlocal serial
        mod=f'{root}Sum{serial}'; serial+=1
        val=f'QS.Cert.Data.{mod}.value'; name='QS.Cert.'+mod+'.node'
        mods=sorted(a.imports)
        w.write('Data',mod,['QS.Data.'+m for m in mods],[*data_options,f'def value : CPoly := '+packed(a.value)],opens=OPENS,native=True)
        w.write('Proofs',mod,['QS.Data.'+mod,*['QS.Proofs.'+m for m in mods]],['noncomputable section',
                'set_option maxRecDepth 100000',
                f'def compute : Node bias {order} {scaled} :=\n  {a.proof}',
                '-- A bounded decision checks the whole sorted sum against its proposed coefficients.\n'
                f'set_option maxHeartbeats 3200000 in\ndef node : Node bias {order} {scaled} :=\n  compute.record {val} (by decide +kernel)','end'],
                ns='QS.Cert.'+mod,opens=OPENS)
        return Node(name,val,a.count,a.height,{mod})
    while len(nodes)>1:
        nxt=[]
        for i in range(0,len(nodes)-1,2):
            a,b=nodes[i:i+2]
            n=Node(f'(Node.plus {a.proof} {b.proof})',f'(plus {a.value} {b.value})',a.count+b.count,max(a.height,b.height)+1,a.imports|b.imports)
            if n.height>=3:
                n=stage(n)
            nxt.append(n)
        if len(nodes)%2:nxt.append(nodes[-1])
        nodes=nxt
    a=nodes[0]; st=f'NZeroC1Row{row}Accept'
    q=f'(addP (shiftP (den{row-1} * fieldDen) 0 row{row}) (negP (mulP (shiftP den{row} 0 log{group}) row{row-1})))'
    w.write('Proofs',root,['QS.Statements.'+st,*['QS.Proofs.'+m for m in sorted(a.imports)]],['set_option maxRecDepth 100000',
            '-- The last two operands can comprise tens of thousands of integer terms.\n'
            'set_option maxHeartbeats 3200000 in\n'
            f'theorem accepted : QS.{st} := by\n  refine ⟨by decide +kernel, ?_⟩\n'
            f'  exact finish bias {order} components {scaled} {q} {a.proof}\n    (by decide +kernel) (by decide +kernel) (by decide +kernel)'],ns='QS.Cert.'+root,opens=OPENS)
    f=LEAN/'QS/Proofs'/(st+'.lean'); header=f.read_text().split('public import ')[0]; body,imps=public(row)
    f.write_text(header+'public import QS.Statements.'+st+'\n'+''.join('import '+m+'\n' for m in imps)+'\n'+body+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--rows',nargs='+',type=int,default=list(ROWS)); opts=ap.parse_args()
    w=Writer('derivative_replay')
    for row in opts.rows: generate(w,row)
    w.register()
