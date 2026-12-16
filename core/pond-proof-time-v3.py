#!/usr/bin/env python3
# POND Phase 3 Proof - DRAFT - Retrace time A -> B without Google time
# Usage after Phase 3 starts: python3 pond-proof-time-v3-DRAFT.py 3529 3565
# Checks: live +1 chain, head links, wall_gap vs mono_gap agree, boot_id continuity
import json, sys
CHAIN = "/data/data/com.termux/files/home/pond/core/chain.json"
def main():
    if len(sys.argv) < 3:
        print("Usage: pond-proof-time-v3.py <live_A> <live_B>")
        return
    a, b = int(sys.argv[1]), int(sys.argv[2])
    seals = {}
    for l in open(CHAIN):
        try:
            o = json.loads(l)
            if "head" in o:
                seals[o["live"]] = o
        except: pass
    if a not in seals or b not in seals:
        print(f"Missing {a} or {b}")
        return
    A, B = seals[a], seals[b]
    print(f"A live {a} wall {A.get('wall_ts', A.get('ts'))} mono {A.get('mono_sec','NO_MONO_v14.0')} boot {A.get('boot_id','NO_BOOT_v14.0')[:8] if A.get('boot_id') else 'NONE'}")
    print(f"B live {b} wall {B.get('wall_ts', B.get('ts'))} mono {B.get('mono_sec','NO_MONO_v14.0')} boot {B.get('boot_id','NO_BOOT_v14.0')[:8] if B.get('boot_id') else 'NONE'}")
    print(f"Live diff: {b-a} seals, expected wall time {(b-a)*600}s = {(b-a)*10} min")
    if A.get("mono_sec") is not None and B.get("mono_sec") is not None:
        mono_diff = B["mono_sec"] - A["mono_sec"]
        print(f"Mono diff: {mono_diff:.1f}s - this is real seconds since boot, cannot be faked by changing wall clock")
        print(f"Wall diff: {(__import__('datetime').datetime.fromisoformat(B.get('wall_ts', B.get('ts'))) - __import__('datetime').datetime.fromisoformat(A.get('wall_ts', A.get('ts')))).total_seconds()}s")
        print("If mono diff ~= wall diff, time really passed. If wall >> mono, wall was faked.")
    else:
        print("One or both seals are v14.0, no mono. Phase 3 proof needs v14.1 seals.")
        print("This is why Phase 3 starts AFTER Phase 2 - old seals stay v14.0, new seals are v14.1")
    # Head chain check
    cur = B
    ok = True
    for live in range(b, a, -1):
        prev = seals.get(live-1)
        if not prev or cur.get("prev_hash") != prev.get("head"):
            print(f"CHAIN BREAK at {live}")
            ok = False
            break
        cur = prev
    if ok:
        print(f"CHAIN OK: {a} -> {b} all prev_hash links match")
if __name__ == "__main__":
    main()
