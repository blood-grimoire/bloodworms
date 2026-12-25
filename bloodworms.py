#!/usr/bin/env python3
"""Bloodworms — the host.

The worm (the Blood binary beside this file) is a tiny Stdio-only checker:
it validates registry rows and cannot touch the filesystem, the environment,
or the network. This host owns everything else: it reads the file, shards the
rows across N worm processes, aggregates their verdicts, and adds the
cross-row check no single worm can see — duplicate names.

    bloodworms.py feed <file> [--worms N]    spawn the swarm, print the report
    bloodworms.py verify <file>              the host re-validates every row
                                             itself; both must agree per-row

Rows: name,url,status   status in {verified, pending, flagged}
Exit: 0 when all rows are OK and there are no duplicates, else 1
(verify: 0 on agreement, 3 on disagreement).
"""
import subprocess
import sys
from pathlib import Path

BIN = Path(__file__).with_name("bloodworms")
STATUSES = {"verified", "pending", "flagged"}


def py_validate(row: str) -> str:
    parts = row.split(",")
    if len(parts) != 3:
        return "fields"
    name, url, status = parts
    if not name:
        return "empty_name"
    if not url.startswith("https://"):
        return "scheme"
    if " " in url:
        return "space_in_url"
    if status not in STATUSES:
        return "status"
    return ""


def load_rows(path: Path) -> list[tuple[int, str]]:
    rows = []
    for i, line in enumerate(path.read_text().splitlines(), 1):
        if line.strip():
            rows.append((i, line))
    return rows


def spawn_swarm(rows: list[tuple[int, str]], worms: int) -> dict[int, str]:
    shards: list[list[tuple[int, str]]] = [[] for _ in range(worms)]
    for k, item in enumerate(rows):
        shards[k % worms].append(item)
    verdicts: dict[int, str] = {}
    for shard in shards:
        if not shard:
            continue
        payload = "".join(f"{n}\t{row}\n" for n, row in shard)
        proc = subprocess.run([str(BIN)], input=payload.encode(), capture_output=True)
        for line in proc.stdout.decode().splitlines():
            parts = line.split()
            # ROW <n> OK | ROW <n> BAD <reason>
            n = int(parts[1])
            verdicts[n] = "" if parts[2] == "OK" else parts[3]
    return verdicts


def report(rows, verdicts) -> int:
    seen: dict[str, int] = {}
    dupes = []
    for n, row in rows:
        name = row.split(",", 1)[0]
        if name in seen:
            dupes.append((n, name, seen[name]))
        else:
            seen[name] = n
    bad = [(n, verdicts.get(n, "missing")) for n, _ in rows if verdicts.get(n, "missing")]
    for n, reason in bad:
        print(f"ROW {n} BAD {reason}")
    for n, name, first in dupes:
        print(f"ROW {n} DUPE name={name} first_seen=line {first}")
    ok = len(rows) - len(bad)
    print(f"ROWS {len(rows)} OK {ok} BAD {len(bad)} DUPES {len(dupes)}")
    return 1 if bad or dupes else 0


def main() -> int:
    argv = sys.argv[1:]
    worms = 4
    if "--worms" in argv:
        i = argv.index("--worms")
        worms = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    args = argv
    if len(args) != 2 or args[0] not in ("feed", "verify"):
        print(__doc__)
        return 64
    mode, path = args[0], Path(args[1])
    rows = load_rows(path)
    verdicts = spawn_swarm(rows, worms)
    if mode == "feed":
        return report(rows, verdicts)
    mine = {n: py_validate(row) for n, row in rows}
    if mine == verdicts:
        print(f"AGREE rows={len(rows)}")
        return 0
    print("DISAGREE")
    for n, _ in rows:
        if mine.get(n) != verdicts.get(n):
            print(f"line {n}: python={mine.get(n)!r} worms={verdicts.get(n)!r}")
    return 3


if __name__ == "__main__":
    sys.exit(main())
