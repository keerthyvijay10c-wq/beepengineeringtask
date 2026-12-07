# Beep Engineering Task — Backend

A small job-feed search API built on the supplied fictional job dataset.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests

From this directory:

```bash
pytest -q
```

## Start the API

```bash
uvicorn app:app --reload
```

Then visit `http://127.0.0.1:8000/docs`.

## Search examples

- `GET http://127.0.0.1:8000/jobs`
- `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- `GET http://127.0.0.1:8000/jobs?fresher_only=false`

The API returns a JSON array sorted by `posted_on` descending. By default, only fresher-friendly roles are included.
