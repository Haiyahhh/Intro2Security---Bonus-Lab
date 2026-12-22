#!/bin/bash
# usage: sshot.sh <out.png> <file> <line> [width height]
# Opens the real file in a new Sublime Text window at <line>, captures the window, closes that window.
out=$1; f=$2; line=$3; W=${4:-1400}; H=${5:-900}
before=$(xdotool search --class sublime_text | sort)
subl -n "$f:$line"
for i in $(seq 60); do sleep 0.25
  win=""
  for c in $(comm -13 <(echo "$before") <(xdotool search --onlyvisible --class sublime_text | sort)); do
    case "$(xdotool getwindowname "$c")" in *"$(basename "$f")"*) win=$c;; esac; done
  [ -n "$win" ] && break; done
xdotool windowsize "$win" "$W" "$H"; xdotool windowactivate --sync "$win"; sleep 1.5
subl "$f:$line"; sleep 1.2
import -window "$win" "$out"
xdotool windowactivate --sync "$win"; xdotool key --window "$win" ctrl+shift+w
