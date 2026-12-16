#!/bin/bash
set -eo pipefail
base="$(cd "$(dirname "$0")" && pwd)"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
app="${APPLIO_DIR:-$base/../Applio}"
if [[ ! -x "$app/.venv/bin/python" && $# -eq 0 ]]; then
 app="$(osascript -e 'POSIX path of (choose folder with prompt "core.py のある Applio フォルダを選択")')"
fi
[[ -x "$app/.venv/bin/python" ]] || { echo "Applio の .venv が必要です。README.md を確認してください。"; exit 1; }
if [[ $# -eq 0 ]]; then
 input="$(osascript -e 'POSIX path of (choose file with prompt "ボーカル単体の音源を選択")')"
 set -- "$input"
fi
exec "$app/.venv/bin/python" -B "$base/tool/convert.py" "$@"
