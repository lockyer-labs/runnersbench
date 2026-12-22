#!/usr/bin/env bash
# Each fresh VM has its own registry gateway, including on the cached job.
set -eu
gateway=$(ip -4 route show default | awk 'NR == 1 { print $3 }')
test -n "$gateway"
cat > "$RUNNER_TEMP/heaven.toml" <<EOF
[registry."docker.io"]
  mirrors = ["$gateway:8181/heaven-public"]
[registry."$gateway:8181"]
  http = true
EOF
echo "HEAVEN_CACHE_REGISTRY=$gateway:8181" >> "$GITHUB_ENV"
