#!/bin/sh
# M154 brief writer's first test: X83's square-root wall (w = 1, varying centre) at h_F = 0.  From the repository root.
set -e
B=swarm/M154/brief
SW_TIMEOUT=600 swarm/sw run M154 $B/faces_h.py 1 > $B/faces_h1.out 2>&1
cmp $B/faces_h1.txt swarm/X83/brief/vwall_faces.txt && echo "h=1 faces identical to X83's vwall_faces.txt" >> $B/faces_h1.out
SW_TIMEOUT=600 swarm/sw run M154 $B/faces_h.py 0 > $B/faces_h0.out 2>&1
SW_TIMEOUT=900 swarm/sw run M154 $B/wall_h0.py > $B/wall_h0.out 2>&1
SW_TIMEOUT=1500 swarm/sw run M154 $B/wall_h0_branches.py > $B/wall_h0_branches.out 2>&1
SW_TIMEOUT=1200 swarm/sw run M154 $B/wall_h0_const.py > $B/wall_h0_const.out 2>&1
SW_TIMEOUT=1500 swarm/sw run M154 $B/wall_normal_h0.py > $B/wall_normal_h0.out 2>&1
SW_TIMEOUT=1500 swarm/sw run M154 $B/wall_normal_h0_uniform.py > $B/wall_normal_h0_uniform.out 2>&1
echo done
