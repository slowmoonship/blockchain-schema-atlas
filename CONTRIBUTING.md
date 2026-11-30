# Contributing

Issues and pull requests are welcome for corrections that can be checked against a public dataset identifier.

## What belongs here

- A dataset identifier, the chain it describes, and a public source URL.
- A schema change observed on a named collection date.
- A bug in normalization, fingerprinting, clustering, or a broken internal link.

## What does not belong here

- Google Cloud credentials, access tokens, service-account files, or screen recordings of a private console.
- Private project IDs. Public dataset project IDs are already part of the catalog.
- Requests to add row-level transaction history. This repository stores metadata.

## Checks

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
python -m atlas.public_stats
```

Live recollection calls the BigQuery metadata API with your own Application Default Credentials. The published snapshot can be read and checked without credentials.

## Licenses

Code contributions are accepted under the MIT License. Original writing and diagrams are accepted under CC BY 4.0. Do not add third-party text under a claim that SlowMoonShip owns it. See `LICENSE` and `DATA_SOURCES.md`.
