"""Generate all velocity and disk derivative checks for the two lower charts.

swarm/sw run X324 -u swarm/X324/emit_affine.py
Read the exact lower_*.txt lists. Add only two auxiliary W5 entries per chart.
Their derivatives already occur in the ordered contraction bank. All identities
are checked in the kernel, allowing arbitrary upper profile constants.
"""
from math import lcm
import sys
import traceback

import adjoint as ad
from emit_arithmetic import CHART, header, footer, terms, record
from emit_values import pack, HERE
from emit_physical import parse, SRC, ident, physical
from emit_sparse import source
from factors import frame, split_one
from raw_contract import data

COMP = 'NLt'
PARTS = 'FWUV'


def start(a,imports):
    return header(f'Speed{a}',imports,'emit_affine')+[
        'open Sparse QS.Fifth.Affine Pressure RankDisk DiskRows Quartic','']


def extra(a):
    p,X = data(a)
    out = []
    dens = []
    vel = frame(p.W(X),5,'orth')
    for col,f in zip('NL',vel):
        name = f'W5.{col}'
        entries = split_one(name,5,f,metric=False)
        row = []
        for i,k,e,key,z in entries:
            d,_ = pack(z,CHART)
            row.append(f'⟨{i},{k},{e},⟨{d}, {terms(d*z)}⟩⟩')
            dens.append(d)
        out += [f'def {source(name)} : List Atom :=','  ['+',\n   '.join(row)+']','']
        print('  ',name,len(entries),'extra atoms')
    for row in (HERE/f'lower_{a}.txt').read_text().splitlines():
        toks = row.split()
        if len(toks)==6 and toks[0][0]!='#' and toks[1].isdigit():
            dens.append(int(toks[5]))
    D = lcm(*dens)
    print('  common denominator',D)
    return out,D


def slot(t,m,c):
    return source(f'{t}{m}.{c}') if (0<m<5 or t=='W') else '[]'


def checks(a,bank):
    others,D = extra(a)
    allnames = set()
    for part in PARTS:
        out = start(a,[f'FifthForms{a}','FifthVelocity'] if part=='F' else [f'FifthMove{a}F'])
        if part=='F': out+=others
        proof = []
        def check(n,expr):
            assert n in bank or n in ('W5.N','W5.L')
            assert n not in allnames
            allnames.add(n)
            tag = 'check_'+ident(n)
            proof.append(tag)
            out.extend([f'theorem {tag} : agrees {D} {source(n)}',
                        f'    ({expr}) = true := by decide +kernel',''])
        if part=='F':
            for m in range(1,5):
                N,L,T = [slot('V',m,c) for c in COMP]
                for c,z in zip(COMP,(N,L,T)):
                    out += [f'theorem bit{m}{c} : reduced {z} = true := by decide +kernel','']
                check(f'F{m}.N',f'termsN {a} {N} {L} {T}')
                check(f'F{m}.L',f'termsL {a} {N} {L}')
                check(f'F{m}.t',f'termsT {N} {T}')
        if part=='W':
            for m in range(1,6):
                for c in COMP:
                    args = [slot('F',m,c)]+[slot('V',m-i,c) for i in [0,2,4]]
                    check(f'W{m}.{c}',f'termsW {a} {m} '+' '.join(args))
        if part in 'UV':
            op = part.lower()
            for n,m in bank.items():
                if n.startswith('d'+op+'.'):
                    check(n,f'{op}Terms {source(n[3:])}'+(f' {m+1}' if op=='u' else ''))
        assert len(proof)=={'F':12,'W':15,'U':24,'V':24}[part]
        record(f'FifthMove{a}{part}','\n'.join(out+footer(f'Speed{a}',proof[0],proof[-1])))
    assert len(allnames)==75
    return allnames


def name(n):
    return 'h'+ident(n)


def prop(n,m):
    h = physical(n,m).replace('(q *', '(Pressure.q *')
    assert h.startswith(f'part l {m} ')
    return f'Cell d S ω y {source(n)} {m} '+h[len(f'part l {m} '):]


def connect(a,bank,known):
    ns = f'Speed{a}'
    out = start(a,['FifthActual']+[f'FifthMove{a}{p}' for p in PARTS])
    out+=['structure Base (d : PressureData) (S : Set ℝ) (ω : ℝ) (y : ℕ → ℝ) : Prop where']
    base = [n for n in bank if n in SRC or n.startswith('V')]
    assert len(base)==17
    out.extend(f'  {ident(n)} : {prop(n,bank[n])}' for n in base)
    out+=['','theorem fill {d : PressureData} {S : Set ℝ} {A ω : ℝ} {y : ℕ → ℝ}',
          f'    (ctx : Frame d S {a} A ω y) (lower : Base d S ω y) :',
          '    ∀ l ∈ S, named y (d.k l) (-η d ω l) = physical d l := by']
    ends = [t+str(m)+'.'+c for t,m in [('V',0),('V',5),('F',5),('F',0)] for c in COMP]
    out+=['  obtain ⟨'+','.join(map(name,ends))+'⟩ := ends d S ω y']
    for n in base: out.append(f'  have {name(n)} := lower.{ident(n)}')
    seen = set(ends+base)
    def step(n,m,expr):
        assert n in known and n not in seen
        out.extend([f'  have {name(n)} : {prop(n,m)} :=',
                    f'    {expr} check_{ident(n)}'])
        seen.add(n)
    for m in range(1,5):
        N,L,T = [name(f'V{m}.{c}') for c in COMP]
        step(f'F{m}.N',m,f'ctx.of_N (X := shape d 4) {N} {L} {T} bit{m}N')
        step(f'F{m}.L',m,f'ctx.of_L (X := shape d 4) {N} {L} bit{m}L')
        step(f'F{m}.t',m,f'ctx.of_T (X := shape d 4) (by decide) {N} {T} bit{m}t')
    for m in range(1,6):
        for c in COMP:
            args = [name(f'F{m}.{c}')]+[name(f'V{max(0,m-i)}.{c}') for i in (0,2,4)]
            step(f'W{m}.{c}',m,f'ctx.of_W (m := {m}) '+' '.join(args))
    for n,m in bank.items():
        if n.startswith(('du.','dv.')):
            step(n,m,f'ctx.of_{n[1]} (m := {m}) {name(n[3:])}')
    assert set(bank)<=seen and len(seen)==len(known)+len(ends)+len(base)
    out += ['  intro l hl']
    # The degree-zero tangent is a singleton with a named denominator-one factor.
    for c in COMP:
        n = 'F0.'+c
        out += [f'  have e0{c} : factor y (d.k l) (-η d ω l) {source(n)} =',
                f'      {physical(n,0)} := {name(n)} l hl']
    rewrites = [('e0'+n[-1]) if n.startswith('F0') else (name(n)+' l hl') for n in bank]
    out+=['  simp only [named, physical,', '    '+',\n    '.join(
        ', '.join(rewrites[i:i+4]) for i in range(0,len(rewrites),4))+']','']
    record(f'FifthFilled{a}','\n'.join(out+footer(ns,'fill')))


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    assert CHART[29]=='j4' and CHART[10]=='j2' and CHART[4]=='I2'
    for a in map(int,sys.argv[1] if len(sys.argv)>1 else '12'):
        print('Type',a)
        bank,_ = parse(a)
        known = checks(a,bank)
        connect(a,bank,known)
    print('PASS. Wrote 75 velocity or derivative checks per chart. 17 lower input fields remain.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
