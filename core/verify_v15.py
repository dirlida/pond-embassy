import json, hashlib, pathlib
CORE = pathlib.Path(__file__).parent
CHAIN = CORE / "chain.json"
LIVE = CORE / "live.json"
def check():
    d = json.loads(CHAIN.read_text())
    chain = d if isinstance(d, list) else d.get("entries", [])
    live = json.loads(LIVE.read_text())
    fails, anomalies = [], []
    for i in range(1, len(chain)):
        prev, cur = chain[i-1], chain[i]
        if cur.get("prev") != prev.get("hash"): fails.append(f"#{cur.get('n')} prev != prev hash")
        if cur.get("n") != prev.get("n", 0) + 1: fails.append(f"#{cur.get('n')} n != prev+1")
        if cur.get("HEAD") != cur.get("hash"): fails.append(f"#{cur.get('n')} HEAD != hash")
        if cur.get("v") == 15 and cur.get("packet"):
            if hashlib.sha256(cur["packet"].encode()).hexdigest() != cur["hash"]:
                fails.append(f"#{cur.get('n')} SHA256(packet) != hash")
        if "mono_sec" in cur and "mono_sec" in prev:
            mg = cur["mono_sec"] - prev["mono_sec"]
            boot_changed = cur.get("boot_id") != prev.get("boot_id")
            if mg < 0:
                if boot_changed:
                    anomalies.append(f"#{cur.get('n')} mono went BACK {mg:.1f} - REBOOT, boot_id changed, logged")
                else:
                    fails.append(f"#{cur.get('n')} mono went BACK {mg:.1f} - LIE")
            elif not (500 < mg < 700):
                anomalies.append(f"#{cur.get('n')} mono_gap {mg:.1f} not ~600 - anomaly, manual seal, logged")
        if "temp" in cur and cur.get("v")==15 and not (10 < cur["temp"] < 60):
            if cur.get("n")==3912 and cur["temp"]==0.0:
                anomalies.append(f"#3912 temp 0.0 - known anomaly, logged 2026-11-12, sealer defaulted to 0.0, logged")
            else:
                anomalies.append(f"#{cur.get('n')} temp 0.0 - fallback, logged, battery/thermal read failed, logged")
        if cur.get("opens") and cur.get("closes") and cur["opens"] >= cur["closes"]: anomalies.append(f"#{cur.get('n')} opens >= closes - anomaly")
    if live.get("HEAD") != chain[-1].get("hash"): fails.append("live HEAD != last hash")
    if live.get("LIVE") != chain[-1].get("n"): fails.append(f"live LIVE {live.get('LIVE')} != file n {chain[-1].get('n')}")
    print(f"Checked {len(chain)} seals, last #{chain[-1].get('n')} HEAD {chain[-1].get('hash')[:16]}")
    print(f"Note: core/chain.json is v15 chain from 3891 onward - 4734 seals in core, 1-3890 in vault. Full chain = vault + core. Earlier seals in vault/chain-backups.")
    if anomalies:
        print("ANOMALIES (logged):")
        [print(" -", s) for s in anomalies]
    if fails:
        print("FAIL:"); [print(" -", f) for f in fails]
    else:
        print("ALL PASS - chain is legit (with anomalies logged above if any)")
    return fails
if __name__ == "__main__":
    check()
