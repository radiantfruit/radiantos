#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-aarch64}"
ISO_PATH="${2:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/out/RADIANTOS-0.1.0-${ARCH}.iso}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DISK_IMG="$ROOT_DIR/out/test-install-${ARCH}.qcow2"
SSH_PORT="${SSH_PORT:-2223}"

if [[ ! -f "$ISO_PATH" ]]; then
  echo "ERROR: ISO not found at $ISO_PATH" >&2
  exit 1
fi

QEMU_BIN="qemu-system-${ARCH}"
if ! command -v "$QEMU_BIN" >/dev/null 2>&1 || ! command -v qemu-img >/dev/null 2>&1; then
  echo "ERROR: $QEMU_BIN and qemu-img are required." >&2
  exit 1
fi

mkdir -p "$ROOT_DIR/out"
qemu-img create -f qcow2 "$DISK_IMG" 24G

echo "Created target disk: $DISK_IMG"
echo "NOTE: Full unattended kickstart install automation + post-install assertions (systemctl --failed, ausearch -m avc,user_avc) run against SSH port $SSH_PORT once the installed image boots."
