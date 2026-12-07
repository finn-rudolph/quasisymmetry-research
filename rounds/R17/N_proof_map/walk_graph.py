"""Walk the knowledge graph from (N) [2f15dd88] down its proof: assumes + depends_on of the evidence entries
that carry each fact's status (whole-statement entries at level proved/exact).  Prints one block per fact.

Usage: swarm/sw run S2 rounds/R17/N_proof_map/walk_graph.py [root_id ...] > rounds/R17/N_proof_map/walk.txt
Reads knowledge/graph/*.md only (standard library, Python >= 3.11 for tomllib).
"""
import sys, tomllib, pathlib

G = pathlib.Path(__file__).resolve().parents[3] / "knowledge" / "graph"


def load(i):
    t = (G / f"{i}.md").read_text()
    parts = t.split("+++")
    return tomllib.loads(parts[1])


def ids(edges):
    return [e.split("|")[0] for e in edges or []]


def main(roots):
    seen, order, stack = set(), [], list(roots)
    kids = {}
    while stack:
        i = stack.pop(0)
        if i in seen:
            continue
        seen.add(i)
        f = load(i)
        order.append((i, f))
        ev = f.get("evidence", [])
        main_ev = [e for e in ev if not e.get("covers") and e.get("level") in ("proved", "exact")]
        deps = ids(f.get("assumes"))
        for e in (main_ev or ev[:1]):
            deps += ids(e.get("depends_on"))
        deps = [d for d in dict.fromkeys(deps)]
        kids[i] = deps
        stack += [d for d in deps if d not in seen]
    for i, f in order:
        ev = f.get("evidence", [])
        main_ev = [e for e in ev if not e.get("covers") and e.get("level") in ("proved", "exact")] or ev[:1]
        print(f"== {i} | {f['title']} | {f.get('kind')} | {f.get('status')}")
        for e in main_ev:
            print(f"   ev: {e.get('level')} | {e.get('grade')} | engines={e.get('engines','')} | primes={e.get('primes','')}")
            print(f"   files: {e.get('files', [])}")
            if e.get("checked_by"):
                print(f"   checked_by: {ids(e.get('checked_by'))}")
        print(f"   uses: {kids[i]}")
    print(f"\n{len(order)} facts")


if __name__ == "__main__":
    main(sys.argv[1:] or ["2f15dd88"])
