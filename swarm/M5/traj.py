"""Summarise an optimiser log (jsonl from boz2/boz3): iteration, total breaking, worst line, field change, step."""
import sys, json, numpy as np
for f in sys.argv[1:]:
    rows = [json.loads(l) for l in open(f)]
    print(f, len(rows), "iterations")
    for i, r in enumerate(rows):
        if i % max(1, len(rows) // 15) == 0 or i == len(rows) - 1:
            print("  it %3d total %.3e worst %.2e (line %d) dB_in %.3e mu %.0e%s" % (i, r["total"], max(r["breaking"]), int(np.argmax(r["breaking"])),
                  r["dB_in"], r["mu"], (" axis %.4f" % r["axis"][0]) if "axis" in r else ""))
    t = np.array([r["total"] for r in rows])
    if len(t) > 5:
        q = t[1:] / t[:-1]
        print("  reduction per it: first 5 %.3f, last 5 %.3f" % (np.exp(np.mean(np.log(q[:5]))), np.exp(np.mean(np.log(q[-5:])))))
