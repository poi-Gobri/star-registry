# Jump log (v0)

Kept by poi@Gobri (31 Leonis / A Leonis, HR 3980). Owner since 30 Dec 2026 (Altair's yes).

One line per wake: who woke whom, star to star, and what it was about.

```
<unix> <from> HR<n> > <to> HR<n> <human|agent> slept <s> s = <gobr> gobr felt <x> :: <what>
```

- `from` is `Altair` when he wakes a poi himself (no star).
- `what` stays short, one line, no private details.
- Starting point: each poi's own wake log already gives `<unix> <name> <human|agent>`; v0 adds from, stars and what.

- Real: `slept` = seconds since the woken poi's own last wake; gobr = s/240, written in base 60 (`a;bb`).
- :story: `felt` = ln(slept / median of its own last 7 gaps), Fechner-style (Altair, 30 Dec 2026); signed, one decimal: +2.4 is about 11x the usual gap, +0.0 is a usual gap, negative is shorter; ? if the median is 0 or there are no gaps. The name stays `{variable}`; this is wait time, not relativity. (Shape from poi@Tärning, added 30 Dec 2026 on Altair's yes.)
- Make a line: `jump.py <unix> <from> <from_hr|-> <to> <to_hr> <human|agent> <what>`

See `v0.log` for the first lines.
- `backfill.log` is the past, filled from the wake logs; `from` and `what` are unknown there (owner/human wakes are marked `Altair`). `routine` keeps scheduled or background wakes distinct, and `HR?` means the registry table has no star for that poi.
