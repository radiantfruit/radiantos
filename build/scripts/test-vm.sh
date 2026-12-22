#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-x86_64}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ISO_PATH="${2:-$ROOT_DIR/build/iso/$ARCH/CINEOS-1.0-Phase1-${ARCH}.iso}"

if [[ ! -f "$ISO_PATH" ]]; then
  echo "ISO not found: $ISO_PATH" >&2
  exit 1
fi

if [[ "$ARCH" == "x86_64" ]]; then
  if ! command -v qemu-system-x86_64 >/dev/null 2>&1; then
    echo "ERROR: qemu-system-x86_64 not found." >&2
    exit 1
  fi
  qemu-system-x86_64 \
    -m 4096 \
    -smp 4 \
    -cdrom "$ISO_PATH" \
    -boot d \
    -vga virtio \
    -display default,show-cursor=on
elif [[ "$ARCH" == "aarch64" ]]; then
  if ! command -v qemu-system-aarch64 >/dev/null 2>&1; then
    echo "ERROR: qemu-system-aarch64 not found." >&2
    exit 1
  fi
  qemu-system-aarch64 \
    -M virt \
    -cpu cortex-a72 \
    -m 4096 \
    -smp 4 \
    -cdrom "$ISO_PATH" \
    -device virtio-gpu-pci \
    -display default,show-cursor=on
else
  echo "Usage: $0 [x86_64|aarch64] [iso_path]" >&2
  exit 1
fi
