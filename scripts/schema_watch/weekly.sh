#!/usr/bin/env bash
set -euo pipefail

if (( $# < 2 || $# > 3 )); then
  echo "Usage: weekly.sh STATE_DIR PYTHON [--dry-run]" >&2
  exit 2
fi
state=$1
python=$2
mode=${3:-}
[[ -z "$mode" || "$mode" == --dry-run ]]
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
repo=slowmoonship/blockchain-schema-atlas
baseline=data/snapshots/2026-11-26-review
umask 077
mkdir -p "$state"
state=$(cd -- "$state" && pwd)
exec 9>"$state/lock"
flock -n 9 || exit 0

if [[ -f "$state/pending-pr" && "$mode" != --dry-run ]]; then
  pending=$(cat "$state/pending-pr")
  if [[ ! "$pending" =~ ^[0-9]+$ ]]; then
    echo "Invalid pending pull request" >&2
    exit 1
  fi
  case $(gh pr view "$pending" --repo "$repo" --json state --jq .state) in
    OPEN) echo "Awaiting review of PR $pending"; exit 0 ;;
    MERGED) mv -f "$state/pending-observation.json" "$state/previous.json" ;;
    CLOSED) rm -f "$state/pending-observation.json" ;;
  esac
  rm -f "$state/pending-pr"
fi
if [[ -f "$state/pending-scope-pr" && "$mode" != --dry-run ]]; then
  pending=$(cat "$state/pending-scope-pr")
  if [[ ! "$pending" =~ ^[0-9]+$ ]]; then
    echo "Invalid pending scope pull request" >&2
    exit 1
  fi
  case $(gh pr view "$pending" --repo "$repo" --json state --jq .state) in
    OPEN) echo "Awaiting review of PR $pending"; exit 0 ;;
    MERGED) mv -f "$state/pending-fingerprint.txt" "$state/fingerprint.txt" ;;
    CLOSED) rm -f "$state/pending-fingerprint.txt" ;;
  esac
  rm -f "$state/pending-scope-pr"
fi

record() {
  mkdir -p "$state/runs"
  "$python" - "$state/runs/$(date -u +%Y%m%dT%H%M%SZ).json" "$1" <<'PY'
import json, sys
from datetime import datetime, timezone
path, status = sys.argv[1], sys.argv[2]
with open(path, "w", encoding="utf-8") as handle:
    json.dump({"recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "status": status, "query_jobs": 0}, handle, indent=2)
    handle.write("\n")
PY
}

work=$(mktemp -d "$state/run.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
checkout=$root
if [[ "$mode" != --dry-run ]]; then
  git clone -q --branch main --reference-if-able "$root" "git@github.com:$repo.git" "$work/checkout"
  checkout=$work/checkout
fi
cd "$checkout"
if [[ -f scripts/schema_watch/collect.py && -f scripts/schema_watch/scope.json && -f scripts/schema_watch/fingerprint.py ]]; then
  mkdir -p "$work/batches"
  for batch in batch1 batch2 batch3; do
    if ! PYTHONPATH="$checkout/src" "$python" scripts/schema_watch/collect.py --scope scripts/schema_watch/scope.json --batch "$batch" --output "$work/batches/$batch.json"; then
      record "collection_failure"
      exit 1
    fi
  done
  if ! "$python" scripts/schema_watch/fingerprint.py write "$work/fingerprint.txt" "$work/batches"/batch1.json "$work/batches"/batch2.json "$work/batches"/batch3.json; then
    record "collection_failure"
    exit 1
  fi
  if [[ ! -f "$state/fingerprint.txt" ]]; then
    mv -f "$work/fingerprint.txt" "$state/fingerprint.txt"
    record "baseline_recorded"
    exit 0
  fi
  set +e
  "$python" scripts/schema_watch/fingerprint.py compare "$state/fingerprint.txt" "$work/fingerprint.txt" "$work/diff.json"
  diff_status=$?
  set -e
  if [[ "$diff_status" -eq 0 ]]; then
    mv -f "$work/fingerprint.txt" "$state/fingerprint.txt"
    record "zero_change"
    exit 0
  fi
  if [[ "$diff_status" -ne 3 ]]; then
    record "collection_failure"
    exit 1
  fi
  if [[ "$mode" == --dry-run ]]; then
    cp "$work/diff.json" "$state/dry-run-diff.json"
    record "dry_run"
    exit 0
  fi
  stamp=$(date -u +%Y-%m-%dT%H%M%SZ)
  branch="schema-watch/$stamp"
  diff_file="data/schema_watch/$stamp-diff.json"
  cp "$work/diff.json" "$diff_file"
  git switch -q -c "$branch"
  git add -- "$diff_file"
  git -c user.name='Schema Watch' -c user.email='schema-watch@users.noreply.github.com' commit -m "Record observed BigQuery metadata differences"
  git push origin "$branch"
  url=$(gh pr create --repo "$repo" --base main --head "$branch" --title "Schema Watch observations $stamp" --body "Metadata-only fingerprint comparison for the reviewed dataset scope. An incomplete listing does not confirm deletions. Verify publication in CI before merging.")
  [[ "$url" =~ /pull/([0-9]+)$ ]]
  mv -f "$work/fingerprint.txt" "$state/pending-fingerprint.txt"
  printf '%s\n' "${BASH_REMATCH[1]}" >"$state/pending-scope-pr"
  printf '%s\n' "$url"
  record "changes_pending_review"
  exit 0
fi
PYTHONPATH="$checkout/src" "$python" scripts/schema_watch/observe.py "$baseline" "$work/observation.json" --previous "$state/previous.json"
node web/scripts/live-schema-watch.mjs "$work/observation.json" "$work/events.json" "$state/previous.json"

if [[ "$mode" == --dry-run ]]; then
  cp "$work/events.json" "$state/dry-run-events.json"
  record "dry_run"
  exit 0
fi
if [[ $(node -p "require(process.argv[1]).length" "$work/events.json") == 0 ]]; then
  mv -f "$work/observation.json" "$state/previous.json"
  record "zero_change"
  exit 0
fi

stamp=$(date -u +%Y-%m-%dT%H%M%SZ)
branch="schema-watch/$stamp"
event="data/schema_watch/$stamp-events.json"
cp "$work/events.json" "$event"
node --input-type=module - "$event" <<'JS'
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {reviewedEvents} from './web/scripts/events.mjs';
const event=process.argv[2];
const file='web/scripts/reviewed-assets.json';
const data=fs.readFileSync(event);
reviewedEvents(JSON.parse(data));
const assets=JSON.parse(fs.readFileSync(file,'utf8'));
assets[event]=createHash('sha256').update(data).digest('hex');
fs.writeFileSync(file,JSON.stringify(assets,null,2)+'\n');
JS
git switch -q -c "$branch"
git add -- "$event" web/scripts/reviewed-assets.json
git -c user.name='Schema Watch' -c user.email='schema-watch@users.noreply.github.com' commit -m "Record observed BigQuery metadata differences"
git push origin "$branch"
url=$(gh pr create --repo "$repo" --base main --head "$branch" --title "Schema Watch observations $stamp" --body "Metadata-only comparison for the approved Ethereum namespace. Each observation has an API evidence link. Verify publication in CI before merging.")
[[ "$url" =~ /pull/([0-9]+)$ ]]
mv -f "$work/observation.json" "$state/pending-observation.json"
printf '%s\n' "${BASH_REMATCH[1]}" >"$state/pending-pr"
printf '%s\n' "$url"
record "changes_pending_review"
