#!/bin/bash
# usage: qshot.sh <out.png> <width_px> <height_px> <workdir> <command...>
# Opens a new QTerminal window (Hoàng's terminal, interactive zsh), types the command into it
# with xdotool as if typed by hand (first: activate the venv and clear the start-up lines), presses Enter, waits, and captures the window with import.
out=$1; w=$2; h=$3; wd=$4; shift 4; cmd="$*"
before=$(xdotool search --class qterminal | sort)
qterminal -w "$wd" >/dev/null 2>&1 &
pid=$!
for i in $(seq 40); do sleep 0.25
  win=""
  for c in $(comm -13 <(echo "$before") <(xdotool search --class qterminal | sort)); do
    case "$(xdotool getwindowname "$c")" in *@*) win=$c;; esac; done
  [ -n "$win" ] && break; done
sleep 1.5
xdotool windowsize "$win" "$w" "$h"; xdotool windowactivate --sync "$win"; sleep 0.5
xdotool type --window "$win" --delay 10 "source ~/Documents/Intro2Security---Bonus-Lab/.venv/bin/activate; clear"; xdotool key --window "$win" Return
sleep 1
xdotool type --window "$win" --delay 15 "$cmd"; xdotool key --window "$win" Return
sleep ${SHOT_WAIT:-4}
import -window "$win" "$out"
kill $pid 2>/dev/null
