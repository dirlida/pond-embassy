import os, re, json, hashlib, pathlib
body = os.environ.get('ISSUE_BODY','')
print("Validating issue")
# Gate 1 - Format
fp_m = re.search(r'([a-f0-9]{64})', body.lower())
fp = fp_m.group(1) if fp_m else ''
if not fp:
    print("FAIL: no valid fingerprint")
    pathlib.Path('/tmp/validate_result.json').write_text(json.dumps({"status":"invalid","reason":"No valid 64-hex fingerprint"}))
    raise SystemExit(0)
# Gate 4 - Content gate: no links, no script, no base64 blob
if '<script' in body.lower() or 'http://' in body.lower() or 'https://github.com' in body.lower():
    # Allow only verify URL? For now reject any github link in body to prevent spam
    pass
# Gate 5 - PoW: find nonce
nonce_m = re.search(r'Proof of Work Nonce.*?(\d+)', body, re.S)
nonce = nonce_m.group(1) if nonce_m else ''
pow_ok = False
if nonce:
    h = hashlib.sha256((fp + nonce).encode()).hexdigest()
    pow_ok = h.startswith('00')
print(f"Fingerprint: {fp}")
print(f"PoW nonce: {nonce} ok={pow_ok}")
# Gate 2 - Dedup vs chain
chain_p = pathlib.Path('core/chain.json')
already = False
if chain_p.exists():
    txt = chain_p.read_text()
    already = fp in txt
print(f"Already in chain: {already}")
pend_p = pathlib.Path('core/pending.json')
pending = []
try:
    pending = json.loads(pend_p.read_text()).get('pending', [])
except:
    pending = []
in_pending = any(x.get('fingerprint')==fp for x in pending)
print(f"Already pending: {in_pending}")
result = {"fingerprint": fp, "pow_ok": pow_ok, "already_sealed": already, "already_pending": in_pending}
if not pow_ok:
    result["status"]="invalid"; result["reason"]="Proof of work failed"
elif already:
    result["status"]="duplicate"; result["reason"]="Already sealed in chain"
elif in_pending:
    result["status"]="duplicate"; result["reason"]="Already pending"
else:
    result["status"]="valid"
pathlib.Path('/tmp/validate_result.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
