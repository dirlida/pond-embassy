#!/usr/bin/env python3
# POND v14.0 verifier - verifies last N seals, no trust needed
import json, hashlib, sys

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

lines = open("chain.json").read().strip().splitlines()
# Only check v14 lines (those with "head" and "v":"14.0")
v14 = []
for ln in lines:
    try:
        o = json.loads(ln)
        if o.get("v") == "14.0" and "head" in o:
            v14.append(o)
    except:
        pass

if not v14:
    print("No v14 seals found.")
    sys.exit(0)

print(f"Found {len(v14)} v14 seals")
ok = True
for i, cur in enumerate(v14):
    # Rebuild packet exactly as sealed
    packet_obj = {
        "v": "14.0",
        "live": cur["live"],
        "ts": cur["ts"],
        "prev_hash": cur["prev_hash"],
        "temp": cur["temp"],
        "temp_source": cur["temp_source"],
        "drift": cur["drift"],
        "interval": cur["interval"]
    }
    packet_str = json.dumps(packet_obj, separators=(",", ":"), sort_keys=False)
    calc = sha256_hex(packet_str)
    if calc != cur["head"]:
        print(f"FAIL live {cur['live']}: head mismatch calc {calc[:16]} vs stored {cur['head'][:16]}")
        ok = False
    else:
        print(f"PASS live {cur['live']}: head {cur['head'][:16]}... temp {cur['temp']}")

    if i == 0:
        # First v14 must bridge from 3513 placeholder
        exp_prev = sha256_hex("POND-3513-PLACEHOLDER:a4c1a2285f33c07a")
        if cur["prev_hash"] != exp_prev:
            print(f"FAIL live {cur['live']}: prev_hash is not 3513 bridge")
            ok = False
    else:
        prev = v14[i-1]
        if cur["prev_hash"] != prev["head"]:
            print(f"FAIL live {cur['live']}: prev_hash != prev head")
            ok = False
        if cur["live"] != prev["live"] + 1:
            print(f"FAIL live {cur['live']}: live not +1")
            ok = False

print("ALL PASS" if ok else "VERIFY FAILED")
