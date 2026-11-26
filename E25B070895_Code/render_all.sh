#!/bin/bash
# Render every scene at 1920x1080, 30 fps (two parallel workers, separate media dirs).
cd "$(dirname "$0")"
r() { m=$1; shift; for sc in "$@"; do manim --resolution 1920,1080 --frame_rate 30 --media_dir $m scenes.py $sc > /tmp/final_$sc.log 2>&1; echo "$sc done $(date +%T)"; done; }
r /tmp/mA S4 S0 S5b S3b S5c &
r /tmp/mB S1 S3 S2 S6 S5 S1b &
wait
