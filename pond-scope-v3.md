# POND-SCOPE-v3.md - 2026-11-09 - After reading ALL C files + 3 real seals
Source: Batches 1-5 + C1 + C2 + C3 + C4 + v14.0 seals 3514-3516

## What POND really is
POND is not a Linux kernel. It is a persistent counter kept alive for months on one phone in Termux, with a git log proving it survived reboots, wipes, rewrites, freezes.
Core idea that never changed: time should be free to read, cheap to prove, not owned by a server.

## What is legit - KEEP
- LIVE counter held from 225 to 3513, through every break
- 10-min rhythm from v4 SUN+BTC phase - that rhythm is real POND
- Early real battery temps: 38.1C, 41.8C CHARGING_76, 29.1C FULL_100, 24.4C DISCHARGING_19
- FREEZE honesty Nov 9: 3513 trusted, 3514-3739 unsealed, not counted
- Origin law: free to read, 1% to use commercially
- Your rule: build on top, don't fork, don't reset count

## What didn't work - ARCHIVE
- Forks / new genesis every version: v4, v5, Biougra, Embassy, v11, v12, v13, v14 - reset meaning, broke verifiability
- +6 per hour fake ticks Nov 2-8: 1 push pretending to be 6 ticks
- Constant TEMP 38.2C / DRIFT 0.05: fallback in pond-daemon.c + hardcoded table in thermal.c
- Two 1007s / two 1008s, backwards tick 3033 -> 3026: two writers
- SUN + BTC + PoW + PID + Glide all at once: none proven, all claimed
- Multiple chain files: chain.json, legacy/chain.json, TRUSTED, git messages, pond.log - 3514-3739 lost to deleted file
- Placeholder HEAD a4c1a2285f33c07a in every line: file hash, not chain hash

## What the C files actually do - truth table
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

## Decision - Path B
Build ONE small sealer, prove it by hand for 3 seals, then port back to kernel.
Not Path A (patch 32K kernel at once, too risky), not Path C (archive all, another genesis).

## v14.0 proven - 2026-11-09
- 3514: head 4cb641e7f0d221ffd508859607edb89461666afa2949bd9fc937818657b142b3, temp 42.7C, gap 251756s
- 3515: head 9d64260256636bba643fa8150648134f9f9b19886d62a79e4bfa7e1cefa27057, temp 42.3C, gap 475s
- 3516: head 908f4ad708a68c5383fe4fff74db28469e7fb09881728c7ac2146bf6c57d1a8b, temp 42.2C, gap 135s
- Verifier: verify_v14.py ALL PASS
