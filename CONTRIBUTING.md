# Contributing

Thanks for your interest. Nudge is a small simulation, so contributions are welcome where they keep it honest and simple.

## Written contributor agreement

Contributions need a written contributor agreement before they can be merged. Contact the maintainer first; a pull request will not be merged until that agreement is on file. The project is MIT licensed (see [LICENSE](LICENSE)).

## Setup and tests

Python 3.11 or later. The application uses the standard library only; tests need pytest.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q                  # 297 tests, about two minutes
python -m app                        # run the app locally
```

Node.js is optional (one front-end test uses it). The explainer has its own tests: `python -m pytest -q explainer/test_explainer.py`.

## Style and rules for this repository

- Standard library only in `app/`. No new runtime dependency, no external network request from the page or server (a test enforces this).
- Every user-facing word comes from `copy/strings.json`; the page must not hard-code visible text (a test enforces this).
- Plain words. No dashes as punctuation in interface strings, no urgency language or countdowns, no inferred life events.
- Every claim in a document must match something the app does and a test or command can show. When a behavior or a count changes, search all documents for the old claim.
- The product is a simulation. Do not add real store, payment or voice-device calls.
- `vendor/` is a copy of an upstream library and stays unmodified; change it upstream and re-vendor it with its manifest.
- Never commit a real secret. Tokens are generated per run; the signing key is the public demo key unless `APPROVAL_RECEIPT_HMAC_KEY` is set.

## Making a change

1. Branch from `main`. Keep each pull request to one change, with a test that fails without it.
2. Run `python -m pytest -q` before you open the pull request.
3. Update the README and [CHANGELOG.md](CHANGELOG.md) when behavior, limits or counts change.

## Review process

One maintainer review is required before merging. Reviewers read for the failure cases first: what happens on a stale yes, a changed price, a timeout, a replayed request, a tampered receipt. Changes to the approval path (`app/service.py`, `app/mcp.py`, `app/server.py`) get a second read.

## Using AI assistance

LLM-assisted contributions are welcome. You remain responsible for what you submit: specify it, direct it and review it yourself, and say in the pull request that an assistant was used.
