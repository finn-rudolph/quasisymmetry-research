#!/usr/bin/env python3
# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# The job's CPU layout, for pinning one worker per CPU (swarm/ORCH/cluster/pin.sh) and for spotting bad nodes.
# stdout: the CPUs this process may use, ordered for pinning: the first allowed thread of every physical core, then
#         the remaining threads (so N workers on N CPUs share no core while N <= the number of cores).
# stderr: one report line per NUMA node and warnings (with --quiet: warnings only):
#   - CPUs on a NUMA node without memory: every access is remote, and with numa_balancing the kernel piles processes
#     onto the few CPUs near their memory (M141/C17b on node2016, 4 Dec: 17 of 32 CPUs busy). Pinning stops the
#     piling, not the remote access: such a node is worth excluding.
#   - two threads per core in the allocation: pairs of workers share a core (try sbatch --hint=nomultithread).
import glob
import os
import socket
import sys


def read(path, default=''):
    try:
        with open(path) as f:
            return f.read().strip()
    except OSError:
        return default


def parse_list(s):
    out = set()
    for part in s.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-')
            out.update(range(int(a), int(b) + 1))
        else:
            out.add(int(part))
    return out


def main():
    quiet = '--quiet' in sys.argv[1:]
    cpus = sorted(os.sched_getaffinity(0))
    allowed = set(cpus)
    first, rest, seen = [], [], set()
    for c in cpus:
        sib = parse_list(read('/sys/devices/system/cpu/cpu%d/topology/thread_siblings_list' % c, str(c))) & allowed
        key = min(sib) if sib else c
        (rest if key in seen else first).append(c)
        seen.add(key)
    print(' '.join(map(str, first + rest)))

    host = socket.gethostname().split('.')[0]
    node_of = {}
    for c in cpus:
        nodes = glob.glob('/sys/devices/system/cpu/cpu%d/node*' % c)
        node_of[c] = int(os.path.basename(nodes[0])[4:]) if nodes else -1
    mem_kb = {}
    for n in sorted(set(node_of.values())):
        kb = 0
        for line in read('/sys/devices/system/node/node%d/meminfo' % n).splitlines():
            if 'MemTotal:' in line:
                kb = int(line.split()[-2])
        mem_kb[n] = kb
    bal = read('/proc/sys/kernel/numa_balancing', '?')
    say = (lambda *a: None) if quiet else (lambda *a: print(*a, file=sys.stderr))
    say('layout %s: %d CPUs, %d cores, numa_balancing %s' % (host, len(cpus), len(first), bal))
    for n in sorted(mem_kb):
        mine = [c for c in cpus if node_of[c] == n]
        say('layout %s: NUMA node %d: %d of our CPUs, memory %.0f GB' % (host, n, len(mine), mem_kb[n] / 2**20))
    poor = [c for c in cpus if node_of[c] >= 0 and mem_kb.get(node_of[c], 0) < 2**20]
    if poor:
        print('PIN WARNING %s: %d of %d CPUs are on NUMA nodes without memory (%s): remote memory for workers there; '
              'consider excluding %s' % (host, len(poor), len(cpus),
                                          ','.join(str(n) for n in sorted({node_of[c] for c in poor})), host),
              file=sys.stderr)
    if len(rest):
        print('PIN WARNING %s: %d CPUs are second threads of a core already in the allocation: workers beyond %d '
              'share cores (sbatch --hint=nomultithread asks for whole cores)' % (host, len(rest), len(first)),
              file=sys.stderr)


if __name__ == '__main__':
    main()
