# Evidence — Bloodworms

Original receipts recorded 2026-12-25 at the cast; retrofit receipts re-run fresh 2026-12-27 (Milestone 3). Toolchain: blood 0.0.23 (#304e45c1, store vintage #ce5d0f30).

- `blood check` — pass.
- `blood lint` — 0 findings.
- `blood test` — 3 of 3 pass.
- Binary: `bloodworms`, 167,808 bytes, native ELF.
- Fixture: `fixtures/registry.txt` (5 rows: one http scheme, one unknown status, one duplicate name) → `ROW 2 BAD scheme`, `ROW 3 BAD status`, `ROW 4 DUPE name=alpha first_seen=line 1`, `ROWS 5 OK 3 BAD 2 DUPES 1`, exit 1.
- Independent implementation: `bloodworms.py verify` agrees on the fixture (`AGREE rows=5`).
- Cast receipts (2026-12-25): demo registry → ROWS 8 OK 5 BAD 3 DUPES 1, exit 1; swarm run 2,000 rows across 8 worms in 0.07s, all OK; host cross-check agreed on all 2,000 rows.
- Independent review: pending. The spell stands at Cast, not Verified.
