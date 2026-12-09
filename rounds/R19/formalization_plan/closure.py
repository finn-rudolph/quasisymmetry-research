"""Closure of a set of facts on knowledge/graph/ through `assumes` and the `depends_on` of evidence entries.

Modes (which evidence entries of a fact are followed):
  status : every whole-statement entry (no `covers`) at level proved/exact with grade ACCEPTED or accepted in outline
           (the entries that carry the status); if there is none, every entry (flagged).
  first  : only the first such entry (the graph's main evidence).
  all    : every evidence entry.
Usage: swarm/sw run S5 rounds/R19/formalization_plan/closure.py [--mode status|first|all] [--no-tools-deps] root_id ...
Prints one line per fact: id | kind | status | depth | title | uses (ids); then the count.
Standard library only (tomllib)."""
import sys, tomllib, pathlib, argparse

G = pathlib.Path(__file__).resolve().parents[3] / "knowledge" / "graph"
OK_GRADES = ("ACCEPTED", "accepted in outline")


def load(i):
    t = (G / f"{i}.md").read_text()
    return tomllib.loads(t.split("+++")[1])


def ids(edges):
    return [e.split("|")[0].strip() for e in edges or []]


def entries(f, mode):
    ev = f.get("evidence", [])
    if mode == "all":
        return ev, False
    st = [e for e in ev if not e.get("covers") and e.get("level") in ("proved", "exact")
          and e.get("grade") in OK_GRADES]
    flag = not st
    if flag:
        st = ev
    return (st[:1] if mode == "first" else st), flag


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="status", choices=["status", "first", "all"])
    ap.add_argument("--no-tools-deps", action="store_true", help="do not expand the evidence of tools")
    ap.add_argument("roots", nargs="+")
    a = ap.parse_args()
    seen, order, queue, depth, uses, flags = set(), [], [(r, 0) for r in a.roots], {}, {}, {}
    while queue:
        i, d = queue.pop(0)
        if i in seen:
            continue
        seen.add(i)
        f = load(i)
        depth[i] = d
        order.append((i, f))
        deps = ids(f.get("assumes"))
        if not (a.no_tools_deps and f.get("kind") == "tool"):
            es, flag = entries(f, a.mode)
            flags[i] = flag
            for e in es:
                deps += ids(e.get("depends_on"))
        deps = list(dict.fromkeys(deps))
        uses[i] = deps
        queue += [(x, d + 1) for x in deps if x not in seen]
    for i, f in order:
        fl = " FLAG(no status entry)" if flags.get(i) else ""
        print(f"{i} | {f.get('kind')} | {f.get('status')} | d{depth[i]} | {f['title']} | uses: {' '.join(uses[i])}{fl}")
    print(f"\n{len(order)} facts (mode {a.mode}{', tools not expanded' if a.no_tools_deps else ''}; roots {' '.join(a.roots)})")


if __name__ == "__main__":
    main()
