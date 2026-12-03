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

work=$(mktemp -d "$state/run.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
checkout=$root
if [[ "$mode" != --dry-run ]]; then
  git clone -q --branch main --reference-if-able "$root" "git@github.com:$repo.git" "$work/checkout"
  checkout=$work/checkout
fi
cd "$checkout"
PYTHONPATH="$checkout/src" "$python" scripts/schema_watch/observe.py "$baseline" "$work/observation.json" --previous "$state/previous.json"
node web/scripts/live-schema-watch.mjs "$work/observation.json" "$work/events.json" "$state/previous.json"

if [[ "$mode" == --dry-run ]]; then
  cp "$work/events.json" "$state/dry-run-events.json"
  exit 0
fi
if [[ $(node -p "require(process.argv[1]).length" "$work/events.json") == 0 ]]; then
  mv -f "$work/observation.json" "$state/previous.json"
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
