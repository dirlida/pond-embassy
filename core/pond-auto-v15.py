import subprocess, time, sys, pathlib, json
# One writer only. Seals every 600s RTC. Stops only when killed.
# On start: WAIT until last seal + 600s, do NOT seal instantly.
BASE = pathlib.Path(__file__).resolve().parent
def last_ts():
    try:
        c = json.loads((BASE / "chain.json").read_text())
        last = c[-1]
        ts = last.get("TS") or last.get("ts") or ""
        # "2026-11-12T22:17:49+00:00" -> epoch
        return int(time.mktime(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")))
    except Exception:
        return int(time.time())
first = True
while True:
    if first:
        wait = (last_ts() + 600) - int(time.time())
        if wait > 0:
            print(f"Engine start: waiting {wait}s until next 600s window (last + 600s)", flush=True)
            time.sleep(wait)
        first = False
    try:
        # Poll GitHub Issues -> pending before seal - only Pond writes pending
        try:
            pr = subprocess.run([sys.executable, str(BASE / "poll_github.py")], capture_output=True, text=True, timeout=60)
            print(f"[poll] {pr.stdout.strip()[:200]}", flush=True)
        except Exception as e:
            print(f"poll err {e}", flush=True)
        r = subprocess.run([sys.executable, str(BASE / "seal_v15.py")], capture_output=True, text=True, timeout=120)
        print(f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] {r.stdout.strip()[:200]} {r.stderr.strip()[:200]}", flush=True)
    except Exception as e:
        print(f"seal err {e}", flush=True)
    time.sleep(600)
