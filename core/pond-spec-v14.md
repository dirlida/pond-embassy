# POND-SPEC-v14.md - Path B - v14.0
Date: 2026-11-09, Africa/Casablanca
Rule: Build on top of 3513, no fork, no new genesis

## What v14.0 IS
- A sealer. One program, run by hand, seals one HEAD, exits.
- A hash chain. Each HEAD links to previous by hash.
- One file: chain.json, one line per HEAD, append-only.

## What v14.0 IS NOT
- No kernel boot, no QEMU, no NVM, no ATA
- No sun, no BTC, no PID, no glide, no wallet, no embassy
- No daemon, no background ticker, no auto-push
- No drift. Drift = NOT_COMPUTED

## Chain start
- Last sealed: 3513, HEAD a4c1a2285f33c07a, placeholder, NOT rewritten
- PREV_HASH_FOR_3514 = SHA256("POND-3513-PLACEHOLDER:a4c1a2285f33c07a")
- From 3515 onward: prev_hash = previous head

## Packet - exactly what gets hashed
{"v":"14.0","live":3514,"ts":"2026-11-09T13:13:05+00:00","prev_hash":"<64 hex>","temp":"42.7C","temp_source":"termux-battery-status","drift":"NOT_COMPUTED","interval":600}
- v: "14.0", self-describing
- live: +1 each time, refuse if <= old
- ts: ISO8601 UTC from phone, real
- prev_hash: 64 hex lowercase
- temp: from termux-battery-status on this phone, or "UNKNOWN"
- temp_source: "termux-battery-status" or "none"
- drift: "NOT_COMPUTED"
- interval: 600 claimed, real_gap_sec logged separately

## Chain line appended
{"v":"14.0","live":3514,"ts":"...","prev_hash":"...","head":"<SHA256(packet)>","temp":"...","temp_source":"...","drift":"NOT_COMPUTED","interval":600,"real_gap_sec":<seconds since prev>}

## Verify - by hand
1. Rebuild packet without head / real_gap_sec
2. SHA256(packet) must equal head
3. prev_hash must equal previous head (or bridge for 3514)
4. live = prev live + 1
5. ts after prev ts

## AI infra layer - why this matters
AI has no trusted time. A model can hallucinate a timestamp, a log can be rewritten.
POND is the time layer underneath AI: every inference / training step / tool call can get a POND seal, verifiable without trusting the AI.
UTC stored, local only for display. Device temp per device, format stays same. That is infra, not a demo.

## Files
- seal_v14.py - seals one, backs up chain.json to chain.json.bak first, asks YES
- verify_v14.py - verifies all v14 seals, prints ALL PASS / FAIL
