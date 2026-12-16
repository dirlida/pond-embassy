import json, pathlib
from flask import Flask, render_template, jsonify, request, abort, redirect
import sys, pathlib

# --- MINI-APPS: aggregate from domains/*/data.json, read-only ---
import json as _json, glob as _glob, os as _os
def load_all_domains():
    out = []
    for f in sorted(_glob.glob("domains/*/data.json")):
        name = _os.path.basename(_os.path.dirname(f))
        try:
            d = _json.load(open(f))
        except: d = {}
        out.append({"name": name, "data": d})
    return out

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / 'core'))
from seal_gateway import seal_from_app
app = Flask(__name__)
@app.after_request
def no_cache(r):
    r.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    r.headers['Pragma'] = 'no-cache'
    r.headers['Expires'] = '0'
    return r
BASE = pathlib.Path(__file__).resolve().parent.parent
_COLLECTIONS=json.loads(pathlib.Path(__file__).parent.joinpath('domains.json').read_text())['collections']
DOMAINS=[d for c in _COLLECTIONS for d in c['domains']]
def load_domain(name):
    p = BASE / "domains" / name / "data.json"
    if not p.exists():
        return {"name": name, "title": name.replace("-"," ").title(), "world": {"summary": "", "items": []}, "library": {"summary": "", "sources": []}, "papers": {"drafts": [], "essays": []}, "state": "empty"}
    return json.loads(p.read_text())
def save_domain(name, data):
    (BASE / "domains" / name / "data.json").write_text(json.dumps(data, indent=2))
def load_chain():
    # SINGLE TRUTH: count/head from live.json, entries from chain.json array
    try: live = json.loads((BASE / "core" / "live.json").read_text())
    except: live = {}
    try:
        d = json.loads((BASE / "core" / "chain.json").read_text())
        if isinstance(d, dict): d = d.get("entries", []) or []
        if not isinstance(d, list): d = []
    except: d = []
    count = int(live.get("LIVE") or live.get("COUNT") or live.get("n") or (d[-1].get("n") if d else 0))
    head = live.get("HEAD") or (d[-1].get("hash") or d[-1].get("HEAD") or "" if d else "")
    return {"count": count, "head": head, "entries": d, "live": live}

def seals_head():
    c = load_chain()
    return c["count"], str(c["head"])[:16]

def domain_counts():
    counts = {}
    for n in DOMAINS:
        d = load_domain(n) or {}
        w = len(d.get("world", {}).get("items", []))
        li = len(d.get("library", {}).get("sources", []))
        pa = sum(len(v) for v in d.get("papers", {}).values() if isinstance(v, list))
        counts[n] = {"world": w, "library": li, "papers": pa, "total": w+li+pa}
    return counts
def all_items(tab):
    out = []
    for n in DOMAINS:
        d = load_domain(n) or {}
        if tab == "world":
            for it in d.get("world", {}).get("items", []): out.append({"domain": n, "text": it.get("text") if isinstance(it, dict) else it})
        elif tab == "library":
            for it in d.get("library", {}).get("sources", []): out.append({"domain": n, "text": it.get("text") if isinstance(it, dict) else it})
        elif tab == "papers":
            for k, lst in d.get("papers", {}).items():
                if isinstance(lst, list):
                    for it in lst: out.append({"domain": n, "text": it.get("text") if isinstance(it, dict) else it, "kind": k})
    return out
def recent_seals(n=10):
    try:
        c = load_chain()
        entries = c["entries"]
        out = []
        for idx in range(len(entries)-1, max(-1, len(entries)-n-1), -1):
            e = entries[idx]
            if not isinstance(e, dict): continue
            prev = entries[idx-1] if idx > 0 else None
            gap = None
            if prev and isinstance(prev, dict) and e.get("mono_sec") is not None and prev.get("mono_sec") is not None:
                try: gap = round(float(e["mono_sec"]) - float(prev["mono_sec"]), 1)
                except: gap = None
            out.append({"live": e.get("n") or 0, "head": (e.get("hash") or "")[:16], "full_head": e.get("hash") or "", "prev": (e.get("prev") or "")[:16], "ts": str(e.get("sealed_at") or e.get("TS") or e.get("ts") or "")[:19].replace("T"," "), "gap": gap, "temp": e.get("temp") if e.get("temp") is not None else e.get("TEMP",""), "mono": e.get("mono_sec"), "boot": str(e.get("boot_id") or "")[:8], "packet": e.get("packet") or "", "v": e.get("v","old"), "note": f"{len(e.get('stamps',[]) or [])} stamps", "stamps": e.get("stamps",[]) or []})
        return out
    except Exception as e:
        print("recent_seals err", e)
        return []

def last_seal():
    r = recent_seals(1)
    return r[0] if r else None
@app.route("/")
def index():
    seals, head = seals_head()
    return render_template("home_v2.html", seals=seals, head=head, initial_view="home")

@app.route("/domains")
def domains_hub():
    return redirect("/world")
@app.route("/domains/<name>")
@app.route("/domains/<name>/<tab>")
def domain_page(name, tab="world"):
    if name not in DOMAINS: abort(404)
    if tab not in ["world","library","papers"]: tab = "world"
    seals, head = seals_head()
    d = load_domain(name)
    # load_domain returns dicts, not lists - unwrap one level
    if tab == "world":
        domain_items = (d.get("world") or {}).get("items", []) or []
    elif tab == "library":
        domain_items = (d.get("library") or {}).get("sources", []) or []
    elif tab == "papers":
        _pp = d.get("papers") or {}
        domain_items = list(_pp.get("drafts", []) or []) + list(_pp.get("essays", []) or [])
    else:
        domain_items = []
    return redirect("/world")  # v1 archived - was: render_template("domains/layout.html", domain=d, tab=tab, domain_items=domain_items, domains=DOMAINS, seals=seals, head=head, counts=domain_counts())
@app.route("/domains/<name>/add", methods=["POST"])
def domain_add(name):
    _tab = request.form.get('tab','world')
    _text = request.form.get('text','') or request.form.get('title','') or request.form.get('content','')
    _seal = seal_from_app(BASE, name, _tab, _text)
    if name not in DOMAINS: abort(404)
    data = load_domain(name); tab = request.form.get("tab", "world"); text = request.form.get("text", "").strip()
    if not text: return "empty", 400
    if tab == "world": data.setdefault("world", {}).setdefault("items", []).append({"text": text, "seal": _seal.get("seal"), "utc": _seal.get("utc"), "offset_s": _seal.get("offset_s"), "type": _seal.get("type")})
    elif tab == "library": data.setdefault("library", {}).setdefault("sources", []).append({"text": text, "seal": _seal.get("seal"), "utc": _seal.get("utc"), "offset_s": _seal.get("offset_s"), "type": _seal.get("type")})
    elif tab == "papers":
        kind = request.form.get("kind", "drafts"); data.setdefault("papers", {}).setdefault(kind, []).append({"text": text, "seal": _seal.get("seal"), "utc": _seal.get("utc"), "offset_s": _seal.get("offset_s"), "type": _seal.get("type")})
    data["state"] = "active"; save_domain(name, data)
    seals, head = seals_head()
    return redirect("/world")  # v1 archived - was: render_template("domains/layout.html", domain=data, tab=tab, domains=DOMAINS, seals=seals, head=head, counts=domain_counts())


@app.route("/world/add", methods=["POST"])
@app.route("/library/add", methods=["POST"])
@app.route("/papers/add", methods=["POST"])
def hub_add():
    tab = request.path.strip("/").split("/")[0]
    domain_name = request.form.get("domain", "energy")
    if domain_name not in DOMAINS: domain_name = "energy"
    # Reuse domain_add logic by forwarding
    with app.test_request_context(f"/domains/{domain_name}/add", method="POST", data=request.form.to_dict()):
        return domain_add(domain_name)

@app.route("/api/registry")
def registry():
    p = BASE / "ops" / "machine" / "registry.json"
    if p.exists(): return jsonify(json.loads(p.read_text()))
    return jsonify({"domains": DOMAINS, "routes": [f"/domains/{d}" for d in DOMAINS]})
@app.route("/api/domains/<name>")
def api_domain(name):
    if name not in DOMAINS: abort(404)
    return jsonify(load_domain(name))
@app.route("/api/chain")
def api_chain(): return jsonify(load_chain())
# moved run block to end - POND v2 fix

# --- POND v2: Pull + Feed API (added on top, core untouched) ---
from pull_api import save_pull, validate
@app.route("/api/pull", methods=["POST"])
def api_pull():
    p = request.get_json(force=True, silent=True) or {}
    # accept single object or list
    if isinstance(p, list):
        out=[save_pull(x) for x in p]
        return jsonify({"ok": all(o.get("ok") for o in out), "results": out})
    return jsonify(save_pull(p))

@app.route("/api/feed")
def api_feed():
    # LOCKED UI v2 feed - same shape card() expects, now reads cases[] as truth
    # Papers = stage=papers (unsolved, labs studying)
    # Library = stage=library (in-motion, tracking where case is at)
    # World = ALL cases, curated: Importance + Momentum + Proximity
    tab = request.args.get("tab","all")
    limit = int(request.args.get("limit",20))
    offset = int(request.args.get("offset",0))
    items=[]
    for n in DOMAINS:
        d=load_domain(n) or {}
        cases = d.get("cases",[]) or []
        # NEW: cases[] - full office model
        for c in cases:
            stage = c.get("stage","")
            # keep old card() fields so locked UI never breaks
            items.append({
                "domain": n, "layer": stage if stage in ("papers","library") else "world",
                "title": c.get("title",""), "text": c.get("question",""),
                "source": ", ".join(c.get("labs",[]) or []), "source_country": "",
                "status": c.get("status",""), "score": int(c.get("importance",50)),
                "utc": c.get("last_update",""), "evidence": c.get("still_unsolved",""),
                # FULL case - UI can use it when it wants, ignores it if not
                "case": c, "kind": stage,
                "labs": c.get("labs",[]), "importance": c.get("importance",50),
                "difficulty": c.get("difficulty",50), "proximity": c.get("proximity",""),
                "momentum": c.get("momentum",""), "still_unsolved": c.get("still_unsolved",""),
                "timeline": c.get("timeline",[]), "question": c.get("question",""),
            })
        # LEGACY: old text items, so we don't lose anything already sealed
        for it in (d.get("world") or {}).get("items",[]):
            if isinstance(it, dict) and it.get("case_id"): continue
            items.append({"domain":n,"layer":"world","title":it.get("title") or it.get("text"),"source":it.get("source",""),"source_country":it.get("source_country",""),"status":it.get("status",""),"score":it.get("superior_score",0),"utc":it.get("utc",""),"evidence":it.get("evidence","")})
        for it in (d.get("library") or {}).get("sources",[]):
            items.append({"domain":n,"layer":"library","title":it.get("title") or it.get("text"),"source":it.get("source",""),"source_country":it.get("source_country",""),"status":it.get("status",""),"score":it.get("superior_score",0),"utc":it.get("utc",""),"evidence":it.get("evidence","")})
        for k in ["drafts","essays"]:
            for it in (d.get("papers") or {}).get(k,[]):
                items.append({"domain":n,"layer":"papers","kind":k,"title":it.get("title") or it.get("text"),"source":it.get("source",""),"source_country":it.get("source_country",""),"status":it.get("status",""),"score":it.get("superior_score",0),"utc":it.get("utc",""),"evidence":it.get("evidence","")})
    # WORLD curation: not newest-first, most important first
    if tab=="world":
        m={"accelerating":20,"flat":0,"stalling":-20}; pr={"1y":20,"3y":10,"5y":5,"10y+":0,"unknown":0,"stuck":-10}
        def ws(x):
            c=x.get("case") or {}
            return int(c.get("importance",x.get("score",50))) + m.get(c.get("momentum","flat"),0) + pr.get(c.get("proximity","unknown"),0)
        # world shows all cases curated - papers + library together
        items=[x for x in items if x.get("case")]
        items.sort(key=ws, reverse=True)
    else:
        items.sort(key=lambda x: x.get("utc",""), reverse=True)
        if tab!="all":
            items=[x for x in items if x["layer"]==tab]
    # DEDUPE: same case id never appears twice in one feed
    seen=set(); uniq=[]
    for x in items:
        k=(x.get("case") or {}).get("id") or (x.get("domain"),x.get("title"),x.get("layer"))
        if k in seen: continue
        seen.add(k); uniq.append(x)
    items=uniq
    seals,head=seals_head()
    return jsonify({"seals":seals,"head":head,"count":len(items),"items":items[offset:offset+limit]})

@app.route("/api/live")
def api_live():
    seals,head=seals_head()
    try: live=json.loads((BASE/"core"/"live.json").read_text())
    except: live={}
    return jsonify({"seals":seals,"head":head,"live":live})

@app.route("/v2")
def home_v2():
    return redirect("/")


@app.route("/api/seals")
def api_seals():
    import json, os
    # Try every possible chain location / shape
    for path in ["core/chain.json", "../core/chain.json", "chain.json"]:
        if not os.path.exists(path):
            continue
        try:
            with open(path) as f:
                d = json.load(f)
            # Normalize: list OR dict with chain/seals/items/blocks
            lst = d if isinstance(d, list) else (d.get("chain") or d.get("seals") or d.get("items") or d.get("blocks") or d.get("history") or [])
            # If seals is a number (count) not a list, lst will be int -> skip
            if isinstance(lst, int):
                continue
            # Return last 50, newest last
            return {"ok": True, "count": len(lst), "seals": lst[-50:]}
        except Exception as e:
            return {"ok": False, "error": str(e), "path": path}
    return {"ok": False, "error": "no chain.json found", "seals": []}


@app.route("/api/marks")
def api_marks():
    import json, os
    try:
        with open("core/marks.json") as f: return {"ok": True, "marks": json.load(f)}
    except: return {"ok": True, "marks": []}


@app.route("/api/finance")
def api_finance():
    import json
    try:
        with open("core/finance.json") as f: return {"ok": True, "finance": json.load(f)}
    except: return {"ok": True, "finance": {"items": []}}


# ===== POND OFFICE - Papers / Library / World - full apps =====
# Uses domains/*/data.json as single truth. No new DB. No break to Home.
import datetime as _dt

def _all_cases():
    out=[]
    for n in DOMAINS:
        d=load_domain(n) or {}
        for c in d.get("cases",[]) or []:
            c=dict(c); c.setdefault("domain",n); out.append(c)
    return out

def _world_sorted(cases=None):
    # Curation: Importance first, then momentum, then proximity
    # World = showcase what Papers + Library discovered
    cases = cases if cases is not None else _all_cases()
    score_map={"accelerating":20,"flat":0,"stalling":-20}
    prox_map={"1y":20,"3y":10,"5y":5,"10y+":0,"unknown":0,"stuck":-10}
    def s(c):
        return int(c.get("importance",50)) + score_map.get(c.get("momentum","flat"),0) + prox_map.get(c.get("proximity","unknown"),0)
    return sorted(cases, key=s, reverse=True)

@app.route("/api/office/cases")
def api_cases():
    domain=request.args.get("domain",""); stage=request.args.get("stage","")
    cases=_all_cases()
    if domain: cases=[c for c in cases if c.get("domain")==domain]
    if stage: cases=[c for c in cases if c.get("stage")==stage]
    return jsonify({"count":len(cases),"cases":cases})

@app.route("/api/office/world")
def api_world():
    domain=request.args.get("domain","")
    cases=_all_cases()
    if domain: cases=[c for c in cases if c.get("domain")==domain]
    top=_world_sorted(cases)[:7]
    return jsonify({"count":len(top),"world":top,"generated_at":_dt.datetime.now().isoformat()})

@app.route("/api/office/case", methods=["POST"])
def api_add_case():
    j=request.get_json(force=True) or {}
    domain=j.get("domain","")
    if domain not in DOMAINS: return jsonify({"error":"bad domain"}),400
    if j.get("stage") not in ("papers","library"): return jsonify({"error":"stage must be papers or library"}),400
    d=load_domain(domain)
    nid=f"{domain}-{j.get('stage')}-{len(d.get('cases',[]))+1:03d}"
    case={"id":nid,"domain":domain,"stage":j.get("stage"),"title":j.get("title","")[:120],
      "question":j.get("question",""),"labs":j.get("labs",[]),"status":j.get("status","studying"),
      "importance":int(j.get("importance",50)),"difficulty":int(j.get("difficulty",50)),
      "proximity":j.get("proximity","unknown"),"momentum":j.get("momentum","flat"),
      "still_unsolved":j.get("still_unsolved",""),"timeline":j.get("timeline",[]),
      "last_update":_dt.date.today().isoformat()}
    d.setdefault("cases",[]).append(case)
    d["library"]["cases"]=[c for c in d["cases"] if c.get("stage")=="library"]
    d["papers"]["cases"]=[c for c in d["cases"] if c.get("stage")=="papers"]
    save_domain(domain,d)
    return jsonify({"ok":True,"case":case})

@app.route("/api/office/case/<case_id>/update", methods=["POST"])
def api_update_case(case_id):
    j=request.get_json(force=True) or {}
    for n in DOMAINS:
        d=load_domain(n)
        for c in d.get("cases",[]):
            if c.get("id")==case_id:
                # timeline = never delete, only append - embassy rule
                if j.get("event"):
                    c.setdefault("timeline",[]).append({"date":_dt.date.today().isoformat(),"event":j["event"],"source":j.get("source","")})
                for k in ["status","importance","difficulty","proximity","momentum","still_unsolved","question"]:
                    if k in j: c[k]=j[k]
                c["last_update"]=_dt.date.today().isoformat()
                d["library"]["cases"]=[x for x in d["cases"] if x.get("stage")=="library"]
                d["papers"]["cases"]=[x for x in d["cases"] if x.get("stage")=="papers"]
                save_domain(n,d)
                return jsonify({"ok":True,"case":c})
    return jsonify({"error":"not found"}),404

@app.route("/case/<case_id>")
def case_detail(case_id):
    seals, head = seals_head()
    for n in DOMAINS:
        d = load_domain(n) or {}
        for c in d.get("cases",[]) or []:
            if c.get("id")==case_id:
                related = [x for x in d.get("cases",[]) if x.get("id")!=case_id]
                return render_template("case.html", seals=seals, head=head, case=c, domain=n, related=related, domains=DOMAINS)
    abort(404)

@app.route("/world")
@app.route("/library")
@app.route("/papers")
@app.route("/core")
def pond_app():
    seals, head = seals_head()
    view = request.path.strip("/") or "home"
    if view not in ["world","library","papers","core"]: view="home"
    return render_template("home_v2.html", seals=seals, head=head, initial_view=view)

# --- FLUTTER API ---
@app.route("/api/home")
def api_home():
    seals, head = seals_head()
    return jsonify({
        "seals": seals,
        "head": head,
        "last_seal": last_seal(),
        "recent": recent_seals(5),
        "counts": domain_counts(),
    })

@app.route("/api/world")
def api_world_items():
    return jsonify(all_items("world")[:50])

@app.route("/api/library")
def api_library():
    return jsonify(all_items("library")[:50])

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

