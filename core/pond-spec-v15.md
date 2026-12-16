# POND SPEC v15 - FROZEN
Writer: seal_v15.py - FROZEN, no new features
Packet: pond-kernel-32k|v15|n=|wall=|mono=|boot=|temp=|drift=|prev=|opens=|closes=|stamps=
Chain: core/chain.json, list, append-only, no back-edit, no delete
Verify: verify_v15.py - prev, n+1, HEAD==hash, SHA256(packet)==hash, mono 500-700 else SCAR, mono back = FAIL
Temp: BATTERY via termux-battery-status, verifiable offline. AIR via Open-Meteo Agadir, optional, never blocks, never faked. Temp 0.0 = HONEST FALLBACK, SCAR logged, NOT edited.
Interval: 600s
Single writer: pond-auto-v15.py, PID alive, .pond-lock/
Scars: logged, not hidden, not edited. #3912 temp 0.0 KNOWN SCAR.
Principle: Alliance, not merge. Lanes for bases, alliance for mission: PROOF. POND is proof, not finance.
Current: Seal 8624, HEAD cbf1cc42, 1376 to 10000, TS 2026-12-16T12:17:41+00:00
