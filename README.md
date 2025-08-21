# Flask Sensitive Demo

A tiny Flask app for classroom use that shows a form with sample "sensitive" fields
(username, password, API key, IP address). **Do not submit real secrets**.

## Quick start (Windows / macOS / Linux)

```bash
# 0) Create and activate a virtual env (recommended)
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# cmd:
.\.venv\Scripts\activate.bat
# macOS/Linux:
# source .venv/bin/activate

# 1) Install dependencies
pip install -r requirements.txt

# 2) Configure SECRET_KEY (for CSRF protection)
copy .env.example .env  # or cp on macOS/Linux
# then edit .env if you want

# 3) Run
python app.py
# Visit http://127.0.0.1:5000
```

## Notes
- `.env` is ignored by git. Never commit real secrets.
- This app only masks/displays submitted data; it **does not** store anything.
