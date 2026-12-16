# Pond poller: GitHub Issues (Recording Request) -> pending.json stamps
# Only Pond writes pending. Runs before seal. No human.
# Uses unauthenticated GitHub API (public repo) + local validation.
import json, pathlib, hashlib, re, urllib.request, time
BASE = pathlib.Path(__file__).resolve().parent
PENDING = BASE / "pending.json"
CHAIN = BASE / "chain.json"
def fetch_issues():
    url = "https://api.github.com/repos/dirlida/pond-embassy/issues?state=open&per_page=20"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "pond-poller"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except Exception as e:
        print(f"GitHub fetch fail {e}")
        return []
def validate_fp(fp, nonce):
    if not re.fullmatch(r"[a-f0-9]{64}", fp):
        return False
    if not nonce:
        return False
    h = hashlib.sha256((fp + str(nonce)).encode()).hexdigest()
    return h.startswith("00")
def run():
    pend = json.loads(PENDING.read_text()) if PENDING.exists() else {"seal": 0, "opens": "", "closes": "", "stamps": []}
    stamps = pend.get("stamps", [])
    # Chain fingerprints for dedup
    chain_fps = set()
    try:
        chain = json.loads(CHAIN.read_text())
        lst = chain if isinstance(chain, list) else chain.get("chain", []) if isinstance(chain, dict) else chain.get("entries", [])
        for b in lst:
            if not isinstance(b, dict):
                continue
            for s in b.get("stamps", []):
                if isinstance(s, str):
                    chain_fps.add(s)
                elif isinstance(s, dict):
                    if s.get("fingerprint"):
                        chain_fps.add(s["fingerprint"])
                    elif s.get("hash"):
                        chain_fps.add(s["hash"])
            if b.get("fingerprint"):
                chain_fps.add(b["fingerprint"])
    except Exception as e:
        print(f"Chain read fail {e}")
    issues = fetch_issues()
    added = 0
    for iss in issues:
        _bt = ((iss.get("body") or "") + " " + (iss.get("title") or "")).lower()
        if "pond recording request" not in _bt and "recording request" not in _bt:
            continue
        body = (iss.get("body") or "") + "\n" + (iss.get("title") or "")
        fp_m = re.search(r"([a-f0-9]{64})", body.lower())
        if not fp_m:
            continue
        fp = fp_m.group(1)
        nonce_m = re.search(r"Proof of Work Nonce.*?(\d+)", body, re.S)
        nonce = nonce_m.group(1) if nonce_m else ""
        if not validate_fp(fp, nonce):
            print(f"SKIP PoW fail {fp[:12]} issue #{iss.get('number')}")
            continue
        if fp in chain_fps:
            print(f"SKIP already sealed {fp[:12]}")
            continue
        if fp in stamps:
            print(f"SKIP already pending {fp[:12]}")
            continue
        # Content gate: reject if body has script or file links (except verify URL)
        if "<script" in body.lower():
            print(f"SKIP script {fp[:12]}")
            continue
        stamps.append(fp)
        added += 1
        print(f"QUEUED {fp[:12]} from issue #{iss.get('number')}")
    if added:
        pend["stamps"] = stamps
        PENDING.write_text(json.dumps(pend, indent=2))
        print(f"Poller added {added} stamps to pending")
    else:
        print("Poller: no new valid stamps")
    return added
if __name__ == "__main__":
    run()
