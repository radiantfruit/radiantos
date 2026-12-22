#!/usr/bin/env bash
set -euo pipefail
# Build all 8 ArtCraft Rust binaries + collect Lettera's 82 fonts into an RPM source tarball
# so they are PRE-INSTALLED in the RADIANTOS ISO with zero post-install importing.
# Usage: ./artcraft/integration/package-artcraft.sh [aarch64|x86_64]

ARCH="${1:-$(uname -m)}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SRC_DIR="$ROOT_DIR/artcraft/src"
STAGE_DIR="$ROOT_DIR/rpmbuild/BUILD/artcraft-stage-${ARCH}"
TAR_OUT="$ROOT_DIR/rpmbuild/SOURCES/radiantos-artcraft-${ARCH}.tar.gz"

if ! command -v cargo >/dev/null 2>&1; then
  echo "ERROR: cargo not found. Install Rust toolchain (e.g. dnf install rust cargo) on the build host." >&2
  exit 1
fi

"$ROOT_DIR/artcraft/integration/import-suite.sh"

rm -rf "$STAGE_DIR"
mkdir -p "$STAGE_DIR"/{bin,launchers,manifests,fonts}

APPS=(
  "cadence|filmcraft"
  "ember|effectcraft"
  "lamina|photocraft"
  "helios|lightcraft"
  "filigree|vectorcraft"
  "animato|anicraft"
  "sonora|soundcraft"
  "rondo|loopcraft"
)

for entry in "${APPS[@]}"; do
  IFS='|' read -r slug bin <<< "$entry"
  echo "=== Compiling $slug ($bin) for $ARCH ==="
  (cd "$SRC_DIR/$slug" && CARGO_TARGET_DIR="$SRC_DIR/cadence/target" CARGO_BUILD_JOBS=2 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 cargo build --release --bin "$bin")
  cp -f "$SRC_DIR/$slug/target/release/$bin" "$STAGE_DIR/bin/$bin"
done

echo "=== Collecting Lettera fonts ==="
find "$SRC_DIR/lettera/fonts" -type f \( -name '*.ttf' -o -name '*.otf' \) -exec cp -f {} "$STAGE_DIR/fonts/" \;

cp -f "$ROOT_DIR"/artcraft/launchers/*.desktop "$STAGE_DIR/launchers/"
cp -f "$ROOT_DIR"/artcraft/manifests/*.yaml "$STAGE_DIR/manifests/"

mkdir -p "$(dirname "$TAR_OUT")"
tar -C "$STAGE_DIR" -czf "$TAR_OUT" bin launchers manifests fonts
echo "Created pre-compiled ArtCraft tarball: $TAR_OUT"
