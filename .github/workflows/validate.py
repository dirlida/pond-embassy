import os, re, json, hashlib, pathlib, subprocess
body = os.environ.get('ISSUE_BODY','') or ''
title = os.environ.get('ISSUE_TITLE','') or ''
num = os.environ.get('ISSUE_NUMBER','')
# Only handle Recording Requests - skip others, but DO run (so no "No jobs were run")
if 'Recording Request' not in title and 'Recording Request' not in body:
    print("Not a Recording Request - skipping, job ran ok")
    raise SystemExit(0)
fp_m = re.search(r'([a-f0-9]{64})', body.lower())
fp = fp_m.group(1) if fp_m else ''
def comment(msg):
    try:
        subprocess.run(['gh','issue','comment',num,'--body',msg], check=False, env={**os.environ,'GH_TOKEN':os.environ.get('GH_TOKEN','')})
    except Exception as e:
        print("comment fail", e)
def close(msg):
    comment(msg)
    try:
        subprocess.run(['gh','issue','close',num,'--comment',msg], check=False, env={**os.environ,'GH_TOKEN':os.environ.get('GH_TOKEN','')})
    except Exception as e:
        print("close fail", e)
if not fp:
    close("Invalid: No valid 64-hex fingerprint found. Please create a fingerprint in the Embassy and retry.")
    raise SystemExit(0)
nonce_m = re.search(r'Proof of Work Nonce.*?(\d+)', body, re.S)
nonce = nonce_m.group(1) if nonce_m else ''
pow_ok = False
if nonce:
    h = hashlib.sha256((fp + nonce).encode()).hexdigest()
    pow_ok = h.startswith('00')
print(f"FP {fp[:12]} PoW {pow_ok} nonce {nonce}")
chain_p = pathlib.Path('core/chain.json')
already = fp in chain_p.read_text() if chain_p.exists() else False
pend_p = pathlib.Path('core/pending.json')
try:
    pending = json.loads(pend_p.read_text()).get('pending', [])
except:
    pending = []
in_pending = any(x.get('fingerprint')==fp for x in pending)
if not pow_ok:
    close(f"Invalid: Proof of work failed for {fp[:12]}. Browser must find nonce where SHA-256(fingerprint+nonce) starts with 00.")
elif already:
    comment(f"Already sealed in chain: {fp}. No duplicate block created.")
    close(f"Duplicate: Already sealed in chain.")
elif in_pending:
    comment(f"Already pending: {fp}. Check status in Embassy.")
    close(f"Duplicate: Already pending.")
else:
    comment(f"Valid: {fp[:12]} queued for sealing. Status: Pending. Sealer will add it to chain and update HEAD.")
    print("VALID - would add to pending via next step")
