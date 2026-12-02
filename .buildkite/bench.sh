#!/usr/bin/env bash
set -euo pipefail
. .buildkite/python.sh

RUNNER_TEMP=$(mktemp -d)
export RUNNER_TEMP
trap 'rm -rf -- "$RUNNER_TEMP"' EXIT
cache_dir=.bench-work/cache-bench

# Match the Actions benchmark: time a fresh save, remove the source, then time restore.
if python3 bench/cache.py generate "$cache_dir" &&
   buildkite-agent cache save --name benchmark --cache-fail-on-error &&
   python3 bench/cache.py saved "$cache_dir" &&
   buildkite-agent cache restore --name benchmark --cache-fail-on-error; then
  hit=false
  if [[ -d "$cache_dir" ]]; then
    hit=true
  fi
  python3 bench/cache.py restored "$cache_dir" "$hit" || echo "Could not record cache benchmark result"
else
  echo "Buildkite Cache benchmark did not finish"
fi
rm -rf -- "$cache_dir"

python3 bench/run.py --output result.json --workdir "$PWD/.bench-work" --cache-result "$RUNNER_TEMP/cache.json"
