# ALI AI v2.0

## Render settings
- Service type: Web Service
- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Health check path: `/health`

## Environment variables
- `OPENAI_API_KEY`: add the secret API key in Render Environment settings. Never put it in GitHub or the HTML.
- `OPENAI_MODEL`: optional; defaults to `gpt-6-luna`.

The app serves `index.html` and exposes `/api/chat`.
