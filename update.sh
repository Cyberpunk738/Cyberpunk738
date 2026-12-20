#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
python3 portrait.py
python3 generate.py
python3 contributions.py "$@"
