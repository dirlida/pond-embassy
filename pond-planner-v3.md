# POND REBUILD PLANNER v3 - UPDATED 2026-11-10 14:20 UTC - WHAT'S AHEAD
# Old: pond-planner-v2.md stays as history, do not edit. This is current.
# Scope: pond-scope-v4.md
Start: 2026-11-09, commit efce765, 3514-3516 proven
GitHub: OUT all week, local only
Interval: 600s ALWAYS, 10 min standard. No 3600s. If we miss, real_gap_sec logs it honestly.
Devices: A = this phone / Termux, real battery temp. B = Windows laptop / Python, temp UNKNOWN

Phase 0 - DONE Nov 9 - FREEZE, spec, scope, sealer, verifier, 3514-3516, commit efce765
Phase 1 - DONE Nov 10 07:33 - Manual, 14 seals - 3514 to 3527, ALL PASS, 0 duplicates, 1 failure test on purpose
- Failure test: tampered copy 3527 temp 99.9C -> VERIFY FAILED as expected, real chain ALL PASS
- Commit ed38350: Phase 1 proven 3514-3527

Phase 2 - DONE Nov 10 13:42 - Automation, Python, interval 600s, lock file, 6h run
- File: pond-auto-v2.py --dry-run / --once / --loop
- Rules: lock file no two writers, real temp only no 38.2C fallback, verify after every seal, stop on fail, local only no auto-push
- Started: 2026-11-10T07:42:10+00:00, PID 22386, loop 21600s (6h) until ~13:42 UTC
- Ended: 13:44:37 AUTO LOOP DONE, 51 seals 3514-3564, ALL PASS
- Note: 3562 temp 38.2C was REAL (temp_source=termux-battery-status), not fallback. Verifier fixed 14:04 to allow 38.2C when source is real.
- Backup: verify_v14-v140-backup.py, pond-auto-v2-Phase2-proven.py
- Commit d0df6c3: Phase 2 proven 51x v14.0 ALL PASS + Phase 3 proven

Phase 3 - IN PROGRESS Nov 10 14:05 - Time-consumed proof - PROVEN, loop running
- Files: pond-auto-v3.py + pond-proof-time-v3.py + verify_v14.py (v14.1)
- v14.1: wall_ts + mono_sec + boot_id + wall_gap + mono_gap, refuse if wall vs mono differ >30s unless reboot (boot_id changed)
- First v14.1: 3565 at 14:05:08, wall_gap 1836s, mono_gap None (FIRST_V141_NO_PREV_MONO), temp 36.1C, boot 6c0783d4...
- Proof 3565->3566: Mono diff 136.3s vs Wall diff 137.0s, diff 0.7s, same boot, CHAIN OK. Loop seals immediately on start, so 137s gap is honest, next gaps 600s.
- Loop: PID 6489, started ~14:07, --loop 21600s (6h) until ~20:05 UTC
- Done when: 10+ v14.1 seals, verifier v14.1 ALL PASS, proof checker shows mono ~= wall for 3 different A->B pairs
- Status 14:20: 3565-3567, ALL PASS, mono ok diff 1s / 0s

Phase 4 - NEXT Nov 11-12 - Multi-device, Windows laptop - Device B 3 seals, same verifier passes both
- File: pond-auto-win-DRAFT.py - already built, on hold, for Windows only
- Steps:
    1. Copy chain.json + pond-auto-win-DRAFT.py to Windows laptop (USB, not GitHub yet)
    2. On Windows: python pond-auto-win-DRAFT.py --once x3, 10 min apart, temp UNKNOWN honest
    3. Copy chain back to phone, run verify_v14.py - must pass both phone + Windows seals in one chain
    4. Proof: Device B seals have boot_id WIN-..., temp UNKNOWN, but head chain links to phone seals
- Done when: 3 Windows seals in chain, verifier ALL PASS, you can point to which seals are phone vs Windows

Phase 5 - Nov 13-14 - Port to C - C head == Python head for 10 packets, archive old kernel
- Steps:
    1. Write small C program that takes one packet JSON, outputs SHA256 head, compare to Python hashlib for 10 packets - must match exactly
    2. Fix sha256.c: real padding, full 256 bits, not 128 bits, not single-block
    3. Archive old kernel to archive/ per ARCHIVE-PLAN-DRAFT.md, do not delete until git commit + you say proven
    4. Keep Scope v3 truth table: do not re-add fake thermal.c, fake sun.c, fake five_clock_vote.c
- Done when: C head == Python head for 10 packets, old kernel in archive/, new C sealer is small, not 32KB patch

Phase 6 - MERGED INTO PHASE 3 - Time truth done via mono+boot_id, no separate phase

Phase 7 - Nov 15+ - GitHub only if ready - Manual push, you type it, GitHub hash == local hash
- Steps: local git log clean, chain verified, you type git push by hand, check GitHub hash == local hash
- Done when: GitHub shows same chain, same heads, no fake

Rule: No phase starts until previous is PROVEN. Proof = verifier passes + you say proven.
Daily: Morning verify, Work 1 phase only, Evening local commit, 3 lines: proved / broke / next
If we miss a day: shift planner by 1 day, never skip a phase, never fake to catch up.
If loop dies: do NOT restart by hand alone, check pond-auto.log, tell what died, then restart together.

Roommate note: Roommate affects focus/noise, not POND interval. Interval stays 600s.
POND vision: Chain proves time has passed. Raw time, chained, human + AI can verify time was consumed and retrace it. Not Google wall time, not any fakeable clock.
Health check while waiting: python3 ~/pond/pond-health.py every hour, must show Loop ALIVE + ALL PASS until ~20:05.
# Resume rule: If AI memory flashed, read pond-scope-v4.md + this file first, then verify, then act. Daily update planner + scope, then commit. No drift.

Phase 3 - DONE Nov 10 20:09 - 37 v14.1 seals 3565-3601, ALL PASS, loop DONE
- Proved: mono ~= wall for 37 pairs, diff 0-1s, same boot, no reboot
- Broke: Nothing. live.json lying earlier, ignored ambassador, checked chain.
- Next: Phase 4 Nov 11-12 Windows Device B + Library Hormuz v1 dissolve. No Phase 5 work until Phase 4 DONE.
