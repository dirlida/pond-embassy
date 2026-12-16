# POND CI sealer - GitHub Actions, no phone, no battery
# Reads pending.json, appends block to chain.json, updates live.json, closes issues
import json, pathlib, hashlib, os, urllib.request
BASE = pathlib.Path(__file__).resolve().parent
PENDING = BASE / "pending.json"
CHAIN = BASE / "chain.json"
LIVE = BASE / "live.json"
import datetime
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
pend = json.loads(PENDING.read_text()) if PENDING.exists() else {"seal":0,"opens":"","closes":"","stamps":[]}
stamps = pend.get("stamps", [])
if not stamps:
    print("No stamps - nothing to seal")
    raise SystemExit(0)
chain_data = json.loads(CHAIN.read_text()) if CHAIN.exists() else {"chain":[]}
lst = chain_data.get("chain",[]) if isinstance(chain_data,dict) else chain_data
last = lst[-1] if lst else {"n":0,"hash":"GENESIS"}
n = int(last.get("n",0))+1
prev = last.get("hash","GENESIS")
payload = prev + "".join(stamps) + now() + str(n)
head = hashlib.sha256(payload.encode()).hexdigest()
block = {"n":n,"hash":head,"prev":prev,"ts":now(),"stamps":stamps,"temp":"CI","opens":pend.get("opens",""),"closes":now()}
lst.append(block)
if isinstance(chain_data,dict): chain_data["chain"]=lst
else: chain_data=lst
CHAIN.write_text(json.dumps(chain_data,indent=2))
LIVE.write_text(json.dumps({"HEAD":head,"LIVE":n,"COUNT":n,"TS":now(),"TEMP":"CI"},indent=2))
PENDING.write_text(json.dumps({"seal":n+1,"opens":now(),"closes":"","stamps":[]},indent=2))
print(f"SEALED #{n} HEAD {head[:16]} stamps {len(stamps)}")
# Save sealed info for closer step
pathlib.Path(os.environ.get("GITHUB_OUTPUT","/tmp/out")).write_text(f"sealed_n={n}\nhead={head}\n")
# Also write a file closer can read
pathlib.Path(BASE/"last_seal.json").write_text(json.dumps({"n":n,"head":head,"stamps":stamps}))
