#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python_bin="$repo_root/.venv/bin/python"
log_file="$(mktemp)"

cd "$repo_root/apps/backend"
"$python_bin" manage.py runserver 127.0.0.1:8000 >"$log_file" 2>&1 &
server_pid=$!
cleanup() {
  kill "$server_pid" 2>/dev/null || true
  wait "$server_pid" 2>/dev/null || true
  rm -f "$log_file"
}
trap cleanup EXIT

curl --retry 30 --retry-delay 1 --retry-connrefused --fail --silent \
  http://127.0.0.1:8000/api/v1/health/live/ >/dev/null
bash "$repo_root/scripts/security_smoke.sh" http://127.0.0.1:8000
