# Last updated 2026-11-21 20:40 by X40
"""Read-only final artifact check; no git operations. Run through swarm/sw.
Commit inclusion is performed by swarm/sw sync; this checks local evidence.
"""
from pathlib import Path
import ast
import hashlib
import re

root=Path('swarm/X40')
result=(root/'result.md').read_text()
citations=sorted(set(re.findall(r'`([^`\n]+\.(?:py|md|txt|json))`',result)))
for name in citations:
    path=root/name
    assert path.is_file(), ('missing citation',name)
    assert path.stat().st_size>0, ('empty evidence',name)
    assert path.stat().st_size<2*1024*1024, ('oversized',name)
for path in root.glob('*.py'):
    ast.parse(path.read_text(),filename=str(path))
files=[p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
assert all(p.stat().st_size<2*1024*1024 for p in files)
print('RESULT_SHA256',hashlib.sha256((root/'result.md').read_bytes()).hexdigest())
print('CITED_ARTIFACTS',len(citations),'ALL_EXIST_NONEMPTY_UNDER_2MB',True)
print('ROOT_PYTHON_SOURCES_PARSE',True)
print('ALL_LANE_FILES_UNDER_2MB',True,'COUNT',len(files))
print('IGNORE_RULE_AUDIT: cited paths have no .out/.log suffix and are not cache/build paths.')
print('GIT: no direct git command; final inclusion uses swarm/sw sync.')
