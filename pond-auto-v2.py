#!/usr/bin/env python3
# POND Phase 2 - AUTO v2 - Direct Auto, No Manual Seals
# Follows: Scope v3 (no fake temp, no two writers, no fork) + Planner v2 Phase 2 (600s, lock, 6h dry run) + Spec v14 (one chain file)
# Modes: --dry-run (writes nothing) / --once (seal 1, exit) / --loop <seconds> (seal every 600s, verify after each, stop on fail)
import json, hashlib, os, sys, subprocess, time, shutil
from datetime import datetime, timezone

POND_DIR = "/data/data/com.termux/files/home/pond"
CHAIN = os.path.join(POND_DIR, "chain.json")
LOCK = os.path.join(POND_DIR, ".pond-auto.lock")
BAK = os.path.join(POND_DIR, "chain.json.bak")
LOG = os.path.join(POND_DIR, "pond-auto.log")

def log(msg):
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

def get_temp():
    try:
        out = subprocess.check_output(["termux-battery-status"], timeout=5).decode()
        o = json.loads(out)
        t = o.get("temperature")
        if t is None:
            return None, "none"
        return f"{float(t):.1f}C", "termux-battery-status"
    except Exception as e:
        return None, f"error:{e}"

def get_last():
    lines = open(CHAIN).read().strip().splitlines()
    v14 = []
    for l in lines:
        try:
            o = json.loads(l)
            if o.get("v") == "14.0" and "head" in o:
                v14.append(o)
        except:
            pass
    return v14[-1], len(v14)

def verify_last():
    # Re-run verify_v14.py logic, return True if ALL PASS
    try:
        r = subprocess.run([sys.executable, os.path.join(POND_DIR, "verify_v14.py")], cwd=POND_DIR, capture_output=True, text=True, timeout=10)
        return "ALL PASS" in r.stdout
    except Exception as e:
        log(f"VERIFY ERROR: {e}")
        return False

def seal_once(dry=False):
    if os.path.exists(LOCK):
        log(f"ABORT: lock exists - another writer running. No seal.")
        return False
    if not dry:
        open(LOCK, "w").write(str(time.time()))
    try:
        last, count = get_last()
        live = last["live"] + 1
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
        temp, temp_source = get_temp()
        if temp is None:
            log(f"ABORT live {live}: cannot read real temp source={temp_source}. No fake temp. No seal.")
            return False
        packet_obj = {"v":"14.0","live":live,"ts":ts,"prev_hash":last["head"],"temp":temp,"temp_source":temp_source,"drift":"NOT_COMPUTED","interval":600}
        packet_str = json.dumps(packet_obj, separators=(",",":"), sort_keys=False)
        head = sha256_hex(packet_str)
        prev_ts = datetime.fromisoformat(last["ts"])
        now_ts = datetime.fromisoformat(ts)
        real_gap = int((now_ts - prev_ts).total_seconds())
        log(f"Seal {live} ts {ts} temp {temp} gap {real_gap}s head {head[:16]}...")
        if dry:
            log("DRY-RUN: wrote NOTHING")
            return True
        shutil.copy(CHAIN, BAK)
        out_obj = dict(packet_obj)
        out_obj["head"] = head
        out_obj["real_gap_sec"] = real_gap
        with open(CHAIN, "a") as f:
            f.write(json.dumps(out_obj, separators=(",",":")) + "\n")
        # Verify after every seal - if fails, STOP
        if not verify_last():
            log(f"CRITICAL: verify FAILED after sealing {live}. STOPPING LOOP. Chain may need manual check.")
            return False
        log(f"OK {live} verified ALL PASS")
        return True
    finally:
        if os.path.exists(LOCK) and not dry:
            try: os.remove(LOCK)
            except: pass

def main():
    args = sys.argv[1:]
    if "--dry-run" in args:
        seal_once(dry=True)
        return
    if "--once" in args:
        seal_once(dry=False)
        return
    if "--loop" in args:
        try:
            total = int(args[args.index("--loop")+1])
        except:
            total = 21600  # default 6h = 21600s
        log(f"AUTO LOOP START total {total}s interval 600s - press Ctrl+C to stop cleanly")
        start = time.time()
        while time.time() - start < total:
            ok = seal_once(dry=False)
            if not ok:
                log("LOOP STOPPED due to seal failure / abort. Check pond-auto.log")
                break
            # Sleep until next 600s boundary from last seal
            elapsed = time.time() - start
            # Simple: sleep 600s, honest gap will be logged next seal
            log("Sleep 600s...")
            time.sleep(600)
        log("AUTO LOOP DONE")
        return
    print("Usage: pond-auto-v2.py --dry-run | --once | --loop <seconds>")
    print("Example 6h: python3 pond-auto-v2.py --loop 21600")

if __name__ == "__main__":
    main()
