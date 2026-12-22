Name:           radiantos-desktop
Version:        0.2.0
Release:        1%{?dist}
Summary:        RADIANTOS KDE Plasma 6 Wayland desktop meta-package
License:        GPL-3.0-or-later
BuildArch:      noarch

Requires:       radiantos-release >= 45
Requires:       radiantos-logos >= 45.0.0
Requires:       plasma-desktop
Requires:       plasma-workspace
Requires:       kwin
Requires:       plasma-login-manager
Requires:       plasma-setup
Requires:       dolphin
Requires:       kate
Requires:       okular
Requires:       konsole
Requires:       pipewire
Requires:       wireplumber
Requires:       pipewire-pulseaudio
Requires:       spice-vdagent
Requires:       qemu-guest-agent
Requires:       btrfs-progs
Requires:       flatpak

%description
Meta-package installing the RADIANTOS KDE Plasma 6 Wayland workstation environment and virtual machine guest tools.

%files
