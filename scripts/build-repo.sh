#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-aarch64}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_HOST="${VM_HOST:-cineos@192.168.64.4}"
VM_DIR="${VM_DIR:-~/CineOS}"

if [[ -f /etc/fedora-release ]] && command -v createrepo_c >/dev/null 2>&1; then
  mkdir -p "$ROOT_DIR/repo/$ARCH"
  createrepo_c "$ROOT_DIR/repo/$ARCH"
else
  ssh "$VM_HOST" "mkdir -p $VM_DIR/repo/$ARCH && createrepo_c $VM_DIR/repo/$ARCH"
  mkdir -p "$ROOT_DIR/repo/$ARCH"
  rsync -avz "$VM_HOST:$VM_DIR/repo/$ARCH/" "$ROOT_DIR/repo/$ARCH/"
fi
