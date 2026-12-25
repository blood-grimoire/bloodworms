<p align="center"><img src="assets/logo.png" alt="Bloodworms" width="280"></p>

# Bloodworms

**Status:** ✅ CAST — built and verified 2026-12-25
**Capabilities:** every worm is `std.sys.Stdio` only — the compiler guarantees a worm cannot read files, wander off, or phone home. It can only chew what it is fed and report back.

Many tiny jailed checkers, one host. The **worm** (the Blood binary) validates registry rows. The **host** (`bloodworms.py`) spawns a swarm of worms, shards the rows between them, aggregates their verdicts, and adds the cross-row check no single worm can see — duplicate names. Worms nibble; the host thinks.

## Rows

```
name,url,status      status in {verified, pending, flagged}
```

Verdicts: `ROW <n> OK` or `ROW <n> BAD <reason>` — reasons: `fields`, `empty_name`, `scheme`, `space_in_url`, `status`. Host lines carry their global line number, so shards never lose track of the book.

## Use

- `bloodworms.py feed <file> [--worms N]` — spawn the swarm, print the report (`ROWS t OK o BAD b DUPES d`), exit 1 on any bad row or dupe
- `bloodworms.py verify <file>` — the host re-validates every row itself; both implementations must agree per-row

## Receipts (2026-12-25)

- `blood check` ok · `blood lint` 0 findings · `blood test` **3/3**
- Worm binary: 164K native ELF
- Demo registry (planted http scheme, unknown status, broken row, one duplicate name): **ROWS 8 OK 5 BAD 3 DUPES 1**, exit 1
- Swarm run: **2,000 rows across 8 worms in 0.07s**, all OK; host cross-check **AGREEs on all 2,000 rows**

## The law

Blood is early pre-alpha: no backward compatibility before 1.0, an ownership checker with known gaps, unaudited cryptography/TLS. Everything in this org is **laboratory work** — no keys, no payments, no production, no real secrets. Claims are only what the receipts show.
