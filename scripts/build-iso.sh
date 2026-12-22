#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-aarch64}"
VERSION="${2:-0.1.0}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_HOST="${VM_HOST:-cineos@192.168.64.4}"
VM_DIR="${VM_DIR:-~/CineOS}"
ISO_NAME="RADIANTOS-${VERSION}-${ARCH}.iso"
KS_REL="os/base/radiantos-live-${ARCH}.ks"

run_lmc() {
  local base="$1"
  local ks="$base/$KS_REL"
  local out_dir="$base/out"
  local work_dir="$out_dir/lmc-$ARCH"
  local ks_rendered="$out_dir/radiantos-rendered-$ARCH.ks"

  if [[ ! -f "$ks" ]]; then
    echo "ERROR: Kickstart not found: $ks" >&2
    exit 1
  fi

  mkdir -p "$out_dir"
  rm -rf "$work_dir"
  sed "s|@LOCAL_REPO@|file://$base/repo/$ARCH|g" "$ks" > "$ks_rendered"

  ksvalidator "$ks_rendered"

  local lmc_cmd=(
    livemedia-creator
    --ks "$ks_rendered"
    --no-virt
    --resultdir "$work_dir"
    --project "RADIANTOS"
    --make-iso
    --volid "RADIANTOS-45-${ARCH}"
    --iso-only
    --iso-name "$ISO_NAME"
    --releasever 45
  )

  if [[ "$EUID" -eq 0 ]]; then
    "${lmc_cmd[@]}"
  else
    sudo "${lmc_cmd[@]}"
  fi

  mv -f "$work_dir/$ISO_NAME" "$out_dir/$ISO_NAME"
  (cd "$out_dir" && sha256sum "$ISO_NAME" > SHA256SUMS)
  echo "ISO ready: $out_dir/$ISO_NAME"
}

if [[ -f /etc/fedora-release ]] && command -v livemedia-creator >/dev/null 2>&1; then
  HOST_ARCH="$(uname -m)"
  if [[ "$HOST_ARCH" != "$ARCH" ]]; then
    echo "ERROR: Native livemedia-creator requires $ARCH host (current host: $HOST_ARCH)." >&2
    echo "See docs/BUILD_ENV.md or run via GitHub Actions arm64 runner." >&2
    exit 1
  fi
  run_lmc "$ROOT_DIR"
else
  VM_ARCH="$(ssh "$VM_HOST" "uname -m")"
  if [[ "$VM_ARCH" != "$ARCH" ]]; then
    echo "ERROR: Build VM $VM_HOST is $VM_ARCH, cannot run native livemedia-creator for $ARCH." >&2
    echo "See docs/BUILD_ENV.md for setting up a Fedora $ARCH VM or arm64 CI runner." >&2
    exit 1
  fi
  rsync -avz --exclude 'vm/' --exclude '*.iso' --exclude 'out/' --exclude 'repo/' --exclude 'artcraft/src/' --exclude '.git/' \
    "$ROOT_DIR/" "$VM_HOST:$VM_DIR/"
  ssh -tt "$VM_HOST" "sudo bash -lc '
    set -euo pipefail
    BASE=/home/cineos/CineOS
    mkdir -p \$BASE/out
    rm -rf \$BASE/out/lmc-$ARCH
    sed \"s|@LOCAL_REPO@|file://\$BASE/repo/$ARCH|g\" \$BASE/$KS_REL > \$BASE/out/radiantos-rendered-$ARCH.ks
    ksvalidator \$BASE/out/radiantos-rendered-$ARCH.ks
    livemedia-creator \
      --ks \$BASE/out/radiantos-rendered-$ARCH.ks \
      --no-virt \
      --resultdir \$BASE/out/lmc-$ARCH \
      --project RADIANTOS \
      --make-iso \
      --volid RADIANTOS-45-$ARCH \
      --iso-only \
      --iso-name $ISO_NAME \
      --releasever 45
    mv -f \$BASE/out/lmc-$ARCH/$ISO_NAME \$BASE/out/$ISO_NAME
    (cd \$BASE/out && sha256sum $ISO_NAME > SHA256SUMS)
  '"
  mkdir -p "$ROOT_DIR/out"
  rsync -avz "$VM_HOST:$VM_DIR/out/$ISO_NAME" "$VM_HOST:$VM_DIR/out/SHA256SUMS" "$ROOT_DIR/out/"
fi
