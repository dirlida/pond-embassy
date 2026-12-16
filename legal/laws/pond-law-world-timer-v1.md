# POND LAW - WORLD TIMER - LOCKED 2026-11-12
1. Only Core + Time can make a seal. Never App, never a click.
2. Seal every 600s = 10 min, even if empty. Timer never stops.
3. App can only STAMP instantly into pending.json. Stamp keeps exact UTC + offset_s.
4. One seal = one 10-min window. Many stamps can live inside one seal.
5. Seal is frozen once closed. Stamp time cannot be moved without breaking chain hash.
6. LIVE only moves on timer tick. Never on Add.

## SCAR - 2026-11-12 19:40
- chain.json was truncated to 1 entry by old auto (save instead of append).
- Seals 1..3890 lost from file. Count preserved in live.json (LIVE 3891).
- Chain in file starts at 3891. 3891.prev = GENESIS is a restart marker, not true prev.
- From 3891 onward: chain is append-only, count = live.json LIVE, never len(chain).
- App must never use len(chain) as count. Fixed 2026-11-12 in load_chain / seals_head / recent_seals.

## SCAR - 2026-11-12 19:40
- chain.json truncated to 1 entry by old auto (save instead of append).
- Seals 1..3890 lost from file. Count preserved in live.json (LIVE 3891).
- Chain in file starts at 3891. 3891.prev = GENESIS is restart marker, not true prev.
- From 3891 onward: append-only, count = live.json LIVE, never len(chain).
- App fixed 2026-11-12: load_chain / seals_head / recent_seals read live.json for count.
- Proof seals: 3891=1 stamp, 3892=2 stamps, 3893=0 stamps (empty heartbeat).
