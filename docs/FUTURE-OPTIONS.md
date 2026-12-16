# Future Options - Saved 2026-12-16
# Decision: Keep GitHub Issues as v1 for now. Do not rip out. Add options later as Phase 2.

## Current v1 - GitHub Issues (LIVE)
- Flow: Create -> Record -> GitHub Issue -> Validator -> Pond Poller -> Pending -> Seal -> Chain
- Pros: Free, public audit log, identity via GitHub, rate limit, spam gates in code
- Cons: Not convenient for non-tech. Requires GitHub account. App hijack on phone. Drop-off.
- Status: LIVE. Test stamp 9a15745c sealed in block 8657, HEAD 77eba0eb. Auto sealer with poller running.

## Option 2 - Cloudflare Worker + KV / D1 Queue (RECOMMENDED Phase 2)
- Flow: Embassy -> POST fingerprint only to Worker -> Worker validates format / PoW / dedup / rate limit by IP -> stores in KV -> Pond polls Worker every 10min -> pending -> seal
- Pros: No GitHub account, 1 tap, stays on Embassy, no app hijack, works for everyone
- Cons: Needs Worker code + KV, small setup. Loses public GitHub audit unless Worker also publishes public log.
- Design: Keep GitHub as audit mirror. Pond pushes sealed chain to GitHub after seal. Users do not need GitHub to Record. Worker only queues, Pond only writes chain. Same gates as GitHub validator.
- When to build: After users test GitHub v1 and confirm chain works.

## Option 3 - Email / Form Queue
- Flow: Embassy -> mailto: with fingerprint prefilled, or Formspree / Google Form -> Pond polls inbox / sheet -> validates -> seals
- Pros: Everyone has email, no GitHub
- Cons: Not public audit, spam harder, polling inbox fragile, manual-ish
- Status: Backup only, not preferred.

## Option 1b - Copy + Trusted Submitter (Current workaround for non-tech)
- Flow: Non-tech Create -> Copy Recording Request -> send via WhatsApp / Email to friend / lawyer -> that person submits via GitHub
- Pros: Works today, no new code
- Cons: Still needs GitHub person somewhere, not automatic for user
- Status: Documented in Docs, keep as fallback.

## Rules for Phase 2
- Do not remove GitHub queue. Add Worker as second queue. Pond polls both.
- Worker never writes chain. Only Pond writes chain.
- Same gates everywhere: format 64-hex, PoW SHA-256(fp+nonce) starts 00, dedup exact, rate limit, content gate (no content, no links, no files).
- Buttons stay professional: Create Fingerprint, Record in Chain, Download Stamp, Copy Share Link, Verify. No inner talk on buttons.
- Docs must say honestly: Chain file is rolling window, HEAD anchors full history. Pending is not recorded. Sealed is recorded.
