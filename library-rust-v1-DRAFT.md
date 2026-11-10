# LIBRARY-RUST-v1-DRAFT - 2026-11-10 20:19 Marrakesh
Tag: #library #rust #stack #cooling
Status: DRAFT - Cooling, NOT in scope, NOT decided, NO work until Phase 4 DONE

## DECISION: NONE YET
Rust is NOT Phase 5 law. Rust is in library cooling.
No decision before Nov 12, after Phase 4 DONE, after 24h sleep test.

## STACK DECISION - Anas idea, to test
Python on top, C and Rust underneath, each doing what it is best and stable at.
- Python: TOP - sealer logic, chain, verifier, readable, proven. Stays. 3590+ seals prove it.
- C: BOTTOM - where Python cannot reach hardware: RTC read, ATA sector, HAL, tiny bare-metal. Only if proven, only where needed. Old C files in archive/, never live unless re-proven.
- Rust: MIDDLE - where safety > simplicity: network, parser, crypto, concurrent sealer, where C would lie silently. Only if proven.

No language is king. Each is a tool. Python proves, C reaches, Rust guards.

## What Rust solves
- No use-after-free, no buffer overflow in safe code
- Result<T,E> forces ABORT not fallback 38.2C
- sha2 crate = real SHA256, not XOR like old seal.c
- File lock RAII = one writer, cannot forget unlock

## What Rust costs on Termux - MUST MEASURE BEFORE DECIDING
- Cargo compile 10+ min, heats phone, drains battery, needs 2-3GB
- Python seals in 1s, Rust compiles in 10 min - for 600s rhythm, cost matters
- Crate rot: sha2 version in 1 year? Python hashlib is stdlib, never rots
- Who maintains in 1 year? Anas + metaboi, no Rust team. Can Anas debug borrow checker on Termux at 2am?

## Test to prove Rust - ALL must pass, or Rust stays library
1. Rust head == Python head for 10 same packets, exact match
2. Compile time measured on phone, battery temp measured
3. Rust sealer runs 10 seals on phone, verifier ALL PASS
4. Anas can read Rust sealer and explain it, not just trust it

## Never in POND from Rust
- No rewrite of chain, no change to v14.1 format, no change to 600s
- No Rust just because reel said so
