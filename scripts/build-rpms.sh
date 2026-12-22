#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-aarch64}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_HOST="${VM_HOST:-cineos@192.168.64.4}"
VM_DIR="${VM_DIR:-~/CineOS}"

stage_sources() {
  local base="$1"
  local src_dir="$base/rpmbuild/SOURCES"
  mkdir -p "$src_dir"

  # Stage radiantos-theme source tarball
  tar -C "$base" -czf "$src_dir/radiantos-theme-assets.tar.gz" \
    themes/generated \
    os/departments \
    os/services \
    desktop/dock/org.radiantfruit.dock \
    desktop/menu-bar/org.radiantfruit.menubar \
    desktop/control-centre/org.radiantfruit.controlcentre \
    desktop/plasma-adapter/RadiantPlasmaAdapter.qml

  # Stage radiantfruit-studio source tarball
  tar -C "$base" -czf "$src_dir/radiantfruit-studio-src.tar.gz" \
    --exclude='__pycache__' --exclude='*.pyc' \
    radiantfruit

  # Stage radiantos-artcraft tarball only if pre-compiled tarball or cargo exists
  if [[ ! -f "$src_dir/radiantos-artcraft-${ARCH}.tar.gz" ]]; then
    if command -v cargo >/dev/null 2>&1 && [[ -d "$base/artcraft/src" ]]; then
      "$base/artcraft/integration/package-artcraft.sh" "$ARCH"
    else
      echo "WARN: $src_dir/radiantos-artcraft-${ARCH}.tar.gz not present and cargo/artcraft/src unavailable; skipping radiantos-artcraft.spec."
    fi
  fi
}

build_local() {
  local topdir="$ROOT_DIR/rpmbuild"
  mkdir -p "$topdir"/{BUILD,RPMS,SOURCES,SPECS,SRPMS}
  stage_sources "$ROOT_DIR"
  for spec in "$topdir"/SPECS/*.spec; do
    local sname
    sname="$(basename "$spec")"
    if [[ "$sname" == "radiantos-artcraft.spec" && ! -f "$topdir/SOURCES/radiantos-artcraft-${ARCH}.tar.gz" ]]; then
      echo "Skipping $sname (missing pre-compiled tarball for $ARCH)."
      continue
    fi
    echo "Building RPM from $sname (target: $ARCH)..."
    rpmbuild --define "_topdir $topdir" --target "$ARCH" -ba "$spec"
  done
  mkdir -p "$ROOT_DIR/repo/$ARCH"
  find "$topdir/RPMS" -type f -name "*.rpm" -exec cp -f {} "$ROOT_DIR/repo/$ARCH/" \;
}

if [[ -f /etc/fedora-release ]] && command -v rpmbuild >/dev/null 2>&1; then
  build_local
else
  echo "Remote build via $VM_HOST..."
  rsync -avz --exclude 'vm/' --exclude '*.iso' --exclude 'out/' --exclude 'repo/' --exclude '.git/' --exclude 'artcraft/src/' \
    "$ROOT_DIR/" "$VM_HOST:$VM_DIR/"
  ssh "$VM_HOST" "bash -lc '
    set -euo pipefail
    BASE=\$HOME/CineOS
    TOP=\$BASE/rpmbuild
    mkdir -p \$TOP/{BUILD,RPMS,SOURCES,SPECS,SRPMS} \$BASE/repo/$ARCH
    if ! command -v cargo >/dev/null 2>&1; then
      echo "ERROR: cargo is required to compile the preinstalled ArtCraft suite." >&2
      exit 1
    fi
    \$BASE/artcraft/integration/package-artcraft.sh "$ARCH"
    tar -C \$BASE -czf \$TOP/SOURCES/radiantos-theme-assets.tar.gz \
      themes/generated os/departments os/services \
      desktop/dock/org.radiantfruit.dock \
      desktop/menu-bar/org.radiantfruit.menubar \
      desktop/control-centre/org.radiantfruit.controlcentre \
      desktop/plasma-adapter/RadiantPlasmaAdapter.qml
    tar -C \$BASE -czf \$TOP/SOURCES/radiantfruit-studio-src.tar.gz \
      --exclude=__pycache__ --exclude=*.pyc radiantfruit
    for spec in \$TOP/SPECS/*.spec; do
      sname=\$(basename \"\$spec\")
      if [[ \"\$sname\" == \"radiantos-artcraft.spec\" && ! -f \"\$TOP/SOURCES/radiantos-artcraft-$ARCH.tar.gz\" ]]; then
        echo \"Skipping \$sname (no pre-compiled tarball for $ARCH).\"
        continue
      fi
      echo \"Building \$sname (target: $ARCH)...\"
      rpmbuild --define \"_topdir \$TOP\" --target \"$ARCH\" -ba \"\$spec\"
    done
    find \$TOP/RPMS -type f -name \"*.rpm\" -exec cp -f {} \$BASE/repo/$ARCH/ \\;
  '"
  mkdir -p "$ROOT_DIR/repo/$ARCH"
  rsync -avz "$VM_HOST:$VM_DIR/repo/$ARCH/" "$ROOT_DIR/repo/$ARCH/"
fi
