# POND REBUILD PLANNER v2 - CORRECTED - UPDATED 2026-11-10 07:45 UTC
Start: 2026-11-09, commit efce765, 3514-3516 proven
GitHub: OUT all week, local only
Interval: 600s ALWAYS, 10 min standard. No 3600s. If we miss, real_gap_sec logs it honestly.
Devices: A = this phone / Termux, real battery temp. B = Windows laptop / Python, temp UNKNOWN

Phase 0 - DONE Nov 9 - FREEZE, spec, scope, sealer, verifier, 3514-3516, commit efce765
Phase 1 - DONE Nov 10 07:33 - Manual, 14 seals - 3514 to 3527, ALL PASS, 0 duplicates, 1 failure test on purpose
    - Failure test: tampered copy 3527 temp 99.9C -> VERIFY FAILED as expected, real chain ALL PASS
    - Commit ed38350: Phase 1 proven 3514-3527
    - Later extended: 9fb18db Phase 1 complete 3514-3523, then ed38350 to 3527
Phase 2 - IN PROGRESS Nov 10 07:42 - Automation, Python, interval 600s, lock file, 6h run, ALL PASS
    - File: pond-auto-v2.py --dry-run / --once / --loop
    - Rules: lock file no two writers, real temp only no 38.2C fallback, verify after every seal, stop on fail, local only no auto-push
    - Started: 2026-11-10T07:42:10+00:00, PID 22386, loop 21600s (6h) until ~13:42 UTC
    - First auto seals: 3528 via --once gap 1688s, 3529 via loop gap 26s (loop seals immediately on start - honest gap, next seals 600s)
    - Wake-lock: termux-wake-lock ON, Termux battery Unrestricted
    - Proof needed to close Phase 2: loop completes 6h, verifier ALL PASS, no duplicates, no manual seals during loop, pond-auto.log shows all seals verified
Phase 3 - NEXT Nov 11-12 - Time-consumed proof - Prove time passed A -> B, retraceable, human + AI verify, no Google time
Phase 4 - Nov 13 - Multi-device, Windows laptop - Device B 3 seals, same verifier passes both
Phase 5 - Nov 14-15 - Port to C - C head == Python head for 10 packets, archive old kernel
Phase 6 - Nov 16 - Time truth - Raw wall + mono + RTC logged, drift measured, no fake
Phase 7 - Nov 17+ - GitHub only if ready - Manual push, you type it, GitHub hash == local hash

Rule: No phase starts until previous is PROVEN. Proof = verifier passes + you say proven.
Daily: Morning verify, Work 1 phase only, Evening local commit, 3 lines: proved / broke / next
If we miss a day: shift planner by 1 day, never skip a phase, never fake to catch up.

Roommate note: Roommate affects focus/noise, not POND interval. Interval stays 600s.
POND vision: Chain proves time has passed. Raw time, chained, human + AI can verify time was consumed and retrace it. Not Google wall time, not any fakeable clock.
