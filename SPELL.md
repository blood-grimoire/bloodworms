# Bloodworms — the spell

**Status:** Cast

## Purpose

Many tiny jailed checkers, one host. The **worm** (the Blood binary) validates registry rows. The **host** (`bloodworms.py`) spawns a swarm of worms, shards the rows between them, aggregates their verdicts, and adds the cross-row check no single worm can see — duplicate names. Worms nibble; the host thinks. Every worm declares standard input and output only: it can only chew what it is fed and report back.

## Rows

```
name,url,status      status in {verified, pending, flagged}
```

## Protocol

- A worm reads rows on standard input and prints one verdict per row: `ROW <n> OK` or `ROW <n> BAD <reason>` — reasons: `fields`, `empty_name`, `scheme`, `space_in_url`, `status`. Row numbers are the host's global line numbers, so shards never lose track of the book.
- The host adds `ROW <n> DUPE name=<name> first_seen=line <m>` for a repeated name, and closes with the summary `ROWS <t> OK <o> BAD <b> DUPES <d>`.

## Limits

The declared operating limit is 1,048,576 input bytes and 1,000 ms of execution per worm run. The host enforces the limits. The cast demonstrated 2,000 rows across 8 worms in 0.07s.

## Failure modes

- A malformed row earns its named reason; it never earns a guess.
- Duplicate detection is the host's, not a worm's: a single worm fed one shard cannot see a dupe in another shard. The summary line is the host's verdict, not any worm's.
