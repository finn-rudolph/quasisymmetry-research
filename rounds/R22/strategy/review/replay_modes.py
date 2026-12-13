"""Read-only replay of X34's six charts at 358b8de. No prior JSON regenerated."""
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

ref="358b8de"
base=Path("swarm/X34/x30")
seen=set()
checked=set()
def archived(path):
    name=str(path)
    assert name.startswith(("swarm/X34/","swarm/X30/")), name
    seen.add(name)
    return subprocess.check_output(["git","show",ref+":"+name])
def readtext(path,*args,**kwargs):
    return archived(path).decode("utf8")
def check_record(path,contents):
    assert path.name.endswith(("_audit.json","_verify.json"))
    want=json.loads(readtext(path))
    got=json.loads(contents)
    for item in [want,got]:
        item.pop("seconds",None)
    assert want==got and got["verified"]
    checked.add(str(path))
    return len(contents)
def run(name,*params):
    path=base/(name+".py")
    sys.argv=[str(path),*map(str,params)]
    capture=StringIO()
    with redirect_stdout(capture):
        exec(compile(readtext(path),str(path),"exec"),{"__name__":"__main__","__file__":str(path)})
    print(name,*params,capture.getvalue().strip().splitlines()[-1].split()[0],flush=True)
# Only the report sink is changed. All verifier inputs and programs are
# the original tracked blobs. Compare each transient JSON in memory.
with patch.object(Path,"write_text",check_record),patch.object(Path,"read_text",readtext),patch.object(Path,"read_bytes",archived):
    for mode in [3,4]:
        run("source_audit",mode)
        run("generic_verify",mode)
        for boundary in [0,1]: run("boundary_source_audit",mode,boundary)
    run("boundary_verify")
assert len(checked)==8
print(len(checked),"checked metadata records,",len(seen),"tracked files, all six exact charts PASS")
