# QR Shortener (FastAPI + Render)

A minimal URL shortener and QR generator with web UI and JSON API. Monetize with ads and donations. MVP‑ready for Render Free plan.

## Quickstart (Local)
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://localhost:8000

## Environment
- `BASE_URL` – public base URL (e.g., your Render URL)
- `ADSENSE_CLIENT_ID`, `ADSENSE_SLOT` – if using AdSense
- `DONATE_PROVIDER=paypal`, `PAYPAL_BUSINESS_EMAIL` – for donations

## Deploy on Render
1. Push repo to GitHub.
2. In Render, New + → Web Service, connect repo, select Python.
3. Render reads render.yaml, builds, and starts uvicorn.
4. Set BASE_URL to the Render public URL.

## API
- `POST /api/v1/shorten {url}` → `{id, short_url, qr_b64_png}`
- `GET /api/v1/stats/{id}` → stats
- `GET /api/v1/qrcode?data=...` → `{b64_png}`

## License
MIT
