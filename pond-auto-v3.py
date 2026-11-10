#!/usr/bin/env python3
# POND Phase 3 DRAFT - DO NOT RUN UNTIL PHASE 2 PROVEN AND LOOP STOPPED
# Phase 3: Time-consumed proof - wall + mono + boot_id, retraceable, no Google time
# v14.1 - New fields: wall_ts, mono_sec, boot_id, wall_gap_sec, mono_gap_sec
# Old v14.0 seals stay valid, new seals are v14.1, verifier must handle both
import json, hashlib, os, sys, subprocess, time, shutil
from datetime import datetime, timezone

POND_DIR = "/data/data/com.termux/files/home/pond"
CHAIN = os.path.join(POND_DIR, "chain.json")
LOCK = os.path.join(POND_DIR, ".pond-auto.lock")
BAK = os.path.join(POND_DIR, "chain.json.bak")
LOG = os.path.join(POND_DIR, "pond-auto.log")

def log(msg):
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    line = f"[{ts}] [v14.1-DRAFT] {msg}"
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

def get_boot_id():
    try:
        return open("/proc/sys/kernel/random/boot_id").read().strip()
    except:
        return "UNKNOWN"

def get_last():
    lines = open(CHAIN).read().strip().splitlines()
    v14 = []
    for l in lines:
        try:
            o = json.loads(l)
            if o.get("v") in ("14.0", "14.1") and "head" in o:
                v14.append(o)
        except:
            pass
    return v14[-1]

def seal_once(dry=False):
    if os.path.exists(LOCK):
        log("ABORT: lock exists")
        return False
    if not dry:
        open(LOCK, "w").write(str(time.time()))
    try:
        last = get_last()
        live = last["live"] + 1
        wall_ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
        mono = time.monotonic()
        boot_id = get_boot_id()
        temp, temp_source = get_temp()
        if temp is None:
            log(f"ABORT live {live}: no real temp")
            return False
        # Gaps: wall_gap from prev wall_ts, mono_gap from prev mono_sec
        prev_wall = datetime.fromisoformat(last.get("wall_ts", last.get("ts")))
        now_wall = datetime.fromisoformat(wall_ts)
        wall_gap = int((now_wall - prev_wall).total_seconds())
        prev_mono = last.get("mono_sec")
        if prev_mono is None:
            mono_gap = None  # First v14.1 seal after v14.0, no prev mono to compare
            mono_note = "FIRST_V141_NO_PREV_MONO"
        else:
            mono_gap = int(mono - prev_mono)
            mono_note = "OK"
            # Phase 3 check: wall_gap vs mono_gap must agree within 30s, or reboot happened
            if last.get("boot_id") != boot_id:
                mono_note = "REBOOT_BOOT_ID_CHANGED_MONO_RESET"
            elif abs(wall_gap - mono_gap) > 30:
                log(f"CRITICAL TIME FAKE? live {live} wall_gap {wall_gap}s mono_gap {mono_gap}s diff {abs(wall_gap-mono_gap)}s - ABORT, do not seal")
                return False
        packet_obj = {"v":"14.1","live":live,"ts":wall_ts,"wall_ts":wall_ts,"mono_sec":mono,"boot_id":boot_id,"prev_hash":last["head"],"temp":temp,"temp_source":temp_source,"drift":"NOT_COMPUTED","interval":600,"wall_gap_sec":wall_gap,"mono_gap_sec":mono_gap,"mono_note":mono_note}
        packet_str = json.dumps(packet_obj, separators=(",",":"), sort_keys=False)
        head = sha256_hex(packet_str)
        log(f"Seal {live} wall {wall_ts} mono {mono:.1f} boot {boot_id[:8]}... wall_gap {wall_gap}s mono_gap {mono_gap} temp {temp} head {head[:16]}...")
        if dry:
            log("DRY-RUN: wrote NOTHING")
            return True
        shutil.copy(CHAIN, BAK)
        out_obj = dict(packet_obj)
        out_obj["head"] = head
        out_obj["real_gap_sec"] = wall_gap
        with open(CHAIN, "a") as f:
            f.write(json.dumps(out_obj, separators=(",",":")) + "\n")
        log(f"OK {live} sealed v14.1")
        return True
    finally:
        if os.path.exists(LOCK) and not dry:
            try: os.remove(LOCK)
            except: pass

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--loop", type=int, default=0)
    a = ap.parse_args()
    if a.dry_run:
        seal_once(dry=True)
    elif a.once:
        seal_once(dry=False)
    elif a.loop:
        import time as _t
        end = _t.time() + a.loop
        while _t.time() < end:
            seal_once(dry=False)
            _t.sleep(600)
        log("AUTO LOOP DONE")
    else:
        print("use --dry-run / --once / --loop 21600")
