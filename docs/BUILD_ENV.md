# Build and Test Environment

## Environment Detection Result (M0)

1. **Host Machine**: Apple Silicon Mac (M4, `arm64`, macOS Darwin 27.0.0, 10 cores, 16 GB RAM, ~97 GB free disk).
   - Homebrew (`/opt/homebrew/bin/brew`) and `git` are installed.
   - `podman`, `docker`, `qemu-system-aarch64`, and `limactl` are **not** installed on the macOS host.
2. **Available Linux VM**: `vm/CINE_OS.utm` (`13CDF9EE-1914-4C73-92A7-B5FB0CB6A250`) — **Fedora Linux 45 (`x86_64`)** running under UTM QEMU TCG emulation, reachable via SSH (`cineos@192.168.64.4`).
   - `lorax` (`45.4-1.fc45`), `lorax-lmc-novirt`, `pykickstart` (`3.77-1.fc45`), `podman`, `dnf5`, `git`, `python3` are installed in the VM.
3. **Architecture Gap (Important)**:
   - The primary target for RADIANTOS is **`aarch64`** (to run with UTM "Virtualize" / Apple HVF on Apple Silicon).
   - Currently, **no `aarch64` Fedora VM, no `podman` machine, no `qemu-system-aarch64` on macOS, and no GitHub Actions `arm64` runner** is provisioned yet.
   - We can immediately build and test **`x86_64`** RPMs and ISOs inside the existing `x86_64` Fedora 45 VM, and we can build `noarch` RPMs identically for both architectures.
   - To natively build & boot **`aarch64`** ISOs (and test QEMU `aarch64` with HVF on Apple Silicon), we need either:
     - **(Option A — Recommended)**: Create a Fedora 45 `aarch64` VM in UTM (Virtualize, 4+ vCPU, 8 GB RAM, 64 GB disk) or install `lima` + `qemu` via `brew install lima qemu` on macOS, **OR**
     - **(Option B)**: Configure `.github/workflows/build-iso.yml` on GitHub Actions `ubuntu-24.04-arm` / self-hosted Fedora `aarch64` runner (using privileged Fedora container with `lorax`), **OR**
     - **(Option C)**: Build `aarch64` Kickstart/RPMs cross-arch / via `mock` (`fedora-45-aarch64` with `qemu-user-static` in the `x86_64` VM — slow under double emulation, but possible for RPMs; ISO boot testing still needs `qemu-system-aarch64` or UTM `aarch64`).

## Setup Steps for Native `aarch64` Build & Boot Testing on Apple Silicon

### Option A1: UTM Fedora `aarch64` VM (Fastest native Virtualize)
1. Download `Fedora-KDE-Desktop-Live-aarch64-45-*.iso` (or Fedora Everything/Server `aarch64` 45 ISO).
2. In UTM: **Create a New Virtual Machine → Virtualize → Linux** (4+ cores, 8192 MB RAM, 64 GB disk, Shared Network).
3. Install Fedora 45 `aarch64`, then enable SSH:
   ```bash
   sudo systemctl enable --now sshd
   sudo firewall-cmd --permanent --add-service=ssh && sudo firewall-cmd --reload
   ```

### Option A2: Local QEMU + `edk2` on macOS (for `scripts/test/` harness)
```zsh
brew install qemu
```
This provides `qemu-system-aarch64` (with `-accel hvf`) and `edk2-aarch64-code.fd` for automated QMP/VNC boot & install testing in `make test-boot` / `make test-install`.
