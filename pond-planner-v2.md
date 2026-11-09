# POND REBUILD PLANNER v2 - CORRECTED
Start: 2026-11-09, commit efce765, 3514-3516 proven
GitHub: OUT all week, local only
Interval: 600s ALWAYS, 10 min standard. No 3600s. If we miss, real_gap_sec logs it honestly.
Devices: A = this phone / Termux, real battery temp. B = Windows laptop / Python, temp UNKNOWN

Phase 0 - DONE Nov 9 - FREEZE, spec, scope, sealer, verifier, 3514-3516, commit efce765
Phase 1 - Nov 9-10 - Manual, 10 seals - 3514 to 3523, ALL PASS, 0 duplicates, 1 failure test on purpose
Phase 2 - Nov 11 - Automation, Python, interval 600s, lock file, 6h dry run, ALL PASS
Phase 3 - Nov 12 - Time-consumed proof - Prove time passed A -> B, retraceable, human + AI verify, no Google time
Phase 4 - Nov 13 - Multi-device, Windows laptop - Device B 3 seals, same verifier passes both
Phase 5 - Nov 14-15 - Port to C - C head == Python head for 10 packets, archive old kernel
Phase 6 - Nov 16 - Time truth - Raw wall + mono + RTC logged, drift measured, no fake
Phase 7 - Nov 17+ - GitHub only if ready - Manual push, you type it, GitHub hash == local hash

Rule: No phase starts until previous is PROVEN. Proof = verifier passes + you say proven.
Daily: Morning verify, Work 1 phase only, Evening local commit, 3 lines: proved / broke / next
If we miss a day: shift planner by 1 day, never skip a phase, never fake to catch up.

Roommate note: Roommate affects focus/noise, not POND interval. Interval stays 600s.
POND vision: Chain proves time has passed. Raw time, chained, human + AI can verify time was consumed and retrace it. Not Google wall time, not any fakeable clock.
