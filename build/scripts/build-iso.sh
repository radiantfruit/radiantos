#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-x86_64}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
KS_FILE="$ROOT_DIR/os/base/cineos-live-${ARCH}.ks"
OUT_DIR="$ROOT_DIR/build/iso"

if [[ "$ARCH" != "x86_64" && "$ARCH" != "aarch64" ]]; then
  echo "Usage: $0 [x86_64|aarch64]" >&2
  exit 1
fi

if [[ ! -f "$KS_FILE" ]]; then
  echo "Kickstart file not found: $KS_FILE" >&2
  exit 1
fi

if ! command -v livemedia-creator >/dev/null 2>&1; then
  echo "ERROR: livemedia-creator is not installed on this host." >&2
  echo "Run this script on a Fedora Linux host (with lorax/livemedia-creator installed)" >&2
  echo "or inside a privileged Fedora container." >&2
  exit 1
fi

mkdir -p "$OUT_DIR"
rm -rf "$OUT_DIR/$ARCH"

LMC_CMD=(livemedia-creator
  --ks "$KS_FILE"
  --no-virt
  --resultdir "$OUT_DIR/$ARCH"
  --project "CINEOS"
  --make-iso
  --volid "CINEOS-45-$ARCH"
  --iso-only
  --iso-name "CINEOS-1.0-Phase1-${ARCH}.iso"
  --releasever 45
)

echo "Building CINEOS Phase 1 ISO for $ARCH..."
if [[ "$EUID" -eq 0 ]]; then
  "${LMC_CMD[@]}"
else
  sudo "${LMC_CMD[@]}"
fi

echo "Build complete: $OUT_DIR/$ARCH/CINEOS-1.0-Phase1-${ARCH}.iso"
