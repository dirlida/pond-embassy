# POND Embassy v15 - Linguist recount 2026-12-16 - No logic change, seal still SHA256 chain
import json, hashlib, time, pathlib, subprocess, os, glob
CORE = pathlib.Path(__file__).parent
CHAIN = CORE / "chain.json"
LIVE = CORE / "live.json"
PENDING = CORE / "pending.json"

def get_mono():
    try: return float(pathlib.Path("/proc/uptime").read_text().split()[0])
    except: return time.monotonic()

def get_boot_id():
    try: return pathlib.Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    except: return "unknown-boot"

def get_temp():
    # POND TEMP = BATTERY temp - HONEST, VERIFIABLE, OFFLINE.
    # Fixed 2026-12-03: phone has no air-temp sensor, so we do NOT fake weather.
    # Battery temp from termux-battery-status, verifiable via same command.
    # Air temp is best-effort only, stored separately, never blocks seal.
    try:
        out = subprocess.check_output(["termux-battery-status"], text=True, timeout=5)
        v = float(json.loads(out).get("temperature", 0))
        if v > 100: v = v / 10.0
        if 10 < v < 60:
            print(f"BATTERY TEMP {v}C via termux-battery-status - VERIFIABLE, NOT AIR TEMP")
            return round(v, 1)
    except Exception as e:
        print(f"battery temp failed: {e}")
    # Fallback thermal, still phone temp, not air
    for zp in sorted(glob.glob("/sys/class/thermal/thermal_zone*/temp")):
        try:
            v = int(pathlib.Path(zp).read_text().strip())
            c = v / 1000.0 if v > 1000 else float(v)
            if 10 < c < 60:
                print(f"PHONE THERMAL {c}C - NOT AIR TEMP")
                return round(c, 1)
        except: pass
    print("TEMP SCAR: no battery/thermal read, sealing 0.0 - KNOWN SCAR")
    return 0.0

def get_air_temp():
    # Best-effort only. Returns None on laggy net - never blocks, never faked.
    try:
        import urllib.request
        url = "https://api.open-meteo.com/v1/forecast?latitude=30.42&longitude=-9.6&current=temperature_2m&timezone=auto"
        with urllib.request.urlopen(url, timeout=8) as r:
            j = json.loads(r.read().decode())
        v = float(j["current"]["temperature_2m"])
        if -10 < v < 55:
            print(f"AIR TEMP Agadir {v}C via Open-Meteo - OPTIONAL")
            return round(v, 1)
    except Exception as e:
        print(f"air temp skipped (offline/lag): {e}")
    return None

def load_chain():
    d = json.loads(CHAIN.read_text())
    return d if isinstance(d, list) else d.get("entries", [])

def make_packet(n, wall_ts, mono, boot_id, temp, drift, prev, stamps, opens, closes):
    stamps_str = json.dumps(stamps, sort_keys=True, separators=(",", ":"))
    return f"pond-kernel-32k|v15|n={n}|wall={wall_ts}|mono={mono:.3f}|boot={boot_id}|temp={temp}|drift={drift}|prev={prev}|opens={opens}|closes={closes}|stamps={stamps_str}"

def seal():
    import os
    lock = pathlib.Path("core/seal.lock")
    if lock.exists():
        print("SEAL LOCKED - another sealer is running, skipping")
        return None
    lock.write_text(str(os.getpid()))
    try:
        return _seal_inner()
    finally:
        try: lock.unlink()
        except: pass

def _seal_inner():
    chain = load_chain()
    last = chain[-1]
    live = json.loads(LIVE.read_text())
    n = int(live.get("LIVE", last["n"])) + 1
    closes_dt = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    # FIX: opens = last closes ONLY if last closes <= now, else last sealed_at / TS
    # Prevents inheriting future window bug
    prev_closes = last.get("closes", closes_dt)
    if prev_closes > closes_dt:
        opens_dt = last.get("sealed_at", last.get("TS", closes_dt))[:19] + "Z" if isinstance(last.get("sealed_at"), str) else closes_dt
        # fallback: opens = closes - 600s
        opens_dt = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 600))
    else:
        opens_dt = prev_closes
    wall_ts = int(time.time())
    mono = get_mono()
    boot_id = get_boot_id()
    temp = get_temp()  # BATTERY, verifiable offline
    air = get_air_temp()  # OPTIONAL, None when offline/lag - never faked
    drift = float(live.get("DRIFT", 0.05))
    prev = last["hash"]
    # LINK FIX: read pending stamps
    stamps = []
    try:
        if PENDING.exists():
            pj = json.loads(PENDING.read_text())
            if isinstance(pj, dict) and isinstance(pj.get('stamps'), list):
                stamps = pj['stamps']
                PENDING.write_text(json.dumps({'seal': n+1, 'opens': closes_dt, 'closes': '', 'stamps': []}, indent=2))
    except Exception as e:
        print(f'PENDING READ ERR {e}')
        stamps = []
    packet = make_packet(n, wall_ts, mono, boot_id, temp, drift, prev, stamps, opens_dt, closes_dt)
    h = hashlib.sha256(packet.encode()).hexdigest()
    seal_obj = {"n": n, "v": 15, "ts": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime()), "wall_ts": wall_ts, "mono_sec": round(mono, 3), "boot_id": boot_id, "temp": temp, "temp_source": "BATTERY", "air_temp": air, "temp_source": "BATTERY", "air_temp": air, "drift": drift, "stamps": stamps, "opens": opens_dt, "closes": closes_dt, "prev": prev, "packet": packet, "hash": h, "HEAD": h, "INTERVAL": 600}
    chain.append(seal_obj)
    CHAIN.write_text(json.dumps(chain, indent=2))
    LIVE.write_text(json.dumps({"HEAD": h, "LIVE": n, "COUNT": n, "TS": seal_obj["ts"], "TEMP": f"{temp}C", "TEMP_SOURCE": "BATTERY", "AIR_TEMP": air, "DRIFT": drift, "INTERVAL": 600}, indent=2))
    print(f"SEALED #{n} HEAD {h[:16]} temp {temp} mono {mono:.1f} boot {boot_id[:8]} opens {opens_dt} closes {closes_dt}")
    return seal_obj

if __name__ == "__main__":
    seal()

# --- GATE 6: Seal pending -> chain, append-only, re-validate ---
def seal_pending():
    import json, pathlib, hashlib, time, re
    pend_p = pathlib.Path('core/pending.json')
    chain_p = pathlib.Path('core/chain.json')
    live_p = pathlib.Path('core/live.json')
    try:
        pend = json.loads(pend_p.read_text()) if pend_p.exists() else {"pending": []}
    except:
        pend = {"pending": []}
    # pending format: support both {"pending": [...]} and {"stamps": [...]} (real pond format)
    items = pend.get("pending", []) if isinstance(pend, dict) else []
    if not items and isinstance(pend, dict) and "stamps" in pend:
        items = pend.get("stamps", [])
    if not items:
        return 0
    try:
        chain = json.loads(chain_p.read_text())
    except:
        chain = {"chain": []}
    lst = chain.get("chain", []) if isinstance(chain, dict) else chain
    prev = lst[-1].get("hash","") if lst and isinstance(lst[-1], dict) else ""
    sealed = 0
    for it in items:
        fp = str(it.get("fingerprint","")).lower().strip()
        if not re.fullmatch(r"[a-f0-9]{64}", fp):
            print(f"SKIP invalid fp {fp[:12]}")
            continue
        if any(fp in str(x) for x in lst):
            print(f"SKIP duplicate {fp[:12]}")
            continue
        nonce = str(it.get("pow_nonce",""))
        if nonce:
            h = hashlib.sha256((fp + nonce).encode()).hexdigest()
            if not h.startswith("00"):
                print(f"SKIP pow fail {fp[:12]}")
                continue
        ts = it.get("ts", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        entry = {"fingerprint": fp, "type": it.get("type","text"), "ts": ts, "prev": prev, "source": "github-issue"}
        h = hashlib.sha256((prev + fp + ts).encode()).hexdigest()
        entry["hash"] = h
        lst.append(entry)
        prev = h
        sealed += 1
    if isinstance(chain, dict):
        chain["chain"] = lst
    else:
        chain = lst
    chain_p.write_text(json.dumps(chain))
    # Clear pending, preserve format
    if isinstance(pend, dict) and "stamps" in pend:
        pend["stamps"] = []
        pend_p.write_text(json.dumps(pend))
    else:
        pend_p.write_text(json.dumps({"pending": []}))
    try:
        live = json.loads(live_p.read_text()) if live_p.exists() else {}
        if lst:
            live["HEAD"] = lst[-1].get("hash","")
            live["COUNT"] = len(lst)
            live["TS"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            live["PENDING_COUNT"] = 0
            live["LAST_SEAL"] = live["TS"]
        live_p.write_text(json.dumps(live, indent=2))
    except Exception as e:
        print("live fail", e)
    print(f"Sealed {sealed} into chain, HEAD={prev[:12]}")
    return sealed
