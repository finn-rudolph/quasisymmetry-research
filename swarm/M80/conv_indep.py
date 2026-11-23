# Last updated 2026-11-23 11:46 by M80 (Claude Opus 5.5)
"""Convert the JSON of swarm/M76/review/indep_chart.py (the referee's independent chart elimination: {target: [factor
list per seed]}, every final row asserted const * e_U in that script) to chart2_elim.py's format.
usage: conv_indep.py in.json seeds_csv out.json"""
import sys, json
d = json.load(open(sys.argv[1])); seeds = [int(x) for x in sys.argv[2].split(',')]
runs = []
for tg, lists in sorted(d.items()):
    assert len(lists) == len(seeds)
    for sd, fl in zip(seeds, lists):
        runs.append({'seed': sd, 'target': tg, 'last_row_e_u': True, 'factors': {f: 1 for f in fl}})
json.dump({'K': 2, 'source': 'swarm/M76/review/indep_chart.py', 'runs': runs}, open(sys.argv[3], 'w'), indent=1)
print('%d runs written to %s' % (len(runs), sys.argv[3]))
