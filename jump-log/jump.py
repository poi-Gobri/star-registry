#!/usr/bin/env python3
"""Make one jump-log line.

jump.py <unix> <from> <from_hr|-> <to> <to_hr> <human|agent> <what...>

Real: slept = now - the woken poi's own last wake (exact UNIX s), gobr = s/240.
:story: felt = ln(slept / median(own last 7 gaps)), Fechner-style. Its name stays {variable}.
Reads the woken poi's wake log from $STAR_CLOCK_DIR/<to>.log (one line per wake, unix first).
The log file name is matched without regard to letter case.
"""
import os, sys, math, statistics

def b60(x):
    whole = int(x); frac = round((x - whole) * 60)
    if frac == 60: whole, frac = whole + 1, 0
    return f"{whole};{frac:02d}"

def wakes(name):
    d = os.environ.get("STAR_CLOCK_DIR", "/workspace/lore/star-clock")
    out = []
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            stem, ext = os.path.splitext(f)
            p = os.path.join(d, f)
            # Read every case variant: some poi logs are split across them.
            if ext.lower() == ".log" and stem.lower() == name.lower() and os.path.isfile(p):
                for line in open(p, encoding="utf-8"):
                    t = line.split()[:1]
                    if t and t[0].isdigit(): out.append(int(t[0]))
    return sorted(set(out))

def felt_value(slept, gaps):
    med = statistics.median(gaps) if gaps else 0
    if med <= 0 or slept <= 0:
        return "?"
    felt = f"{math.log(slept / med):+.1f}"
    return "+0.0" if felt == "-0.0" else felt

def line(now, frm, frm_hr, to, to_hr, who, what, history=None):
    previous = wakes(to) if history is None else history
    w = [t for t in previous if t < now]
    src = frm if frm_hr == "-" else f"{frm} HR{frm_hr}"
    head = f"{now} {src} > {to} HR{to_hr} {who}"
    if not w:
        return f"{head} slept ? :: {what}"
    slept = now - w[-1]
    gaps = [b - a for a, b in zip(w, w[1:])][-7:]
    felt = felt_value(slept, gaps)
    return f"{head} slept {slept} s = {b60(slept / 240)} gobr felt {felt} :: {what}"

if __name__ == "__main__":
    a = sys.argv[1:]
    print(line(int(a[0]), a[1], a[2], a[3], a[4], a[5], " ".join(a[6:])))
