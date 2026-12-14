#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tests/smoke.py
bash install.sh --target "$(mktemp -d)" >/dev/null && echo "  ✅ install.sh"
