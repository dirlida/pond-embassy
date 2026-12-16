"""Pond Gateway - WORLD TIMER. Stamp only. Reads real LIVE format."""
import json, os
from datetime import datetime, timezone, timedelta
BASE = os.path.dirname(os.path.abspath(__file__))
PENDING = os.path.join(BASE, "pending.json")
LIVE = os.path.join(BASE, "live.json")
CHAIN = os.path.join(BASE, "chain.json")
def _load(p,d):
    try:
        with open(p) as f: return json.load(f)
    except: return d
def _live_n():
    live = _load(LIVE, {})
    # real format: LIVE, also support n / COUNT
    for k in ("LIVE","n","COUNT"):
        if k in live:
            try: return int(live[k])
            except: pass
    return 0
def _last_entry():
    try:
        c = json.load(open(CHAIN))
        if isinstance(c, list) and c: return c[-1]
        if isinstance(c, dict):
            e = c.get("entries") or []
            return e[-1] if e else None
    except: pass
    return None
def _current_open_seal():
    n = _live_n()
    last = _last_entry()
    # Try to get closes from last entry - support multiple field names
    closes_s = None
    if last:
        closes_s = last.get("closes") or last.get("TS") or last.get("ts") or last.get("sealed_at")
    if closes_s:
        try: opens = datetime.fromisoformat(str(closes_s).replace("Z","+00:00"))
        except: opens = None
    else:
        opens = None
    if not opens:
        now = datetime.now(timezone.utc)
        opens = now.replace(second=0, microsecond=0)
        opens = opens.replace(minute=(opens.minute//10)*10)
    closes = opens + timedelta(seconds=600)
    return n+1, opens, closes
def stamp(type_, domain="", text="", extra=None):
    now = datetime.now(timezone.utc)
    seal_n, opens, closes = _current_open_seal()
    offset = int((now-opens).total_seconds())
    offset = max(0, min(600, offset))
    s = {"seal": seal_n, "utc": now.isoformat().replace("+00:00","Z"), "offset_s": offset, "type": type_, "domain": domain, "text": text}
    if extra: s.update(extra)
    pending = _load(PENDING, None)
    if not pending or pending.get("seal") != seal_n:
        pending = {"seal": seal_n, "opens": opens.isoformat().replace("+00:00","Z"), "closes": closes.isoformat().replace("+00:00","Z"), "stamps": []}
    pending["stamps"].append(s)
    tmp = PENDING+".tmp"
    with open(tmp,"w") as f: json.dump(pending,f,indent=2)
    os.replace(tmp, PENDING)
    return s
def seal(*a, **kw): return stamp(*a, **kw)



def seal_from_app(*args, **kw):
    # App calls: seal_from_app(BASE, name, tab, text)
    if len(args) == 4:
        _base, domain, tab, text = args
        return stamp(f"{tab}.add", domain=domain, text=text, extra={"tab": tab})
    if len(args) == 3:
        domain, tab, text = args
        return stamp(f"{tab}.add", domain=domain, text=text, extra={"tab": tab})
    # fallback: stamp(**kw)
    return stamp(kw.get("type_","app.add"), domain=kw.get("domain",""), text=kw.get("text",""))
