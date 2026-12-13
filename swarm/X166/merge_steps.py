"""Assemble the eight restored steps per field without changing them."""
from __future__ import annotations
import json
import sys
import traceback
import trace as tr
from audit import load


INPUTS=("restored_steps","tip_restored","range_restored")
TAGS=("E","response","joint","root","capped","tip","tipcap","range")


def main():
    runs=[load(path) for path in INPUTS]
    cases=[]
    for key in ("QA0","QH0"):
        parts=[next(c for c in run if c["key"]==key) for run in runs]
        case={k:parts[0][k] for k in ("key","edge","source_hash")}
        if any(p[k]!=case[k] for k in case for p in parts):
            raise ValueError("Different starting fields or fluxes")
        rows=[r for p in parts for r in p["rows"]]
        if sorted(r["score"] for r in rows)!=sorted(TAGS) or any(r["budget"]!=2. for r in rows):
            raise ValueError("Wrong count or budget")
        case.update(files=list(INPUTS),rows=rows)
        cases.append(case)
        print(key,case["edge"],[(v["score"],v["length"]) for v in rows])
    path=tr.HERE/"all_restored.json"
    path.write_text(json.dumps(cases,indent=1,allow_nan=False)+"\n")
    print("DONE",path.name,path.stat().st_size)


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
