#!/usr/bin/env python3
# POND Verifier v14.1 DRAFT - DO NOT REPLACE verify_v14.py UNTIL PHASE 2 DONE
# Handles: v14.0 (ts, prev_hash, head, temp) + v14.1 (wall_ts, mono_sec, boot_id, wall_gap, mono_gap)
# Checks: live +1, prev_hash link, head == SHA256(packet without head/real_gap), temp real, mono vs wall agree
import json, hashlib, sys
from datetime import datetime

CHAIN = "/data/data/com.termux/files/home/pond/chain.json"

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

def main():
    lines = open(CHAIN).read().strip().splitlines()
    seals = []
    for l in lines:
        try:
            o = json.loads(l)
            if o.get("v") in ("14.0", "14.1") and "head" in o:
                seals.append(o)
        except:
            pass
    print(f"Found {len(seals)} v14 seals ({sum(1 for s in seals if s.get('v')=='14.0')} x v14.0, {sum(1 for s in seals if s.get('v')=='14.1')} x v14.1)")
    prev = None
    fails = 0
    for s in seals:
        live = s["live"]
        # Rebuild packet without head / real_gap_sec
        pkt = {k: v for k, v in s.items() if k not in ("head", "real_gap_sec")}
        # v14.0 packet order: v,live,ts,prev_hash,temp,temp_source,drift,interval
        # v14.1 packet order: v,live,ts,wall_ts,mono_sec,boot_id,prev_hash,temp,temp_source,drift,interval,wall_gap_sec,mono_gap_sec,mono_note
        # Reconstruct in original order by rebuilding from known fields
        if s.get("v") == "14.0":
            ordered = {"v":"14.0","live":s["live"],"ts":s["ts"],"prev_hash":s["prev_hash"],"temp":s["temp"],"temp_source":s["temp_source"],"drift":s["drift"],"interval":s["interval"]}
        else:
            ordered = {"v":"14.1","live":s["live"],"ts":s["ts"],"wall_ts":s["wall_ts"],"mono_sec":s["mono_sec"],"boot_id":s["boot_id"],"prev_hash":s["prev_hash"],"temp":s["temp"],"temp_source":s["temp_source"],"drift":s["drift"],"interval":s["interval"],"wall_gap_sec":s["wall_gap_sec"],"mono_gap_sec":s["mono_gap_sec"],"mono_note":s["mono_note"]}
        calc = sha256_hex(json.dumps(ordered, separators=(",",":")))
        ok_head = (calc == s["head"])
        ok_link = (prev is None or s["prev_hash"] == prev["head"])
        ok_live = (prev is None or live == prev["live"] + 1)
        ok_temp = (s.get("temp_source") == "termux-battery-status" and s["temp"] != "UNKNOWN") or (s.get("temp_source") == "none" and s["temp"] == "UNKNOWN")  # real source passes even if 38.2C, fallback banned
        # Mono check for v14.1
        mono_ok = True
        mono_msg = ""
        if s.get("v") == "14.1" and prev is not None and prev.get("v") == "14.1":
            if prev.get("boot_id") != s.get("boot_id"):
                mono_msg = "REBOOT"
            elif s.get("mono_gap_sec") is not None and s.get("wall_gap_sec") is not None:
                diff = abs(s["wall_gap_sec"] - s["mono_gap_sec"])
                if diff > 30:
                    mono_ok = False
                    mono_msg = f"TIME FAKE wall {s['wall_gap_sec']} mono {s['mono_gap_sec']} diff {diff}"
                else:
                    mono_msg = f"mono ok diff {diff}s"
        if ok_head and ok_link and ok_live and ok_temp and mono_ok:
            print(f"PASS live {live} v{s['v']} head {s['head'][:16]}... temp {s['temp']} {mono_msg}")
        else:
            print(f"FAIL live {live} head_ok={ok_head} link_ok={ok_link} live_ok={ok_live} temp_ok={ok_temp} mono_ok={mono_ok} {mono_msg}")
            fails += 1
        prev = s
    if fails == 0:
        print("ALL PASS")
    else:
        print(f"VERIFY FAILED {fails} fails")
        sys.exit(1)

if __name__ == "__main__":
    main()
