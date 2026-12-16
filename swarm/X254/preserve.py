"""Check the migration against the exact launch texts of X254 from 8b508b7."""
from pathlib import Path
import re
import hashlib
import subprocess as sp
import tempfile
from collections import Counter

prefix = 'QuarticRigidity'
qs = Path('lean-pressure/QS')
original = '8b508b7'


def name(p):
    return p.stem.removeprefix(prefix)


def digest(s):
    return hashlib.sha256(s.encode()).digest()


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
    assert b.items() <= a.items(), [k for k in b if k not in a or b[k]!=a[k]][:20]
    print('All retained literal definitions match', len(b), 'of', len(a))
    print('Removed literal prefixes', sorted({k.split('.')[-1].split('_')[0] for k in a.keys()-b.keys()}))
    changes = {k for k in v.keys()&u.keys() if v[k]!=u[k]}
    print('Changed checks', len(changes), sorted(k.split('.')[-1] for k in changes))
    assert not v.keys()-u.keys(), v.keys()-u.keys()
    for k in changes:
        short=k.split('.')[-1]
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
