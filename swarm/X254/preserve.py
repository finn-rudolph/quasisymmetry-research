"""Check the migration against the exact launch texts of X254 from 8b508b7."""
from pathlib import Path
import re
import hashlib
import subprocess as sp
import tempfile
import sys
from collections import Counter

prefix = 'QuarticRigidity'
qs = Path('lean-pressure/QS')
original = '8b508b7'
sys.path.insert(0, str(qs.parent/'gen'))
import quartic_half_split as split


def name(p):
    return p.stem.removeprefix(prefix)


def digest(s):
    return hashlib.sha256(s.encode()).digest()


def original_shape(old):
    """Reconstruct the original exact y5 rows, including order and scale."""
    split.OUT = old
    entry, b, norm = split.entry, split.b, split.norm
    n, l, t = (entry('Third','x3'+m) for m in 'NLT')
    a4 = entry('Long','a4')
    b4 = entry('Jac','b4')
    f4 = entry('Free','f4')
    nkeys = norm(list(n[1]) + list(a4[1]))
    lkeys = norm(norm(list(l[1])+list(b4[1]))+[(4,0)])
    pu = b.shiftUO(entry('Pu','pu3'))
    pv = b.shiftVO(entry('Pv','pv3'))
    t4 = b.mulO(b.B,b.cstO(4,{0:1}),b.hcO(4,b.addO(pu,pv)))
    t5 = entry('Euler5','t5')
    t4keys = split.keys_product([(0,0)], [k for k in norm(list(pu[1])+list(pv[1])) if sum(k)==4])
    tkeys = norm(norm(list(t[1])+t4keys) + list(t5[1]))
    n = b.addO(n,a4)
    l = b.addO(b.subO(l,b4),b.mulO(b.B,f4,b.powO(b.B,b.U,4)))
    t = b.subO(b.subO(t,t4),t5)
    split.OUT = qs/'Data'
    assert split.y_tables() == (n,l,t)
    assert [list(tab) for _,tab in split.y_tables()] == [nkeys,lkeys,tkeys]
    print('Exact y5 rows, order and scales match X225')


def extract(paths):
    defs, targets = {}, {}
    for p in paths:
        s = p.read_text()
        ns = re.search('^namespace (.*)',s,re.M)[1]
        for k,b in re.findall(r'^def (\w+) (.+?)(?=\n\n|\n(?:def|theorem) )', s, re.S|re.M):
            if 'nat_lit' in b or 'List.flatten' in b:
                key = ns+'.'+k
                assert key not in defs
                defs[key] = digest(b)
        for k,b in re.findall(r'^theorem (\w+) (.+?) :=(?= by|\n)', s, re.S|re.M):
            key = ns+'.'+k
            assert key not in targets
            targets[key] = ''.join(b.split())
    return defs,targets


def compare(base):
    old = base / qs / 'Proofs'
    data = qs/'Data'
    proof = qs/'Proofs'
    before = [old/Path(l.split()[1]).name for lane in ['X209','X225']
              for l in Path(f'swarm/{lane}/generated.txt').read_text().splitlines()]
    before += [old/'QuarticRigidityHalfBasisC52.lean']
    emitted = sorted(data.glob(prefix+'*.lean'))
    after = emitted + [proof/p.name for p in before if (proof/p.name).exists()]
    a,u = extract(before)
    b,v = extract(after)
    original_shape(old)
    added = {k for k in b if re.fullmatch(r'QS\.Quartic\.Ellipse\.Half\.y5[NLT]_.+',k)}
    same = {k:d for k,d in b.items() if k not in added}
    assert same.items() <= a.items(), [k for k in same if k not in a or same[k]!=a[k]][:20]
    print('All retained literal definitions match', len(same), 'of', len(a))
    print('Removed literal prefixes', sorted({k.split('.')[-1].split('_')[0] for k in a.keys()-b.keys()}))
    changes = {k for k in v.keys()&u.keys() if v[k]!=u[k]}
    print('Changed checks', len(changes), sorted(k.split('.')[-1] for k in changes))
    assert v.keys()-u.keys() == {'QS.Quartic.Ellipse.'+side+'.checks'+str(i)
                                 for side in ('Full','Half') for i in range(2,6 if side=='Full' else 5)} | {
                                 'QS.Quartic.Ellipse.Half.y5_check'}, v.keys()-u.keys()
    for k in changes:
        short=k.split('.')[-1]
        if short in ('jc32_check','bq3_check','bq4_check'):
            assert v[k].startswith(':finalCheck6464'+short[:-6]) and '(terminalO' in v[k]
            continue
        assert short.endswith('_check') and v[k].startswith(':eqvO(')
        assert v[k].endswith(')'+short[:-6]+'=true')
    for k in ('pu23_check','pv32_check','pu23_rep','pv32_rep','transferGuard',
              'transferRemainder','transferC52','jetC52_check','last'):
        key = 'QS.Quartic.Ellipse.Half.'+k
        assert u[key] == v[key]
    print('Half C52 checks, guards and applications have the original signatures')
    def split_body(p):
        body=p.read_text().split('set_option maxRecDepth 65536')[1].split('\nend\n')[0]
        return ''.join(body.split())
    # Concatenate in dependency order, independent of file and list sizes.
    groups = {
        'Normal': 'LongN LongL LongT Normal',
        'Binormal': 'MinorN MinorL CrossNLBack CrossNL CrossLNBack CrossLN MinorT Jacobian Binormal',
        'Wind': ('Checks Support TorsionL AlongN WindNRows WindN DerivativeL AlongL '
                 'WindLRows WindL WindTRows WindT'),
        'OUTU': 'Keys OUTUN OUTUL OUTUT OUTU',
        'OUTV': 'OUTVN OUTVL OUTVT OUTV',
    }
    for group, members in groups.items():
        parts = []
        for member in members.split():
            stem = prefix+'HalfSplit'+member
            parts.extend(sorted(old.glob(stem+'Data*.lean'),
                                key=lambda p: int(p.stem.split('Data')[-1])))
            parts.append(old / (stem+'.lean'))
        assert split_body(data / (prefix+'HalfSplit'+group+'.lean')) == ''.join(map(split_body,parts)), group
    print('All endpoint checkpoint bodies match the original in dependency order')
    print('Data bytes',sum(p.stat().st_size for p in emitted), 'largest', max(p.stat().st_size for p in emitted))
    seen = set()
    def visit(path):
        if path in seen: return
        seen.add(path)
        for mod in re.findall(r'^(?:public )?import (QS\.(?:Proofs|Data|Lib)\.QuarticRigidity\w*)',
                              path.read_text(),re.M):
            visit(qs.parent/(mod.replace('.','/')+'.lean'))
    visit(proof / 'QuarticRigidity.lean')
    assert set(emitted)<=seen
    print('Modules reached by 23',Counter(p.parent.name for p in seen))


with tempfile.TemporaryDirectory() as out:
    sp.run(['tar','-xf','-','-C',out],check=True,
           input=sp.check_output(['git','archive',original,str(qs/'Proofs'/'QuarticRigidity*')]))
    compare(Path(out))
