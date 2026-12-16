"""POND Pull API - v2. Validates scanner JSON, saves to domains, stamps pending. Never seals directly."""
import json, pathlib, datetime
BASE = pathlib.Path(__file__).resolve().parent.parent
DOMAINS_JSON = BASE / "app" / "domains.json"
import sys
sys.path.insert(0, str(BASE / "core"))
from seal_gateway import stamp

ALLOWED_DOMAINS = []
try:
    cols = json.loads((DOMAINS_JSON).read_text())['collections']
    ALLOWED_DOMAINS = [d for c in cols for d in c['domains']]
except: ALLOWED_DOMAINS = ["energy","ai-computation","health","earth","water","food","materials","transport","money","power","law","time","information","cyber","choke-points","pond-build"]

ALLOWED_LAYERS = ["papers","library","world"]
ALLOWED_STATUS = ["hypothesis","experiment","trial","preprint","breakthrough","in_motion","real_time"]
TIER_A = ["US","CN","UK","DE","FR","IL","SG","JP","KR","CH"]

def validate(p):
    errs=[]
    if not isinstance(p, dict): return ["not a json object"]
    for k in ["domain","layer","title","source","source_country","status","evidence"]:
        if not p.get(k): errs.append(f"missing {k}")
    if p.get("domain") not in ALLOWED_DOMAINS: errs.append(f"bad domain {p.get('domain')}")
    if p.get("layer") not in ALLOWED_LAYERS: errs.append(f"bad layer {p.get('layer')}")
    if p.get("status") not in ALLOWED_STATUS: errs.append(f"bad status {p.get('status')}")
    if p.get("boring") is True: errs.append("BORING - quarterly stats / no mechanism - auto reject")
    # Superior Score check - if provided, must be 0-100
    s = p.get("superior_score")
    if s is not None:
        try:
            s=float(s)
            if not (0<=s<=100): errs.append("superior_score out of 0-100")
        except: errs.append("superior_score not a number")
    return errs

def save_pull(p):
    errs = validate(p)
    if errs: return {"ok": False, "errors": errs}
    domain = p["domain"]; layer = p["layer"]
    f = BASE / "domains" / domain / "data.json"
    d = json.loads(f.read_text())
    now = datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00","Z")
    item = {
        "text": p["title"],
        "title": p["title"],
        "source": p["source"],
        "source_country": p["source_country"],
        "deployment_country": p.get("deployment_country",""),
        "status": p["status"],
        "evidence": p["evidence"],
        "superior_score": p.get("superior_score", 0),
        "tier_a": p.get("source_country") in TIER_A,
        "utc": now,
        "type": f"{layer}.pull",
    }
    if layer == "world":
        d.setdefault("world", {}).setdefault("items", []).append(item)
    elif layer == "library":
        d.setdefault("library", {}).setdefault("sources", []).append(item)
    elif layer == "papers":
        # papers -> drafts if hypothesis/experiment, essays if breakthrough/preprint
        key = "drafts" if p["status"] in ["hypothesis","experiment","trial"] else "essays"
        d.setdefault("papers", {}).setdefault(key, []).append(item)
    f.write_text(json.dumps(d, indent=2))
    # Stamp only - auto-sealer will seal it in next 600s window
    s = stamp(f"{layer}.pull", domain=domain, text=p["title"], extra={"source": p["source"], "source_country": p["source_country"], "status": p["status"], "score": p.get("superior_score",0)})
    return {"ok": True, "saved_to": f"domains/{domain}/data.json -> {layer}", "stamp": s, "next_seal": "waits for next 600s auto-seal, chain untouched until then"}
