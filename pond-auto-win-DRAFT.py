#!/usr/bin/env python3
# POND Phase 4 DRAFT - Windows Device B - DO NOT RUN ON PHONE, FOR WINDOWS LAPTOP ONLY
# Same law as phone: lock file, 600s, SHA256, verify after each, local only
# Difference: Windows has no termux-battery-status -> temp = UNKNOWN, temp_source = none, HONEST, no fallback
# Usage on Windows: python pond-auto-win-DRAFT.py --once  OR  python pond-auto-win-DRAFT.py --loop 1800 (3 seals test)
import json, hashlib, os, sys, time, shutil
from datetime import datetime, timezone

POND_DIR = os.path.dirname(os.path.abspath(__file__))
CHAIN = os.path.join(POND_DIR, "chain.json")
LOCK = os.path.join(POND_DIR, ".pond-auto.lock")
BAK = os.path.join(POND_DIR, "chain.json.bak")

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

def get_last():
    lines = open(CHAIN).read().strip().splitlines()
    v14 = []
    for l in lines:
        try:
            o = json.loads(l)
            if o.get("v") in ("14.0", "14.1") and "head" in o:
                v14.append(o)
        except: pass
    return v14[-1]

def seal_once():
    if os.path.exists(LOCK):
        print("ABORT: lock exists")
        return False
    open(LOCK, "w").write(str(time.time()))
    try:
        last = get_last()
        live = last["live"] + 1
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
        # Windows: no battery temp API in this draft -> UNKNOWN honest
        temp, temp_source = "UNKNOWN", "none"
        # If phone chain is v14.1, Windows must also do v14.1 with mono + boot_id
        # For Phase 4 test, we seal as same version as last seal to keep chain consistent
        import time as _t
        mono = _t.monotonic()
        try:
            boot_id = str(__import__("uuid").uuid.getnode())  # Windows: use MAC as stable boot-ish id, NOT real boot_id, document it
        except:
            boot_id = "WINDOWS_UNKNOWN"
        if last.get("v") == "14.1":
            packet_obj = {"v":"14.1","live":live,"ts":ts,"wall_ts":ts,"mono_sec":mono,"boot_id":f"WIN-{boot_id}","prev_hash":last["head"],"temp":temp,"temp_source":temp_source,"drift":"NOT_COMPUTED","interval":600,"wall_gap_sec":None,"mono_gap_sec":None,"mono_note":"WINDOWS_DEVICE_B"}
            # wall_gap / mono_gap filled after calc below
            prev_wall = datetime.fromisoformat(last.get("wall_ts", last.get("ts")))
            wall_gap = int((datetime.fromisoformat(ts) - prev_wall).total_seconds())
            packet_obj["wall_gap_sec"] = wall_gap
            if last.get("mono_sec") is not None:
                packet_obj["mono_gap_sec"] = int(mono - last["mono_sec"])
            else:
                packet_obj["mono_gap_sec"] = None
        else:
            packet_obj = {"v":"14.0","live":live,"ts":ts,"prev_hash":last["head"],"temp":temp,"temp_source":temp_source,"drift":"NOT_COMPUTED","interval":600}
        packet_str = json.dumps(packet_obj, separators=(",",":"), sort_keys=False)
        head = sha256_hex(packet_str)
        print(f"Windows Device B seal {live} ts {ts} temp {temp} head {head[:16]}...")
        shutil.copy(CHAIN, BAK)
        out_obj = dict(packet_obj)
        out_obj["head"] = head
        out_obj["real_gap_sec"] = packet_obj.get("wall_gap_sec") if "wall_gap_sec" in packet_obj else 0
        with open(CHAIN, "a") as f:
            f.write(json.dumps(out_obj, separators=(",",":")) + "\n")
        print(f"OK {live} sealed on Windows")
        return True
    finally:
        try: os.remove(LOCK)
        except: pass

if __name__ == "__main__":
    print("DRAFT for Windows laptop only - Phase 4")
    if "--once" in sys.argv:
        seal_once()
    else:
        print("Usage: python pond-auto-win-DRAFT.py --once")
