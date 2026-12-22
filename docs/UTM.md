# Running RADIANTOS in UTM on Apple Silicon Mac

## Recommended VM Configuration (QEMU Backend — 3D Accelerated)

1. Open **UTM** on your Apple Silicon Mac and click **Create a New Virtual Machine**.
2. Choose **Virtualize** → **Linux**.
3. **Boot ISO Image**: Browse and select `out/RADIANTOS-<version>-aarch64.iso`.
4. **Hardware**:
   - **Memory**: `8192 MB` (8 GB or more recommended; minimum 4 GB)
   - **CPU Cores**: `4` or more
   - **UEFI Boot**: Enabled (default for Linux Virtualize)
5. **Storage**: `64 GB` (or larger) VirtIO disk.
6. **Display**:
   - Set **Emulated Display Card** to `virtio-gpu-gl-pci` (enables VirGL hardware 3D acceleration for KDE Plasma 6 KWin effects and Blender/Kdenlive).
   - Enable **Retina Mode** only if using 200% scaling; otherwise leave unchecked and configure Wayland fractional scaling (`125%`/`150%`) inside **System Settings → Display & Monitor**.
7. **Network & Sound**:
   - Network: **Shared Network** (no port forward needed; macOS reaches guest directly on `192.168.64.x`).
   - Sound: Enabled.
8. **Guest Integration**:
   - RADIANTOS pre-installs `spice-vdagent` and `qemu-guest-agent` for clipboard sharing, dynamic resolution, and `utmctl` automation.

## Alternative: Apple Virtualization Backend

- If you choose **Apple Virtualization** (without QEMU/VirGL), 3D GPU acceleration is unavailable and Plasma falls back to software rendering (`llvmpipe`).
- RADIANTOS's `radiant-fxd` service automatically detects `llvmpipe` and selects the **Lite** effects profile so the desktop stays responsive.

## Post-Install Steps & Known Pitfalls

- **Eject the ISO**: After the Fedora/Anaconda installer completes and powers off/reboots, open UTM VM **CD/DVD** dropdown and select **Clear** (Eject) so the VM boots from the installed Btrfs virtual disk instead of the live ISO.
- **x86_64 ISOs on Apple Silicon**: `RADIANTOS-<version>-x86_64.iso` requires UTM **Emulate** (`x86_64`), not **Virtualize**, and runs significantly slower under QEMU TCG. Always prefer `aarch64` on Apple Silicon Macs.
