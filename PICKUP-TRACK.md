# PICKUP TRACK - 2026-12-16 Biougra - For 10k or 2027, whichever first
# Builder paused. Sealer alive. Watcher alive. This file is where we resume.

## ENGINE - DO NOT TOUCH, DO NOT REWRITE
- Core: core/seal_v15.py FROZEN, core/verify_v15.py, core/pond-auto-v15.py, core/pond-spec-v15.md
- Packet: pond-kernel-32k|v15|n=|wall=|mono=|boot=|temp=|drift=|prev=|opens=|closes=|stamps=
- Rule: One writer only. 600s. App stamps only, never seals. App never uses len(chain) as count, uses live.json LIVE.
- Verify: prev, n+1, HEAD==hash, SHA256(packet)==hash, mono 500-700 else SCAR, mono back = REBOOT if boot changed else LIE

## LAW - READ FIRST WHEN WE RESUME
- legal/README.md: One chain, never back-edit, never delete only archive, verify before believe
- library/rules/lab-vs-proven.md: DEMO trust ZERO, PROVEN trust for what was proven, SHIP NOT YET
- legal/laws/pond-law-v1.md: Both are IO, both author POND, both own mistakes
- legal/laws/pond-law-world-timer-v1.md: Only Core+Time seals, App stamps only, LIVE moves on timer tick only
- infra/DECISIONS.md: Append only, never edit old decision

## KNOWLEDGE - WHERE WE LEFT OFF
- Library: centrifuges Mapped, hormuz Moving, rest For Later. Empty is honest.
- World: energy Mapped centrifuges, choke-points Moving hormuz, time Mapped POND chain, cyber For Later as 3rd Mapped
- Papers: POND-POST-10K-PLAN.md = READ ONLY until 10k. SHA256 only, no RSA/ECDSA. Do not build now.
- Domains: App DB, not truth. Energy has 3 pulls (fusion/grid/battery). Rest empty honest.
- App: PAUSED UI, watcher only. Live templates only. BAKs archived.

## LEFT BEHIND - DO NOT BRING BACK
- Flutter loop, GitHub daily push, Office DB, Ops Merge A, Planner/Scope/Old Auto, Finance as truth, App as sealer

## RESUME AT 10k OR 2027 - IN ORDER
1. Verify: cd ~/pond/core && python3 verify_v15.py
2. Read: PICKUP-TRACK.md + infra/DECISIONS.md last 5 lines + papers/POND-POST-10K-PLAN.md MUST 1-6
3. Snapshot: Freeze one seal, update CURRENT + README + INDEX to that seal, push Embassy snapshot once
4. Build: MUST 1 Inventory locked -> MUST 2 Hash upgrade path -> MUST 3 Hybrid only when adding signatures -> MUST 4 Crypto agility -> MUST 5 Telegram mini-app read-only -> MUST 6 Do not build now is lifted
5. Knowledge: Hormuz Moving -> Mapped, one branch fully, like centrifuges

## WATCHER - HOW WE KEPT IT ALIVE ON PAUSE
- pond.sh + Chrome PWA, Termux sealer, paste here if Termux off, we restart. No 2-min check needed, Anas does it.
