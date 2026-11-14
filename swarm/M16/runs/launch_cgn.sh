#!/bin/bash
# usage: launch_cgn.sh jet L its tag [sig0]
cd /home/d92/Code/mhd
SW_TIMEOUT=2400 nohup swarm/sw run M16 swarm/M16/cgn.py "$@" > swarm/M16/runs/cgn_$4.txt 2>&1 &
