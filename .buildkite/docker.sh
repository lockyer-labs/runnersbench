#!/usr/bin/env bash
set -euo pipefail
. .buildkite/python.sh

# Without remote Docker builders (an Enterprise feature), Buildkite keeps the agent's Docker layers on a
# cache volume for each repository, so the builds pass no cache flags.
export RUNNER_TEMP=$PWD/docker-out DOCKER_CACHE=buildkite
mkdir -p "$RUNNER_TEMP"
case "$1" in
  cold)
    python3 bench/docker.py cold buildkite
    ;;
  cached)
    buildkite-agent artifact download docker-out/docker-cold.json . || echo "No result from the cold build"
    python3 bench/docker.py cached buildkite "$RUNNER_TEMP/docker-cold.json"
    ;;
esac
