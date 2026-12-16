# POND - ROADMAP AFTER 10K
Current: Seal 8624, HEAD cbf1cc42, 1376 to 10000 - UPDATED 2026-12-16 Biougra
Principle: Alliance, not merge. Lanes for bases, alliance for mission: PROOF.

PHASE 0 - FREEZE - NOW TO 9000
- Freeze writer seal_v15.py - no new features
- Freeze packet format - pond-kernel-32k | v15
- Battery = verifiable. Air = optional, skip dont fake
- Single writer - pond-auto-v15.py, PID alive, .pond-lock/
- Checkpoint at 9000 - test Live Demo once

PHASE 1 - HANDOFF - AT 10000
- Writer makes Seal 10000
- Push snapshot to Embassy - HEAD + 100 blocks + logs
- Embassy verifies: kernel, chain, drift, mono, boot
- Tag: v15 at 10000 - GENESIS FOR SERVE
- Embassy becomes source of truth for serving

PHASE 2 - EMBASSY VAULT
- Live layer - latest HEAD + last 100 blocks
- Checkpoint layer - every 1000: 9000, 10000, 11000
- Cold layer - full chain + logs, proof only
- One-way sync - Phone to Embassy, never back
- Later: Twin Embassy A + B

PHASE 3 - SERVE - READ-ONLY
- /health - LIVE, COUNT, HEAD, drift, battery, air
- /head - HEAD + wall time + last CSV line
- /chain - Last 100 kept blocks only
- No login, no write, no delete

PHASE 4 - SHOWCASE - PROFESSIONAL
- Proof Page - One URL, read-only, Embassy data
- One-Pager - 1 PDF: what, how, what it proved
- Live Demo - 10 mins: 10000 to 10001 live
- No token, no coin, no hype - just proof

PHASE 5 - GOVERNANCE - ALLIANCE
- POND does NOT merge with anything
- Others run own lane, own base, own chain
- Alliance only for mission: proof standard
- Same rule as AI: alliance for mission, lanes for bases
POND is proof, not finance.
