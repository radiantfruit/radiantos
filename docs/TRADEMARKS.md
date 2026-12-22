# Fedora Trademark & Remix Compliance Checklist

RADIANTOS is built as an independent **Fedora Remix** based on Fedora Linux 45. Per Fedora's Trademark Guidelines and Remix policy, Fedora branding packages must be removed and replaced before distributing any image.

## Compliance Checklist

- [x] Replace `fedora-release*` with `radiantos-release` (`Provides: system-release`, `Provides: system-release(45)`)
- [x] Replace `fedora-logos` / `fedora-logos-httpd` / `fedora-logos-ipa` with `radiantos-logos` (`Provides: system-logos`)
- [x] Exclude `generic-release` and `generic-logos` from final ISO in favor of `radiantos-release` and `radiantos-logos`
- [x] Ensure `"Based on Fedora Linux"` appears in About / `radiantos-release` notes only, never as primary OS branding
- [x] Use original `RADIANTFRUIT©` and `RADIANTOS` artwork in Plymouth, GRUB, SDDM/Plasma Login Manager, wallpapers, and icons
- [x] Verify `rpm -qa | grep -i fedora-logos` and `rpm -qa | grep -i fedora-release` return empty on built M1 ISO (verified on `x86_64` rootfs: only `radiantos-release-45-1.fc45`, `radiantos-logos-45.0.0-1.fc45`, `radiantos-desktop`, `radiantos-creative`, `radiantfruit-studio`)
