#!/usr/bin/env bash
set -euo pipefail
# Sync and optionally build the 9 default RADIANTOS creative suite repositories
# Usage: ./artcraft/integration/import-suite.sh [--build]

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SRC_DIR="$ROOT_DIR/artcraft/src"
DO_BUILD="${1:-}"

REPOS=(
  "cadence|https://github.com/storytold/filmcraft.git|202fd7dbe1f40cdc6bba9f208e689f46ffd58259|filmcraft"
  "ember|https://github.com/storytold/effectcraft.git|8ed5132ff2c43371eb248f81b68306f33d8028ab|effectcraft"
  "lamina|https://github.com/storytold/photocraft.git|59ee935f3ff23ee86197309d3278fb73fdbcd849|photocraft"
  "helios|https://github.com/storytold/lightcraft.git|2a81fce4af1fc573f9882e0143958163c3d8898e|lightcraft"
  "filigree|https://github.com/storytold/vectorcraft.git|7bc3951fb6a2b918cb9c91a9943678ae03039b7b|vectorcraft"
  "animato|https://github.com/storytold/anicraft.git|08ab8e5a1a36079f50d9495d9c62e12885091be3|anicraft"
  "sonora|https://github.com/storytold/soundcraft.git|66c48a5a9a1b9cde76df40a9943ab4ef10e64085|soundcraft"
  "lettera|https://github.com/storytold/craft-fonts.git|0a3de2629c4138c3afc0edba320e4cd3748d5300|fonts"
  "rondo|https://github.com/storytold/loopcraft.git|05aad58a8444c2ebab34040d3ba48c9249339bc3|loopcraft"
)

mkdir -p "$SRC_DIR"

for entry in "${REPOS[@]}"; do
  IFS='|' read -r slug url sha bin <<< "$entry"
  dest="$SRC_DIR/$slug"
  if [[ ! -d "$dest/.git" ]]; then
    # Recover from an interrupted clone; git clone refuses a non-empty target.
    if [[ -e "$dest" ]]; then
      rm -rf "$dest"
    fi
    echo "Cloning $slug ($url)..."
    git clone --depth 1 "$url" "$dest" || exit 1
  else
    echo "Already present: $slug"
  fi
  if [[ "$DO_BUILD" == "--build" && "$bin" != "fonts" ]]; then
    echo "Building $slug ($bin)..."
    if ! command -v cargo >/dev/null 2>&1; then
      echo "ERROR: cargo not installed. Install Rust toolchain first." >&2
      exit 1
    fi
    (cd "$dest" && cargo build --release --bin "$bin")
  fi
done

echo "Done. All 9 repositories synced in $SRC_DIR."
