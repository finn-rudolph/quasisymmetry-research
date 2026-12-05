"""Match the returned prime bases and rational input against a fresh local export."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
from pole_paths import SCRATCH
from pole_system import write


def check():
    root=Path(__file__).resolve().parents[2]/"rounds/R16/cluster_out"
    for prime in (65521,49157,0):
        folder=root/("X87_fullspeed_real_q" if not prime else "X87_fullspeed_complex")
        if prime:folder/=str(prime)
        depth,weight=(6,4) if prime else (5,1)
        path=SCRATCH/f"returned_{prime}.ms"
        with redirect_stdout(StringIO()):write("fullscalar",depth,not prime,"none",{},path,prime,weight)
        digest=sha256(path.read_bytes()).hexdigest()
        log=folder/("write_6.txt" if prime else "write_rational.txt")
        assert log.read_text().splitlines()[-1].endswith(" "+digest)
        if prime:
            out=(folder/"complex_6.out").read_text()
            assert f"field characteristic: {prime}" in out
            assert re.fullmatch(r'\[\s*1\s*\]\s*:',out.strip().splitlines()[-1])
            assert "unit True basis length 1" in (folder/"solve_6_44.txt").read_text()
            print("prime",prime,"depth",depth,"generator SHA-256",digest,"returned basis [1]")
        else:
            assert (folder/"physical_Q.ms").read_bytes()==path.read_bytes()
            assert "timeout after 6600 s" in (folder/"rational_basis.txt").read_text()
            print("Q depth",depth,"generator SHA-256",digest,"6600 s limit reached, no basis")
    print("RETURNED_FULLSPEED_SYSTEMS_MATCH")


if __name__=="__main__":
    check()
