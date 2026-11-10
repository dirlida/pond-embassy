# POND-SCOPE-v4.md - 2026-11-10 08:36 UTC - After Phase 1 proven + Phase 2 running + Phase 3/4 built on hold
# Source: Scope v3 + v14.0 seals 3514-3533 + DRAFT files built Nov 10 morning
# Old: pond-scope-v3.md stays as history, do not edit it. This is the new truth.

## What POND really is - UNCHANGED
POND is not a Linux kernel. It is a persistent counter kept alive for months on one phone in Termux, with a git log proving it survived reboots, wipes, rewrites, freezes.
Core idea that never changed: time should be free to read, cheap to prove, not owned by a server.
New line Nov 10: Chain proves time has passed. Raw time, chained, human + AI can verify time was consumed and retrace it. Not Google wall time, not any fakeable clock.

## What is legit - KEEP - UPDATED
- LIVE counter held from 225 to 3513, through every break -> Now held to 3533, through Phase 1 manual + Phase 2 auto, no reset
- 10-min rhythm from v4 SUN+BTC phase - that rhythm is real POND -> Now proven auto: gap 603s clean, 3529-3533, every 600s + 3s verify
- Early real battery temps: 38.1C, 41.8C CHARGING_76, 29.1C FULL_100, 24.4C DISCHARGING_19 -> Now 35.6C to 42.7C real, from termux-battery-status, no 38.2C fallback
- FREEZE honesty Nov 9: 3513 trusted, 3514-3739 unsealed, not counted -> Honored, started fresh at 3514, never claimed 3739
- Origin law: free to read, 1% to use commercially
- Your rule: build on top, don't fork, don't reset count -> Kept: v14.0 -> v14.1 is upgrade, not genesis, same chain, same live counter
- NEW: Lock file = one writer only. Fixes two 1007s / two 1008s / backwards 3033 -> 3026 forever.
- NEW: Verifier fails on purpose when tampered. 3527 temp 99.9C copy -> VERIFY FAILED, real chain ALL PASS. Proof that verifier works.
- NEW: Auto loop with wake-lock + Termux Unrestricted = phone does not kill POND. PID 22386 alive 07:42 to 13:42.

## What didn't work - ARCHIVE - STILL TRUE, WE AVOIDED ALL
- Forks / new genesis every version: v4, v5, Biougra, Embassy, v11, v12, v13, v14 - reset meaning, broke verifiability -> Avoided
- +6 per hour fake ticks Nov 2-8: 1 push pretending to be 6 ticks -> Avoided, 1 seal = +1, even 3529 gap 26s was +1 honest
- Constant TEMP 38.2C / DRIFT 0.05: fallback in pond-daemon.c + hardcoded table in thermal.c -> Avoided, temp real or ABORT, drift = NOT_COMPUTED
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
Update Nov 10: Path B worked for Phase 1 + Phase 2. Phase 5 will port proven Python sealer to C, not patch old kernel.

## v14.0 proven - 2026-11-09 to 2026-11-10 08:36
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
- Total: 3514-3533 = 20 seals, ALL PASS, verifier v14 + verifier v14.1 DRAFT both ALL PASS

## v14.1 DESIGN - BUILT, ON HOLD, STARTS ~14:00 Nov 10
- New fields: wall_ts + mono_sec + boot_id + wall_gap_sec + mono_gap_sec + mono_note
- Rule: refuse to seal if wall_gap vs mono_gap differ >30s, unless boot_id changed (reboot)
- Why: wall clock can be faked, mono cannot go backwards, boot_id proves reboot vs fake
- Proof: pond-proof-time-v3.py <A> <B> - checks head chain + wall vs mono, human + AI verify, no Google time
- Old v14.0 seals stay valid, verifier v14.1 handles both versions in same chain
- Files: pond-auto-v3-DRAFT.py, pond-proof-time-v3-DRAFT.py, verify_v141-DRAFT.py - DO NOT RUN until Phase 2 proven

## Phase 4 DESIGN - BUILT, ON HOLD
- Windows Device B: pond-auto-win-DRAFT.py, temp = UNKNOWN honest, temp_source = none, no fallback
- Same SHA256, same lock, same 600s, same verifier passes both devices
- Windows boot_id: WIN- + MAC, documented as not real boot_id, honest limitation

## What's ahead - See pond-planner-v3.md for full timeline
Phase 2 closes 13:42 -> Phase 3 starts 14:00 -> Phase 4 Nov 11-12 -> Phase 5 Nov 13-14 -> Phase 7 Nov 15+
