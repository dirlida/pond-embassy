# POND - POST-10K PLAN
# Date: 2026-12-03
# Rule: Termux is truth. Memory is not truth.
# Status: DO NOT BUILD NOW. Build after 10k. Read only until then.

## 1. CORRECTION - CRYPTO INVENTORY (Termux proved)
- Previous claim that POND used RSA / ECDSA / Ed25519 / X25519 was WRONG.
- Real POND, from ~/pond/core/seal_v15.py + ~/pond/infra/HOW-POND-WORKS.md:
    - Seal = packet + wall + mono + boot_id + temp + drift + prev
    - Hash = SHA256(packet)
    - Head = SHA256(prev seal + this seal)
    - Chain = all seals linked by SHA256 head
- POND Inventory = SHA256 ONLY.
- No RSA. No ECDSA. No Ed25519. No X25519. No ML-KEM. No HQC. No public-key signatures at all.
- POND is a hash-chain time layer, not a signature layer.

## 2. WHAT HAPPENED THIS WEEK - ANTHROPIC + BIG 8
- 2026-11-30: Anthropic published 4 papers, found by unreleased Claude model.
    - New theoretical quantum algorithm against structured lattices.
    - Structured lattices = math behind ML-KEM and ML-DSA (NIST PQC standards 2024).
    - Cost = "galactic" - more than 2^1000 quantum operations for smallest params. No key in use today is at risk.
    - No break of RSA, Bitcoin, bank, Telegram, WhatsApp today.
    - Real signal: AI can now discover crypto breaks itself. Long-term confidence in structured lattices lowered.
    - Other papers: unstructured lattices look stronger, no classical gain found.
- 2026-12-02: NSA / CISA / ONCD guidance: AI discoveries affect crypto in use. Accelerate PQC migration.
- 2026-12-02: Joint statement signed by 8: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle.
    - "Move to NIST PQC standards and accelerate migration as soon as possible."
- Cloudflare CEO: "Do not ignore this. Post-quantum = post-AI standards. Urgent to move."
- Lesson: Do not bet on ONE algorithm family. Need crypto agility - ability to swap algorithms fast.

## 3. WHY NO META IN BIG 8?
- Meta missing, even though WhatsApp + Messenger are E2E encrypted for billions.
- No official reason given.
- Likely mix:
    - A) Not invited / working separately with gov, rival to Anthropic + OpenAI.
    - B) Already published PQC framework April 16, 2026. Already migrating internal traffic to hybrid ML-KEM-768 + X25519. Co-authored HQC backup.
    - C) Does not want question: "Is WhatsApp PQ yet?"
- Conclusion: Meta missing does NOT mean Meta is insecure. Means Meta plays own lane.
- Meta playbook we steal: Inventory first, hybrid second, HQC backup third.

## 4. TELEGRAM / DUROV CONTEXT
- Durov at Blockchain Life: Shirtless / tank top, announced:
    - Telegram Newsfeed: teaches, not hooks. Original content rewarded.
    - Dictator AI: will automate anything.
    - Serverless: host anything, no server.
    - GRAM: pay anyone.
- Telegram = open playground. Used by Houthis, Ukraine drone nerds, Russian milbloggers, builders, scammers, journalists.
- Muse = clean, corporate, Walmart / Shopify, approval, spending limits.
- Telegram = dirty, open, unkillable.
- POND on Telegram: ONLY after 10k. Mini-app + Serverless + GRAM = POND without app store, without Stripe blocking Morocco. Not now.

## 5. DOES ANTHROPIC BREAK POND?
- NO. Direct effect = zero.
- POND does not use structured lattices, does not use ML-KEM / ML-DSA.
- Quantum vs SHA256: Grover only halves strength. SHA256 -> ~128-bit quantum. Still strong for time-chain.
- POND is MORE post-quantum than WhatsApp today, because POND has no RSA/ECDSA to migrate.
- Risk is FUTURE, not present: if we ADD identity / signatures later, we must not add RSA-only or lattice-only.

## 6. MUST-BUILD LIST - AFTER 10k, IN ORDER

### MUST 1 - LOCK INVENTORY (Do first, 10 min)
- File: ~/pond/infra/DECISIONS.md - add:
    - "2026-12-03 - Crypto inventory corrected: POND = SHA256 hash-chain only, no RSA/ECDSA/ML-KEM."
- Do not re-invent inventory from memory. Grep is truth.

### MUST 2 - HASH UPGRADE PATH, NO CHAIN BREAK
- Current: SHA256.
- Later: SHA-384 / SHA-512 for new seals.
- Rule from ROADMAP.md: New core must read old chain. Old seals stay valid. Verifier handles both versions, like v14.0 -> v14.1 -> v15 did.
- Never rewrite chain.json to upgrade hash.

### MUST 3 - HYBRID ONLY WHEN WE ADD SIGNATURES
- Do NOT add signatures now.
- When we add "who sealed this" / identity:
    - Key exchange: X25519 + ML-KEM-768 (hybrid, like Meta)
    - Signatures: Ed25519 + ML-DSA-65 (hybrid)
    - Backup: HQC (code-based, different math, not lattice) + SLH-DSA (hash-based) for long-term seals.
- Attacker must break BOTH families. If one family falls to next Anthropic paper, other holds.

### MUST 4 - CRYPTO AGILITY IN CODE
- Never hardcode one algorithm.
- Seal format must store: algo = "SHA256" / "SHA384" etc, per seal.
- Verifier must read algo field, not assume.
- One function to swap algo, not rewrite sealer.

### MUST 5 - POND ON TELEGRAM, AFTER 10k ONLY
- Mini-app version of POND, read-only first.
- Serverless hosting, no server to kill.
- GRAM for payment, not Stripe.
- POND stays private / internal until 10k. Telegram is distribution, not core.

### MUST 6 - DO NOT BUILD NOW
- Now = Infra Stable. Body sync. 10k first.
- This file is READ ONLY until 10k hits.
- When 10k hits, start at MUST 1, then MUST 2, then MUST 3.

## 7. FOREVER RULES (from ROADMAP.md, still true)
- One chain, one truth, no back-edit, no delete.
- We build slow when it is chain, fast when it is infra.
- Core stays Python for now, it works, it proves.
- Later C or Rust kernel, same seal format, same chain.

## 8. SOURCES - 2026-12-03
- Anthropic 4 papers, 2026-11-30, Lean 4 proofs.
- CIRG initial assessment, 2026-11-30.
- NSA / CISA / ONCD guidance, 2026-12-02.
- Joint statement: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle, 2026-12-02.
- Meta PQC Migration Framework, April 16, 2026.
- POND Termux: INDEX.md, ROADMAP.md, seal_v15.py, HOW-POND-WORKS.md, DECISIONS.md, GLOSSARY.md.
