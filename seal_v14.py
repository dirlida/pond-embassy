#!/usr/bin/env python3
# POND v14.0 sealer - Path B - ONE seal per run, no daemon, no loop
# Usage: python3 seal_v14.py
# It reads chain.json last line, builds packet for live+1, SHA256, appends, exits
import json, hashlib, subprocess, shutil, os, datetime

CHAIN = "chain.json"

def get_temp():
    try:
        out = subprocess.check_output(["termux-battery-status"], text=True, timeout=5)
        d = json.loads(out)
        t = d.get("temperature")
        if t is None:
            return "UNKNOWN", "none"
        return f"{float(t):.1f}C", "termux-battery-status"
    except Exception:
        return "UNKNOWN", "none"

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

def main():
    # Backup first - we never lose a chain again
    if os.path.exists(CHAIN):
        shutil.copyfile(CHAIN, CHAIN + ".bak")

    lines = open(CHAIN).read().strip().splitlines()
    last = json.loads(lines[-1])
    last_live = int(last.get("LIVE", last.get("live", 3513)))
    last_ts = last.get("TS", last.get("ts", "2026-11-06T15:17:09+00:00"))

    # Bridge for 3514: 3513 has no real hash, so prev = SHA256(placeholder string)
    if last_live == 3513:
        prev_hash = sha256_hex("POND-3513-PLACEHOLDER:a4c1a2285f33c07a")
    else:
        prev_hash = last.get("head", last.get("HEAD", ""))
        if len(prev_hash) != 64:
            print(f"FAIL: prev head is not 64 hex: {prev_hash}")
            return

    new_live = last_live + 1
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    temp, temp_source = get_temp()

    # Packet - exact order, no spaces, this is what gets hashed
    packet_obj = {
        "v": "14.0",
        "live": new_live,
        "ts": ts,
        "prev_hash": prev_hash,
        "temp": temp,
        "temp_source": temp_source,
        "drift": "NOT_COMPUTED",
        "interval": 600
    }
    packet_str = json.dumps(packet_obj, separators=(",", ":"), sort_keys=False)
    head = sha256_hex(packet_str)

    # Real gap since last TS
    try:
        fmt = "%Y-%m-%dT%H:%M:%S+00:00"
        last_dt = datetime.datetime.strptime(last_ts, fmt).replace(tzinfo=datetime.timezone.utc)
        now_dt = datetime.datetime.strptime(ts, fmt).replace(tzinfo=datetime.timezone.utc)
        real_gap = int((now_dt - last_dt).total_seconds())
    except Exception:
        real_gap = -1

    chain_line = {
        "v": "14.0",
        "live": new_live,
        "ts": ts,
        "prev_hash": prev_hash,
        "head": head,
        "temp": temp,
        "temp_source": temp_source,
        "drift": "NOT_COMPUTED",
        "interval": 600,
        "real_gap_sec": real_gap
    }

    print(f"Packet: {packet_str}")
    print(f"HEAD: {head}")
    print(f"Temp: {temp} via {temp_source}")
    print(f"Real gap since {last_live}: {real_gap}s")

    confirm = input(f"Seal {new_live} ? type YES to append: ").strip()
    if confirm != "YES":
        print("Aborted, nothing written.")
        return

    with open(CHAIN, "a") as f:
        f.write(json.dumps(chain_line, separators=(",", ":")) + "\n")
    print(f"Sealed {new_live} -> {CHAIN}")

if __name__ == "__main__":
    main()
