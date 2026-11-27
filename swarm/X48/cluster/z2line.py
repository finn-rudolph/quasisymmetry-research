# Last updated 2026-11-27 09:43 by X48
"""Write the weighted I105 generic-line targets from the selected-minor plane input."""
import argparse
from pathlib import Path
from qslib import msolve, weights


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plane",type=Path)
    ap.add_argument("directory",type=Path)
    args = ap.parse_args()
    parsed, digest = weights.read_input(args.plane)
    assert digest == "ddc96c263326c312446f1c7ab865027ac1c4a1742eb793bd2293377fcfcaf7fd"
    line = weights.restrict_to_line(parsed, ("ph","ps"), (62912,57139), (1281,12968))
    args.directory.mkdir(parents=True, exist_ok=True)
    for w in (4,16):
        fs = weights.guard_reweighted(line,w)
        path = args.directory/f"Z2LINE_g{w}.ms"
        wr = msolve.write_input(path,fs,line.char,line.variables,keep_unused=True)
        print(path.name,wr.sha256,flush=True)


if __name__=="__main__":
    main()
