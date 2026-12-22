"""Publication checks. Verification targets all publishable files, including untracked files.
The manifest pins dependencies by commit. The license text is compared verbatim.
"""
from public_text import *
import json
from hashlib import sha256
from pathlib import Path
terms={
'project labels':r'\b[XM][0-9]{2,}|(?i:\b(?:ORCH|ORCHESTRATOR|lane(?:s)?|companions?|swarm|R2[1-5]|QC|VERDICT|HAND[- ]?OFF|WORKTREE|register row|worker|subagent|codex|astra|claude|GPT|openai|archived? at|revision [a-f0-9]{6})\b)',
'project paths':r'(?i:(?:\b|/)(?:swarm|rounds|knowledge|rules|lean|cert|scratch)/|\bqsPressure\b|/home/|/Users/|/tmp/|\bQS[./]Tests\b|check_tests|DEPENDENCIES\.md|CALCULATIONS\.md|STATEMENTS\.md|interfaces\.py)',
'project wording':r'(?i:\b(?:review\w*|referee\w*|user|frozen|audit\w*|status|handover|worklog|pull request|unproved|WIP|TBD|FIXME|cluster|revision|hash of|committed|pending work|remaining gap|merge request|feedback|placeholder|code owner|project manager|sign[- ]off)\b)',
'email and machine references':r'(?i:(?<=[\w.%+-])@[\w.-]+\.[a-z]{2,}|\b(?:hostnames?|d92|localhost|node[0-9]+|login[0-9]+|workstation)\b)',
'hashes and IDs':r'\b(?=[a-f0-9]{7,64}\b)(?=[0-9a-f]*[a-f])(?=[a-f0-9]*\d)[0-9a-f]+\b|\[[a-f0-9]{7,12}\]|fc0f10e6|19cf36c',
'bare statement references':r"(?<![\w₀-₉])(?:0[1-9]|[0-4][0-9][′π']|23[FKH]|25[EC]|26C|29P)(?![\w₀-₉])|\b(?:of 41|12,? recentered|(?:companion|statement|theorem|lemma|proposition|proof of|see|by|from)\s+(?:0[1-9]|[1-3]\d|4[0-2]))\b",
}
numeric_cases=re.compile(r'(?<![\w₀-₉])(?:0[1-9]|[1-4][0-9][A-Z][a-z]?)(?![\w₀-₉])')
calculation_terms={'24G','16R','24C','12T','32E','30E','30M','10R','36A','13A','15A','24Y','18B','12J','32Er','29X','20R','12K'}
# Numeric coefficients, matrix entries and degree/slot labels are not references.
assertion_terms=re.compile(rb'\b(?:sorry|admit|axiom|unsafe|native_decide|run_tac|run_elab|implemented_by|elab|macro|extern)\b')
raw=re.compile(rb'\b[XM][0-9]{2,}|swarm|(?:\b|/)(?:rounds|knowledge|rules|lean)/|\b(?:ORCH|review(?:s|er|ed|ing)?|companion|the user|23F|qsPressure|QS[./]Tests)\b|29\xe2\x80\xb2|fc0f10e6|19cf36c|of 41\b|/home/|/tmp/|(?<=[a-zA-Z0-9_%+-])@[a-zA-Z0-9_.-]+\.[a-zA-Z]{2,}')
def report():
    cats={k:re.compile(p) for k,p in terms.items()}
    files_n=0
    hits=collections.Counter()
    math=collections.Counter()
    contexts=collections.Counter()
    code_words=collections.Counter()
    kept=collections.Counter()
    alias_files=collections.Counter()
    todos=[]
    count=0
    messages=[]
    def warn(kind,file,reason):
        hits[kind]+=1
        if hits[kind]<=12:messages.append((kind,file,reason[:168]))
    for p in files():
        rel=str(p.relative_to(ROOT))
        assert not p.is_symlink() and p.is_file()
        files_n+=1
        s=p.read_text()
        q=s.encode()
        if 'lean-pressure' in (rel+'\n'+s).lower():warn('old root',rel,'legacy directory')
        # Raw search includes literal executable strings and filenames.
        for m in raw.finditer(rel.encode()+b'\n'+q):
            warn('raw path, label or identity',rel,m.group().decode())
        if p.suffix=='.lean':
            c=strip_comments(s).encode()
            for m in assertion_terms.finditer(c):warn('Lean code',rel,m.group().decode())
            for m in re.finditer(rb'\b[fF]rozen\b',c):
                code_words[m.group().decode()]+=1
                kept[rel]+=1
        if p.suffix=='.py':
            for n in ast.walk(ast.parse(s)):
                if isinstance(n,ast.Name) and n.id=='m205' or isinstance(n,ast.alias) and n.asname=='m205':
                    alias_files[rel]+=1
        for line,value in text_frags(p,s):
            label=f'{rel}:{line}'
            count+=1
            v=' '.join(value.split())
            for k,pat in cats.items():
                for m in pat.finditer(v):
                    if p.suffix=='.md' and m.group() in ['02','03','04'] and v[m.start()-2:m.start()]=='_{':
                        contexts['coefficient subscripts']+=1
                    elif k=='project labels' and m.group() in {'Qc','qc','QC','R21'} and (rel.startswith('gen/transverse/') or rel in ['gen/rank_mixed_rows.py','QS/Proofs/FlatFrontierEstimatesMean.lean']):
                        contexts['symbols for equations and translates']+=1
                    elif m.group()=='feedback' and rel=='QS/Proofs/CoreZeroElimGradient.lean':
                        contexts['mathematical feedback term and determinant']+=1
                    elif k=='bare statement references' and any(a in v for a in ('20 by 20 matrices','moved from 31–34','moved from 19–24','slots from 19 on','scaled by 24','killed by 31','scaled by 16','divided by 24','Multiply by 32','divided by 12')):
                        contexts['matrix sizes, coordinates and factors']+=1
                    else:warn(k,label,v[max(0,m.start()-26):m.end()+45])
            for m in numeric_cases.finditer(v):
                if p.suffix=='.md' and m.group() in ['02','03','04'] and v[m.start()-2:m.start()]=='_{':continue
                if m.group() in calculation_terms:math[m.group()]+=1
                else:warn('unaccounted numeric tag',label,v[max(0,m.start()-25):m.end()+35])
            if 'TODO' in v:todos.append((label,v))
            if re.search(r'(?i:\bm205\b)',v):warn('numeric import alias in prose',label,v)
        if p.suffix in {'.md','.py','.lean'} and ('\x00' in s or any(w in s for w in ['\u200b','\u202e','\u202d','\u2066','\u2067','\u2068','\u2069'])):
            warn('invisible control character',rel,'')
    print(f'{files_n:,} files searched including filenames. {count:,} individual Lean comments, Python strings/comments and Markdown blocks examined.')
    for k in ['raw path, label or identity','old root',*terms,'unaccounted numeric tag','Lean code','invisible control character']:
        print('  '+k+':',hits[k])
    print('Other inspected mathematical occurrences:',dict(contexts))
    print('Inspected coefficients and heartbeat counts resembling numeric labels:',dict(sorted(math.items())))
    print('Code-only standalone Lean identifiers:',dict(code_words),dict(kept))
    print('Code-only lowercase Python import alias m205:',dict(alias_files))
    print('Placeholders:',todos)
    assert todos==[('README.md:8','TODO(author): link to the paper')]
    assert sum(code_words.values())==58
    assert sum(alias_files.values())==16 and set(alias_files)=={'gen/pressure_quartic_tables.py','gen/pressure_quartic_keys.py'}
    assert (ROOT/'LICENSE').read_bytes()==(MHD/'lean-pressure/.lake/packages/mathlib/LICENSE').read_bytes()
    print('Apache 2.0 text matches the local Mathlib license, byte for byte.')
    for v in messages:print(*v)
    if sum(hits.values()):raise SystemExit(1)
    print('PASS: no unresolved publication references, no flagged Lean commands or declarations.')
if __name__=='__main__':report()
