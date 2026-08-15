# URL Info API

Fetch metadata for any URL: title, meta description, keywords, author,
favicon, canonical link, language, Open Graph tags, and word count.

## Endpoints

- `GET /api/info?url=<webpage>` — main endpoint
- `GET /api/quota` — tier + remaining calls

## Auth

Same pattern as webclean-api: `X-API-Key` header (demo keys: `demo-free`,
`demo-pro`) or RapidAPI proxy secret.

## Workflow

```bash
cd /storage/emulated/0/AI-Projects/html-test/url-info-api
python -m pytest
git add . && git commit -m "msg" && git push
```

Push to GitHub `main` → Render auto-deploys.

## Status

Active project. See `PROGRESS.md` (local, gitignored) for handoff notes.
