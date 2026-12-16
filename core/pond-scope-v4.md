# POND-SCOPE-v4.md - 2026-11-10 14:22 UTC - After Phase 2 DONE + Phase 3 PROVEN + loop running
# Source: Scope v3 + v14.0 seals 3514-3564 + v14.1 seals 3565+
# Old: pond-scope-v3.md stays as history, do not edit it. This is the new truth.

## What POND really is - UNCHANGED
POND is not a Linux kernel. It is a persistent counter kept alive for months on one phone in Termux, with a git log proving it survived reboots, wipes, rewrites, freezes.
Core idea that never changed: time should be free to read, cheap to prove, not owned by a server.
New line Nov 10: Chain proves time has passed. Raw time, chained, human + AI can verify time was consumed and retrace it. Not Google wall time, not any fakeable clock.

## What is legit - KEEP - UPDATED
- LIVE counter held from 225 to 3513, through every break -> Now held to 3567, through Phase 1 manual + Phase 2 auto + Phase 3 v14.1, no reset
- 10-min rhythm from v4 SUN+BTC phase - that rhythm is real POND -> Now proven auto: gap 603s clean, 3529-3533, every 600s + 3s verify, and Phase 3 mono gaps match wall gaps within 1s
- Early real battery temps: 38.1C, 41.8C CHARGING_76, 29.1C FULL_100, 24.4C DISCHARGING_19 -> Now 35.6C to 42.7C real, from termux-battery-status, no 38.2C fallback
- FREEZE honesty Nov 9: 3513 trusted, 3514-3739 unsealed, not counted -> Honored, started fresh at 3514, never claimed 3739 - Origin law: free to read, 1% to use commercially
- Your rule: build on top, don't fork, don't reset count -> Kept: v14.0 -> v14.1 is upgrade, not genesis, same chain, same live counter
- NEW: Lock file = one writer only. Fixes two 1007s / two 1008s / backwards 3033 -> 3026 forever.
- NEW: Verifier fails on purpose when tampered. 3527 temp 99.9C copy -> VERIFY FAILED, real chain ALL PASS. Proof that verifier works.
- NEW: Auto loop with wake-lock + Termux Unrestricted = phone does not kill POND. PID 22386 alive 07:42 to 13:42 Phase 2, PID 6489 alive 14:07 to ~20:05 Phase 3.
- NEW Nov 10 14:05: 3562 temp 38.2C was REAL, not fallback. temp_source = termux-battery-status. Verifier fixed to allow 38.2C ONLY when source is real. Fallback 38.2C with no source is still banned. This is why we check source, not just value.

## What didn't work - ARCHIVE - STILL TRUE, WE AVOIDED ALL
- Forks / new genesis every version: v4, v5, Biougra, Embassy, v11, v12, v13, v14 - reset meaning, broke verifiability -> Avoided
- +6 per hour fake ticks Nov 2-8: 1 push pretending to be 6 ticks -> Avoided, 1 seal = +1, even 3529 gap 26s was +1 honest
- Constant TEMP 38.2C / DRIFT 0.05: fallback in pond-daemon.c + hardcoded table in thermal.c -> Avoided, temp real or ABORT, drift = NOT_COMPUTED. 3562 proves the rule is source-based, not value-based.
- Two writers -> Fixed with lock file, verified FREE when idle
- SUN + BTC + PoW + PID + Glide all at once: none proven, all claimed -> Avoided, Phase 3 is only wall + mono + boot_id, no sun, no BTC, no PoW
- Multiple chain files: chain.json, legacy/chain.json, TRUSTED, git messages, pond.log - 3514-3739 lost to deleted file -> Still messy in folder, but ONE live chain: chain.json only. Cleanup plan in ARCHIVE-PLAN-DRAFT.md, no moves until Phase 5.
- Placeholder HEAD a4c1a2285f33c07a in every line: file hash, not chain hash -> Fixed, every head = SHA256(packet)

## What the C files actually do - truth table - UNCHANGED FROM V3, STILL VALID
- thermal.c: returns constant 192, never reads sensor - FAKE
- seal.c: XOR scramble, not SHA256 - FAKE
- sha256.c: real transform, but single-block, no padding, only 128 bits out - HALF-REAL
- kernel_main.c: loop exists, hashes only head+raw, seals with XOR - HALF-REAL
- journal.c: real ATA sector 1 NVM design, head hardcoded 2804 - REAL code, WRONG head
- five_clock_vote.c: 1 TSC + 5 fake offsets - FAKE
- sun.c: base + lon + low TSC bits, no astronomy - FAKE
- rtc_gap.c: real CMOS read on x86, returns +1 on gap, does not count gap - PARTIAL
- pond-embassy.c: FNV1a hash, Linux demo, not kernel - FAKE hash, REAL demo
- pond_sign.c: BTC + SOL signing in tree, excluded from v13 build - CONFLICT, violates no-wallet rule
- pond-daemon.c: writes to legacy/chain.json with fallback 38.2 - REAL code, WRONG path, FAKE temp
- seal_via_kernel.py: reads Python chain, KeyError on real chain, never writes - STUB
- pond_arm_entry.c: prints hardcoded 3601 and halts - DEMO
- Real: CRC32, div64, memcpy, time calendar, HAL serial/RTC, ATA PIO

## Decision - Path B - STILL
Build ONE small sealer, prove it by hand for 3 seals, then port back to kernel.
Not Path A (patch 32K kernel at once, too risky), not Path C (archive all, another genesis).
Update Nov 10: Path B worked for Phase 1 + Phase 2 + Phase 3 start. Phase 5 will port proven Python sealer to C, not patch old kernel.

## v14.0 proven - 2026-11-09 to 2026-11-10 13:42 - DONE, FROZEN
- 3514: head 4cb641e7... temp 42.7C, gap 251756s
- 3515: head 9d642602... temp 42.3C, gap 475s
- 3516: head 908f4ad7... temp 42.2C, gap 135s
- 3517-3527: manual Phase 1, ALL PASS, 0 duplicates
- 3528: auto --once, gap 1688s, head f3080077...
- 3529: auto loop first, gap 26s honest, head 167d9f60...
- 3530: head 63b84ae0... temp 36.0C
- 3531: head 1c6aeabf... temp 36.4C
- 3532: head ff90dc81... temp 36.4C gap 603s
- 3533: head 9ce803cc... temp 36.6C gap 603s
- 3534-3564: Phase 2 auto loop, PID 22386, 07:42 to 13:42, ended AUTO LOOP DONE 13:44:37
- Total: 3514-3564 = 51 seals, ALL PASS, verifier v14.0 + v14.1 both ALL PASS
- Commit d0df6c3: Phase 2 proven

## v14.1 - PROVEN Nov 10 14:05, IN PROGRESS, CURRENT
- New fields: wall_ts + mono_sec + boot_id + wall_gap_sec + mono_gap_sec + mono_note
- Rule: refuse to seal if wall_gap vs mono_gap differ >30s, unless boot_id changed (reboot)
- Why: wall clock can be faked, mono cannot go backwards, boot_id proves reboot vs fake
- Proof: pond-proof-time-v3.py <A> <B> - checks head chain + wall vs mono, human + AI verify, no Google time
- Old v14.0 seals stay valid, verifier v14.1 handles both versions in same chain
- Files: pond-auto-v3.py, pond-proof-time-v3.py, verify_v14.py (v14.1) - LIVE, DRAFT removed
- First v14.1: 3565 at 14:05:08, wall_gap 1836s, mono_gap None (FIRST_V141_NO_PREV_MONO), temp 36.1C, boot 6c0783d4...
- Proof 3565->3566: Mono 136.3s vs Wall 137.0s, diff 0.7s, same boot, CHAIN OK. Loop seals immediately on start, so 137s gap is honest, next gaps 600s.
- Loop: PID 6489, --loop 21600s (6h) until ~20:05 UTC
- Status 14:22: 3565-3567, ALL PASS, mono ok diff 1s / 0s
- Done when: 10+ v14.1 seals, verifier ALL PASS, proof mono ~= wall for 3 different A->B pairs

## Phase 4 DESIGN - BUILT, ON HOLD
- Windows Device B: pond-auto-win-DRAFT.py, temp = UNKNOWN honest, temp_source = none, no fallback
- Same SHA256, same lock, same 600s, same verifier passes both devices
- Windows boot_id: WIN- + MAC, documented as not real boot_id, honest limitation

## What's ahead - See pond-planner-v3.md for full timeline
Phase 2 DONE 13:42 -> Phase 3 IN PROGRESS, PROVEN, loop to ~20:05 -> Phase 4 Nov 11-12 -> Phase 5 Nov 13-14 -> Phase 7 Nov 15+

## 12. Resume rule - 2026-11-10 15:00 UTC - NEVER DRIFT
- These two files are truth: pond-planner-v3.md + pond-scope-v4.md
- If AI memory is flashed, AI must read these two files first, then verify, then act. Do not guess from memory.
- Daily update: after every day's work, update planner + scope with proved / broke / next, then local commit. Never skip the update.
- Fact-check rule: every claim in planner/scope must match verify + proof output. If it doesn't match, the file is wrong, not the chain.
- This is how we stay fact-checked, build moves, truthful status, always on pattern.

## 13. PHASE 3 CLOSED - 2026-11-10 20:09 Marrakesh - PROVEN
- Phase 3 loop PID 6489 DONE 20:09:44, 3565-3601 = 37 x v14.1, ALL PASS
- Last: 3601 wall 19:59:40, wall_gap 603s, mono_gap 602, temp 40.9C, head a90199d0a8c737ec, same boot 6c0783d4
- Total chain: 88 seals, 3514-3601, verifier ALL PASS
- Library law added today: library-rule.md + library-index.md + library-lab-vs-proven.md + library-rust-v1-DRAFT.md (cooling, not decided)
- Rust NOT in scope. Stack to test: Python top, C + Rust underneath, each best/stable. No decision before Nov 12.

## 14. CONTINUOUS LOOP NIGHT PROVEN - 2026-11-11 12:13 Marrakesh
- Night Nov 10-11: 3602-3694 = 92 seals, PID 10090 alive, same boot 6c0783d4, no reboot
- Scar: 3602 wall_gap 2032s mono_gap 2032s honest, temp 40.5C, head 879c1f22 - NOT hidden, NOT back-edited
- Morning verify 3683 + 3684 ALL PASS diff 0s, Noon 3694 gap 604/604 temp 33.2C head 78e473e7
- Total chain now: 3514-3694 = 181 seals, ALL PASS
- Phase 4 NOT started. Phase 4 moves to Nov 11 afternoon if Windows available, else Nov 12.
- Tonight 20:00: FOREVER mode - 7-day loop + wrapper, no more daily restart
- Rust decision due TODAY Nov 12 deadline: keep Rust in library cooling, NOT in core until Phase 5 C head == Python head proven

## 15. POND WORLD BUILT - 2026-11-11 17:55 Marrakesh
- Chain 3727 at 17:50:40, wall_gap 604s mono_gap 603 temp 35.4C head 3502355e, same boot 6c0783d4, PID 10090 alive
- Total: 3514-3727 = 214 seals, ALL PASS
- Pond World created: core stays at ~/pond/ root (hardcoded path), museum/ + library/ + world/ subfolders
- Museum = look don't edit. Library = edit freely cooling. Core = verifier only.
- Kernel 32KB = DRAFT we built together, NOT fake. Path B proved it.
- Co-governance: Human statesman + AI clerk + Chain proof. No retrace.

## 15. POND WORLD BUILT - 2026-11-11 18:00 Marrakesh
- Chain 3727+ at move time, PID 10090 alive, same boot 6c0783d4
- Total: 3514-3727 = 214 seals at 17:50, ALL PASS
- Pond World created: core stays at ~/pond/ root (hardcoded path), museum/ + library/ + world/ subfolders
- Museum = look don't edit. Library = edit freely cooling. Core = verifier only.
- Kernel 32KB = DRAFT we built together, NOT fake. Path B proved it.
- Co-governance: Human statesman + AI clerk + Chain proof. No retrace.

## 16. POND WORLD v2 + AI INFRA - 2026-11-11 18:12 Marrakesh
- Chain 3729 at 18:10:48, wall_gap 604s mono_gap 604 temp 38.7C head 66545a46, PID 10090 alive, same boot 6c0783d4
- Total: 3514-3729 = 216 seals, ALL PASS
- Root cleaned: core only at ~/pond/ root. museum/ library/ world/ papers/ legal/ infra/ state/ archive/
- Infra built: time/ proof/ memory/ governance/ library-bridge/ - AI infra for all matters, IG -> Library -> POND, no matter enters core without library v1 + precise claim + test
- Pre-POND attic in ~ left untouched: pond.bak.2045/2046, biougra backup, hosthack, stay_alive scripts - fossil, copy not move later
- 3026: empty file archived to archive/3026/. docs/ old chain.json Oct 31 quarantined to state/docs/, NOT real chain.
- Co-governance oath kept: Draft != fake. No retrace.
