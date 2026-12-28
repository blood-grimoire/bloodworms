# Bloodworms — agent brief

You call this spell through the Python host `bloodworms.py`. You never modify the spell.

## Call

```
python3 bloodworms.py feed <file> [--worms N]   # spawn the swarm, print the report
python3 bloodworms.py verify <file>             # the host re-validates every row itself; both must agree
```

## Input

A text file of registry rows: `name,url,status` per line, status one of `verified`, `pending`, `flagged`.

## Output

Per-row verdicts, any DUPE lines, and the summary `ROWS <t> OK <o> BAD <b> DUPES <d>`. Exit 0 only when every row is OK and there are no dupes.

## Rules for the caller

- A BAD verdict names its reason. Report the reason as stated; do not soften it.
- Dupes are the host's finding, not a worm's. Attribute them that way.
- The worms are jailed on purpose. If you need a check the row format cannot express, that is a new spell, not a worm with wider reach.
