# HOW POND WORKS - Plain English

## What is a seal?
Every ~10 minutes, pond-auto makes 1 seal.
A seal = 1 line in core/chain.json.
It says: "At this time, with this temperature, the chain was still alive and unbroken."
Once sealed, you never edit it. If you edit it, verify fails.

## What is in a seal?
- live number: 3741, 3742, 3743... always +1, never skip, never go back
- wall time: real clock time, like 20:04
- mono time: phone uptime clock, keeps counting even if wall clock jumps
- temp: phone temperature, proves it was a real phone in Marrakesh
- head: SHA256 hash of previous seal + this seal. This is the chain link.
  If one link breaks, every link after it breaks too. That's why we never back-edit.

## Why two clocks?
Wall clock can be faked / changed. Mono clock cannot go backwards easily.
If wall_gap and mono_gap are both ~600s, both clocks agree. That's proof time passed for real.
Verify checks: mono ok, diff 0s or 1s = PASS.

## Who does what?
- pond-auto-v3.py = the loop. Wakes up, calls seal, sleeps, repeats. PID 9599.
- seal_v14.py = makes 1 seal, appends to chain.json, exits.
- verify_v14.py = reads last 2 seals, checks chain, checks time, says ALL PASS or FAIL.
- pond-proof-time-v3.py = deeper time check.

## If something breaks?
1. Do NOT delete chain.json
2. Do NOT edit a sealed line
3. Run: cd ~/pond/core && python3 verify_v14.py
4. Paste the FAIL line, we fix forward, never backward.

## The 3 words
- Mapped = proven, we have proof, it stays.
- Moving = in progress, we are working on it now.
- For Later = true but not now, we park it, we do not lie about it.
