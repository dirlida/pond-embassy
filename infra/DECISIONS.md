# DECISIONS - Log, Append Only
# Every big decision gets a line: date, decision, reason, who held the line.
# Never edit an old decision. If we change our mind, add a new decision that says we changed.

## 2026-11-11
- World v2 approved. Language fixed: Mapped / Moving / For Later.
- Centrifuges = Mapped. Hormuz = Moving. Cyber = For Later.
- Core Move: pond operation moved from ~/pond/ to ~/pond/core/, patched 3 paths, restarted, verified 3740, 3741 ALL PASS. Chain unbroken.
- Home Cleanup: ~ loose files (31) moved to archive/home-cleanup-2026-11-11/, not deleted. Home now 5 folders.
- INDEX.md + HOW-POND-WORKS.md built. POND readable for first time.
- Rule: Fix forward, never backward. Archive, never delete.

## 2026-11-11 - Chain counter fix - SEALED
- chain.json = JSONL, one seal per line, keys lowercase: live, v, ts
- True seals = max(live) in file, never json.loads(whole file)
- Never patch app.py with find/replace - full rewrite only, then py_compile
- Flask debug=False does not hot-reload - pkill old process before restart
- WORLD = 11 allowed only, web moved to archive/web-leftover-2026-11-11
- Verified: Chain 3748 seals, ALL PASS, WORLD 11

## 2026-11-12 - Core v15 FREEZE - SEALED
- Chain file truncated: core/chain.json holds 3891-3911 only, not 1-3911
- Full history in museum/proofs/chain-3513-TRUSTED.json (JSONL) + vault/chain-backups/ (JSONL)
- Reason: app trimmed to last 19, then v15 resumed. NOT invented.
- From #3912: seal = packet + wall + mono + boot_id + temp + drift + prev, hash = SHA256(packet)
- Verifier: verify_v15.py rebuilds packet, checks prev, n+1, HEAD==hash, live==file
- Rule: Fix forward, never backward. Archive, never delete.

## 2026-11-12 - v15 #3912 SCARS - LOGGED, NOT HIDDEN
- #3912 temp=0.0 - termux-battery-status failed, defaulted to 0.0. NOT real temp.
- #3912 opens 23:00 > closes 21:27 - inherited future window from old seals.
- Decision: Do NOT edit #3912. Fix sealer, seal #3913 clean. Scar stays in chain.

## 2026-11-12 - v15 #3913 CLEAN + 1 SCAR
- #3913: temp 40.3 real, opens<closes True, prev link True, packet rebuilds to HEAD
- SCAR: mono_gap 74.9s, not ~600s - because #3912 and #3913 sealed manually 75s apart
- Decision: Gap is honest manual seal, not a lie. Log as SCAR, not FAIL.
- From now: auto-sealer waits 600s. Manual seals must be marked manual=True.

## 2026-11-12 - FORK AT #3911 - RESOLVED, v15 WINS
- Two writers: pond-auto-v3.py (old, PID 8579/8707) + seal_v15.py (new)
- Fork: old sealed duplicate #3912/#3913 old-format, overwrote live.json HEAD to 5d47ef...
- Decision: STOP old auto. Keep FIRST occurrence: 3891..3911 old + 3912 v15 + 3913 v15 clean (260fde...)
- Dropped: duplicate old #3912 cd86ff..., #3913 5d47ef... - saved in chain.json.FORKED-2026-11-12-2135.bak, NOT deleted
- Format: chain.json = LIST only, from now. No dict {"entries":...}
- Rule: One writer only: seal_v15.py. Auto must be rewritten to v15 + 600s RTC before restart.

## 2026-11-12 - OLD AUTO + WATCHDOG RETIRED, CORE PAGE LIVE
- Launcher was pond-boot.sh -> pond-watchdog.sh -> pond-run-forever.sh -> pond-auto-v3.py --loop 21600, restart every 5s
- That loop sealed #3914 old-format on top of clean #3913 v15, broke Core demonstrator
- Fix: dropped #3914 old (saved in chain.json.BAK-3914-old), LIVE restored to #3913 260fde...
- Fix: app/app.py recent_seals now computes real mono_gap (74.9s for #3913, not hardcoded 600), passes packet/mono/boot/temp
- Fix: app/templates/core.html rewritten - Intro + Rebuild SHA256 demonstrator + Graphs + Scars
- Retired: pond-auto-v3.py, pond-watchdog.sh, pond-run-forever.sh, pond-boot.sh - renamed, NOT deleted
- Rule: NO auto until v15 auto (600s RTC, packet, one writer) is written and tested. Manual seals only via seal_v15.py.

## 2026-11-12 - OLD AUTO + WATCHDOG RETIRED, CORE PAGE LIVE
- Launcher was pond-boot.sh -> pond-watchdog.sh -> pond-run-forever.sh -> pond-auto-v3.py --loop 21600, restart every 5s
- That loop sealed #3914 old-format on top of clean #3913 v15, broke Core demonstrator
- Fix: dropped #3914 old (saved in chain.json.BAK-3914-old), LIVE restored to #3913 260fde...
- Fix: app/app.py recent_seals now computes real mono_gap (74.9s for #3913, not hardcoded 600), passes packet/mono/boot/temp
- Fix: app/templates/core.html rewritten - Intro + Rebuild SHA256 demonstrator + Graphs + Scars
- Retired: pond-auto-v3.py, pond-watchdog.sh, pond-run-forever.sh, pond-boot.sh - renamed, NOT deleted
- Rule: NO auto until v15 auto (600s RTC, packet, one writer) is written and tested. Manual seals only via seal_v15.py.

## 2026-12-03 - Post-10k Plan Saved - DO NOT BUILD UNTIL 10k
- Plan saved to papers/POND-POST-10K-PLAN.md
- Correction locked: POND = SHA256 hash-chain only, no RSA/ECDSA/ML-KEM. Anthropic lattice break does not affect POND.
- Next build order after 10k: Inventory locked -> Hash upgrade path -> Hybrid only when adding signatures -> Crypto agility -> Telegram POND.
- Rule: Core untouched. This file is pointer only, not a seal.

## 2026-12-16 - Dance 2026 - Drop + Grab + Pickup Track - SEALED
- Drop: Ops Merge A -> vault/reshape-2026-12-16/ops-merge-a-dead/, App BAKs -> app-templates-baks/, Office DB -> office-dead/, Flutter loop + GitHub daily push + Finance as truth left behind. Archive, never delete.
- Grab: Engine = Chain + Law + Knowledge + Watcher. Core seal_v15 FROZEN, packet frozen, one writer 600s, App stamps only.
- Pickup Track: PICKUP-TRACK.md created 2.5K, for 10k or 2027 whichever first. Builder paused, Sealer alive, Watcher alive.
- Verify: Seal 8629 HEAD b3763334, Checked 4739 seals, ALL PASS, scars logged #3912, #6089 reboot, #7884 reboot, temp 0.0 honest fallbacks.
- House after drop: 14 entries, no ops, no flutter, no office in root. PICKUP-TRACK.md exists.
- Next: Watcher only. Sealer seals. Resume at 10k or 2027 via PICKUP-TRACK.md MUST 1-6.
