# URL Info API — Progress & Handoff Notes

> Personal notes. Gitignored, never committed.

## Status (last updated: Aug 15, 2026)

- Core logic + 9 tests DONE and passing.
- Awaiting: GitHub repo creation + Render deploy + RapidAPI publish.

## What it does

`GET /api/info?url=<webpage>` returns: title, meta_description, meta_keywords,
author, favicon, canonical, lang, og (Open Graph tags), word_count.

- Logic in `info.py`. Endpoint + auth in `main.py`.
- Auth identical to webclean-api template (X-API-Key or RapidAPI proxy secret).
- RapidAPI proxy secret (shared value): `microapi-proxy-2026`

## Deployment

- GitHub repo: `https://github.com/stoner-arch/url-info-api` (create when ready)
- Render service name: `url-info-api` (defined in `render.yaml`)
- No env vars needed — everything baked into code defaults.

## TODO

- [ ] User creates GitHub repo `url-info-api` (no README)
- [ ] Push, connect to Render, verify `https://url-info-api.onrender.com/api/info?url=https://example.com` with `demo-free` key
- [ ] RapidAPI: new project, base URL, endpoint `/api/info`, gateway secret
      header `X-RapidAPI-Proxy-Secret` = `microapi-proxy-2026` (type it exactly),
      plans: Basic free 50/mo + Pro $5/mo
- [ ] Verify through gateway with real key
- [ ] Write this up in README
