# Online BigQuery metadata pilot

The collector reads BigQuery REST metadata for Ethereum datasets in the `bigquery-public-data.blockchain_analytics_ethereum_*` namespace. It uses only dataset list/get and table list/get. Its reduced observation includes identifiers, schema paths, data types, modes, partitioning and clustering. It excludes dataset ACL bodies, descriptions, view SQL, row data, cost projects and credentials. New names are first observations by the collector. Missing objects and access failures do not establish deletion.

GitHub Pages uses OIDC for its Pages deployment. The Google Cloud authentication path would need an existing WIF provider, a short-lived principal bound to this repository and workflow, and read access limited to dataset and table metadata. No configured Google federation was visible in the repository or Pages environment. [Google Cloud authentication action](https://github.com/google-github-actions/auth) · [BigQuery metadata permissions](https://docs.cloud.google.com/bigquery/docs/tables#get_information_about_tables)

The Ubuntu path uses existing application default credentials and the public project as the metadata resource target. The collector does not execute SQL or create BigQuery jobs. The historical DEX Sandbox is separate from this REST path. The server writes private state outside the checkout. Weekly runs write nothing to GitHub when evidence has not changed. Changes produce a compact, hash-approved event file and a pull request. The publication review remains in the pull request and GitHub Actions deploys the reviewed commit after merge. Further runs wait while the change PR is open. Google credentials stay on the server.

The host schedule is Tuesday at 09:37 Asia/Shanghai. In the first full server run, the current catalog matched the baseline and no GitHub commit was created. If a future run finds a change, the resulting PR is reviewed before deployment.

The [controlled observation](../../data/schema_watch/pilot-2026-12-03.json) records the first metadata-only result. [The offline workflow](../../.github/workflows/schema-watch.yml) remains available to compare audited snapshots independently of Google authentication.

Run the same server path without GitHub writes using an external state directory:

```sh
bash scripts/schema_watch/weekly.sh /tmp/atlas-schema-watch-check /path/to/python --dry-run
```
