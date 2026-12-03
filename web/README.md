# Blockchain Schema Atlas Web v0.1.0

The site uses React, TypeScript and Vite with a static directory for every public route in English and Chinese. The target base path is `/blockchain-schema-atlas/`. Research versions and tags follow their own release schedule.

From this directory with Node 22:

```sh
npm ci
npm run typecheck
npm run lint
npm test
npm run build
npm run verify
npx playwright install chromium
npm run browser
```

Browser tests serve the built artifact at the project subpath with a real 404 status. Set `ATLAS_URL=https://slowmoonship.github.io/blockchain-schema-atlas/` to run the same checks against Pages. Screenshots are in the Playwright results directory. For a local preview use `npm run preview`.

## Public asset updates

The generator consumes known source paths from the public v0.3.0 tree and files explicitly registered in `scripts/reviewed-assets.json`. Register approved paths and their SHA-256 digests when publishing a new source or updating a baseline file. Update `scripts/releases.json` with each reviewed research release and its published report. The generator checks the snapshot manifests, contract and evidence counts, and all data and application routes. Use the public modeling contracts and validation matrix for reviewed additions to the model directory. The final check scans the artifact and enforces size and link constraints.

English and Chinese routes translate the application interface. The public research archive preserves the original text, original diagrams, and publication attribution. Translations, where provided, can be read alongside the original article.

## Schema Watch

The workflow runs on demand against two reviewed snapshot directories under `data/snapshots`. The workflow defaults to comparing the current public snapshot with itself. Review the resulting artifact before publishing it. Approve the reviewed comparison in `scripts/reviewed-assets.json` and set `reviewedComparison` in `scripts/history.json` to surface it on the site.

An optional reviewed JSON file maps dataset or table identifiers to one of `confirmed_deleted`, `currently_inaccessible`, `permission_change`, `collection_failure`, or `unconfirmed`. Confirmed deletion requires explicit evidence for the table. An unavailable or absent snapshot entry alone never proves deletion. The weekly health check runs public snapshot integrity checks and local DuckDB fixture replay. Online BigQuery metadata acquisition requires separate authentication and cost review.
