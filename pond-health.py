#!/usr/bin/env python3
# POND Health Dashboard - READ-ONLY, safe to run while loop runs, writes NOTHING to chain.json
# Prints: last live, gap, temp, loop PID alive?, chain count, verify result
import json, os, subprocess, sys
from datetime import datetime, timezone

POND_DIR = "/data/data/com.termux/files/home/pond"
CHAIN = os.path.join(POND_DIR, "chain.json")

def main():
    print("=== POND HEALTH ===")
    print(f"Time: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00')}")
    # Chain
    try:
        lines = open(CHAIN).read().strip().splitlines()
        seals = []
        for l in lines:
            try:
                o = json.loads(l)
                if "head" in o:
                    seals.append(o)
            except: pass
        last = seals[-1]
        print(f"Chain: {len(seals)} seals, last live {last['live']} ts {last.get('ts')} temp {last.get('temp')} gap {last.get('real_gap_sec')}s head {last['head'][:16]}...")
        if len(seals) >= 2:
            prev = seals[-2]
            print(f"Prev: live {prev['live']} ts {prev.get('ts')}")
    except Exception as e:
        print(f"Chain ERROR: {e}")
    # Loop PID
    try:
        r = subprocess.run(["pgrep", "-f", "pond-auto-v2.py"], capture_output=True, text=True)
        pids = r.stdout.strip().split()
        if pids:
            print(f"Loop: ALIVE PID {','.join(pids)}")
        else:
            print("Loop: NOT RUNNING - check pond-auto.log, do NOT start second loop without checking why it stopped")
    except Exception as e:
        print(f"Loop check error: {e}")
    # Lock
    lock = os.path.join(POND_DIR, ".pond-auto.lock")
    print(f"Lock: {'EXISTS - writer active or stale' if os.path.exists(lock) else 'FREE'}")
    # Last log lines
    try:
        loglines = open(os.path.join(POND_DIR, "pond-auto.log")).read().strip().splitlines()
        print("Last log:")
        for l in loglines[-3:]:
            print(f"  {l}")
    except Exception as e:
        print(f"Log error: {e}")
    # Verify - read-only call to verify_v14.py
    try:
        r = subprocess.run([sys.executable, os.path.join(POND_DIR, "verify_v14.py")], cwd=POND_DIR, capture_output=True, text=True, timeout=10)
        last_line = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "no output"
        print(f"Verify v14: {last_line}")
    except Exception as e:
        print(f"Verify error: {e}")
    print("=== END ===")

if __name__ == "__main__":
    main()
