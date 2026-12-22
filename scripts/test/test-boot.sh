#!/usr/bin/env bash
set -euo pipefail

ARCH="${1:-aarch64}"
ISO_PATH="${2:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/out/RADIANTOS-0.1.0-${ARCH}.iso}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SHOT_DIR="$ROOT_DIR/docs/screenshots/M1"
QMP_SOCK="/tmp/radiantos-qmp-${ARCH}.sock"

mkdir -p "$SHOT_DIR"

if [[ ! -f "$ISO_PATH" ]]; then
  echo "ERROR: ISO not found at $ISO_PATH" >&2
  exit 1
fi

QEMU_BIN="qemu-system-${ARCH}"
if ! command -v "$QEMU_BIN" >/dev/null 2>&1; then
  echo "ERROR: $QEMU_BIN is not installed on this host." >&2
  echo "Install with 'brew install qemu' on macOS or 'sudo dnf install qemu-system-$ARCH edk2-$ARCH' on Fedora." >&2
  exit 1
fi

ACCEL="tcg"
if [[ "$(uname -s)" == "Darwin" && "$(uname -m)" == "arm64" && "$ARCH" == "aarch64" ]]; then
  ACCEL="hvf"
elif [[ "$(uname -s)" == "Linux" && "$(uname -m)" == "$ARCH" && -r /dev/kvm ]]; then
  ACCEL="kvm"
fi

GPU_DEV="virtio-gpu-pci"
if "$QEMU_BIN" -device help 2>/dev/null | grep -q "virtio-gpu-gl-pci"; then
  GPU_DEV="virtio-gpu-gl-pci"
fi

FW_ARGS=()
for p in \
  /opt/homebrew/share/qemu/edk2-${ARCH}-code.fd \
  /usr/share/edk2/${ARCH}/QEMU_EFI-pflash.raw \
  /usr/share/OVMF/OVMF_CODE.fd; do
  if [[ -f "$p" ]]; then
    FW_ARGS=(-drive "if=pflash,format=raw,readonly=on,file=$p")
    break
  fi
done

rm -f "$QMP_SOCK"

if [[ "$ARCH" == "aarch64" ]]; then
  MACHINE_ARGS=(-M virt,accel=${ACCEL} -cpu host)
  [[ "$ACCEL" == "tcg" ]] && MACHINE_ARGS=(-M virt,accel=tcg -cpu cortex-a72)
else
  MACHINE_ARGS=(-M q35,accel=${ACCEL} -cpu max)
fi

echo "Booting $ISO_PATH with $QEMU_BIN ($ACCEL, $GPU_DEV)..."
"$QEMU_BIN" \
  "${MACHINE_ARGS[@]}" \
  "${FW_ARGS[@]}" \
  -m 4096 -smp 4 \
  -cdrom "$ISO_PATH" -boot d \
  -device "$GPU_DEV" \
  -device virtio-net-pci,netdev=net0 -netdev user,id=net0 \
  -device qemu-xhci -device usb-kbd -device usb-tablet \
  -display none -vnc :0 \
  -qmp "unix:${QMP_SOCK},server,nowait" &
QEMU_PID=$!

trap 'kill "$QEMU_PID" 2>/dev/null || true; rm -f "$QMP_SOCK"' EXIT

sleep 35
python3 - "$QMP_SOCK" "$SHOT_DIR/boot-${ARCH}.ppm" << 'PY'
import json, socket, sys
sock_path, out_path = sys.argv[1], sys.argv[2]
s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.connect(sock_path)
s.recv(4096)
s.sendall(b'{"execute":"qmp_capabilities"}\n')
s.recv(4096)
s.sendall(json.dumps({"execute": "screendump", "arguments": {"filename": out_path}}).encode() + b"\n")
print(s.recv(4096).decode())
PY

echo "Captured boot screenshot: $SHOT_DIR/boot-${ARCH}.ppm"
