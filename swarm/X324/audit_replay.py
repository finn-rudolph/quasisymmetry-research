"""Audit the local dependency order, generated content and axiom reports.

swarm/sw run X324 -u swarm/X324/audit_replay.py
The named root is an elaborated scratch theorem. This audit checks the
reproduction bundle. It does not replace the Lean proof or a project build.
"""
import hashlib
from pathlib import Path
import re
import sys
import traceback

ROOT=Path(__file__).resolve().parent
SCRATCH=ROOT/'scratch'
ALLOWED={'propext','Classical.choice','Quot.sound'}
STAGES='lean arithmetic products sparse physical affine lower source'.split()


def scan(root,limit):
    known={}
    for file in list(ROOT.glob('emit_*.txt'))+[ROOT/'prepare_draft.txt']:
        for line in file.read_text().splitlines():
            match=re.match(r'(\w+)\.lean (?:bytes \d+ )?sha256(?:,|:)? ([a-f0-9]{64})',line)
            if match:
                name,sha=match.groups()
                assert name not in known,name
                known[name]=sha
    report={}
    for stage in STAGES[:STAGES.index(limit)+1]:
        path=ROOT/f'replay_{stage}.txt'
        lines=path.read_text().splitlines()
        assert lines[-1].startswith('PASS.'),path.name
        modules=[m for m in lines if re.fullmatch(r'(?:Fifth\w+|ConicFifthValues)',m)]
        print(stage,len(modules),'modules')
        assert modules,stage
        for m in modules:
            path=ROOT/(m+'.lean')
            scratch=not path.is_file()
            if scratch: path=SCRATCH/path.name
            raw=path.read_bytes()
            text=raw.decode()
            sha=hashlib.sha256(raw).hexdigest()
            if scratch: assert known.get(m)==sha,(m,sha,known.get(m))
            obj=SCRATCH/(m+'.olean')
            assert obj.stat().st_size>0,m
            name=m.removeprefix('Fifth').lower()
            log=ROOT/('lean_values.txt' if m=='ConicFifthValues' else name+'_lean.txt')
            stat=log.read_text()
            assert not re.search(r'error:|error\(|sorryAx|warning:',stat),(m,log.name)
            assert m not in report,m
            deps=re.findall(r'^(?:public )?import (\w+)$',text,re.M)
            assert all(d in report for d in deps),(m,deps)
            code=re.sub(r'/\-.*?\-/', '', text, flags=re.S)
            code=re.sub(r'--.*', '', code)
            assert not re.search(r'\b(sorry|admit|native_decide|axiom|unsafe)\b',code),m
            expected=re.findall(r'^#print axioms ([^\n ]+)',text,re.M)
            axioms={}
            for decl,ps in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",stat):
                ax={x.strip() for x in ps.split(',') if x.strip()}
                assert ax<=ALLOWED,(decl,ax)
                axioms[decl]=ax
            for decl in expected:
                if decl not in axioms:
                    assert f"'{decl}' does not depend on any axioms" in stat,(m,decl)
                    axioms[decl]=set()
            report[m]=(sha,len(raw),deps,axioms,scratch)
    assert root in report,root
    def visit(m):
        if m in closure: return
        closure.add(m)
        for d in report[m][2]: visit(d)
    closure=set()
    visit(root)
    for m,(sha,n,deps,ax,scratch) in report.items():
        print('+' if m in closure else '-',m,n,sha,','.join(deps) or '-')
    assert report[root][3],root
    print('Local modules',len(report),'root closure',len(closure),
          'generated sources in scratch',sum(v[4] for v in report.values()))
    print('Source bytes',sum(v[1] for v in report.values()),'axiom reports',sum(len(v[3]) for v in report.values()))
    for decl,axs in report[root][3].items(): print('Root',decl,', '.join(sorted(axs)))
    print('PASS. Ordered local imports, generated hashes, clean logs, standard axioms only.')


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        scan(*sys.argv[1:] if len(sys.argv)>1 else ('FifthVerified','source'))
    except Exception:
        traceback.print_exc()
        sys.exit(3)
