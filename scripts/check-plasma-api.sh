#!/usr/bin/env bash
set -euo pipefail
# Verify Plasma private QML adapter imports exist (ADR-001 / ADR-003).
# Fails loudly if a Plasma upgrade removes/renames private modules.

ADAPTER="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/desktop/plasma-adapter/RadiantPlasmaAdapter.qml"
if [[ ! -f "$ADAPTER" ]]; then
  echo "ERROR: Missing adapter: $ADAPTER" >&2
  exit 1
fi

echo "Checking Plasma adapter: $ADAPTER"
grep -n "import org.kde.plasma.private" "$ADAPTER" || {
  echo "INFO: No private Plasma imports detected."
  exit 0
}

if command -v qmlimportscanner >/dev/null 2>&1 || [[ -d /usr/lib64/qt6/qml/org/kde/plasma/private/taskmanager ]]; then
  if [[ -d /usr/lib64/qt6/qml/org/kde/plasma/private/taskmanager ]]; then
    echo "PASS: org.kde.plasma.private.taskmanager QML module present."
  else
    echo "FAIL: org.kde.plasma.private.taskmanager missing on this Fedora/Plasma version!" >&2
    exit 1
  fi
else
  echo "SKIP: Not running on a Plasma 6 Linux host; syntax/structure check only."
fi
