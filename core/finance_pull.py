import json, urllib.request, datetime, pathlib
OUT = pathlib.Path.home() / "pond/core/finance.json"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def yahoo(sym):
    # Yahoo chart API - free, no key
    d = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=2d&interval=1d")
    res = d["chart"]["result"][0]
    meta = res["meta"]
    price = meta.get("regularMarketPrice")
    prev = meta.get("previousClose") or meta.get("chartPreviousClose")
    chg = ((price-prev)/prev*100) if price and prev else 0
    return price, chg

items = []
try:
    cg = get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true")
    for sym, key in [("BTC","bitcoin"),("ETH","ethereum")]:
        p = cg[key]["usd"]; c = cg[key]["usd_24h_change"]
        mood = "declining" if c < -3 else "declining" if c < 0 else "rising" if c > 1 else "flat"
        items.append({"symbol":sym,"price":f"{p:,.2f}" if p<10000 else f"{p:,.0f}","change":f"{c:+.2f}%","mood":mood})
except Exception as e:
    print("coingecko fail", e)

try:
    fx = get("https://api.exchangerate-api.com/v4/latest/USD")
    usdmad = fx["rates"]["MAD"]
    eur_usd = fx["rates"]["EUR"]
    eurmad = usdmad / eur_usd if eur_usd else 0
    items.append({"symbol":"USD/MAD","price":f"{usdmad:.4f}","change":"live","mood":"live"})
    items.append({"symbol":"EUR/MAD","price":f"{eurmad:.4f}","change":"live","mood":"live"})
except Exception as e:
    print("fx fail", e)

# Yahoo: S&P, Nasdaq, Gold, WTI, DXY, VIX, 10Y
for sym, label, fmt in [
    ("^GSPC","S&P 500","{:,.2f}"),
    ("^IXIC","NASDAQ","{:,.2f}"),
    ("GC=F","GOLD","{:,.2f}"),
    ("CL=F","WTI","{:,.2f}"),
    ("DX-Y.NYB","DXY","{:,.2f}"),
    ("^VIX","VIX","{:,.2f}"),
    ("^TNX","US 10Y","{:.2f}%"),
]:
    try:
        p, c = yahoo(sym)
        mood = "rising" if c>2 else "rising" if c>0.5 else "declining" if c<-0.5 else "declining" if c<-3 else "flat"
        price_s = fmt.format(p) if sym=="^TNX" else fmt.format(p)
        items.append({"symbol":label,"price":price_s,"change":f"{c:+.2f}%","mood":mood})
    except Exception as e:
        print("yahoo fail", sym, e)

out = {"finance":{
    "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    "items": items,
    "headlines": [
        "Live pull - CoinGecko + exchangerate-api + Yahoo. Updated from live sources.",
        "Check POND /api/finance - updated timestamp should be today.",
    ]
}}
if len(items) < 10:
    print(f'PARTIAL {len(items)} - keeping last good')
else:
    OUT.write_text(json.dumps(out, indent=2))
print("WROTE", OUT, "items:", len(items))
