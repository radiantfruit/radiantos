# RADIANTOS M1 Live ISO Kickstart (aarch64 / Apple Silicon UEFI)
# Base: Fedora Linux 45 (KDE Plasma 6 Wayland)

lang en_US.UTF-8
keyboard us
timezone UTC --utc
authselect --useshadow --passalgo=sha512
selinux --enforcing
firewall --enabled --service=mdns,ssh
services --enabled=NetworkManager,qemu-guest-agent,spice-vdagentd,firewalld
network --bootproto=dhcp --device=link --activate
rootpw --lock
user --name=radiant --groups=wheel,video,audio --plaintext --password=radiant

# Partitioning for Live image (Btrfs root for installed systems handled by Anaconda; ext4 for live squashfs rootfs)
zerombr
clearpart --all --initlabel
part / --size=16384 --fstype=ext4
bootloader --location=none

# Fedora 45 + Local RADIANTOS RPM Repo
url --mirrorlist=https://mirrors.fedoraproject.org/mirrorlist?repo=fedora-45&arch=aarch64
repo --name=updates --mirrorlist=https://mirrors.fedoraproject.org/mirrorlist?repo=updates-released-f45&arch=aarch64
repo --name=radiantos-local --baseurl=@LOCAL_REPO@ --cost=10

%packages
@core
@kde-desktop
@multimedia
kernel
dracut-live
livesys-scripts
anaconda-live
grub2-efi-aa64
grub2-efi-aa64-cdboot
shim-aa64
efibootmgr
radiantos-release
radiantos-logos
radiantos-theme
radiantos-artcraft
radiantos-desktop
radiantos-creative
radiantfruit-studio
-fedora-logos
-fedora-release
-fedora-release-common
-fedora-release-kde
-fedora-release-kde-desktop
-fedora-flathub-remote
-fedora-workstation-repositories
-generic-logos
-generic-release
%end

%post --erroronfail
systemctl set-default graphical.target
systemctl --global enable radiantfruitd.service || true
mkdir -p /etc/xdg
cat << 'EOF' > /etc/xdg/kdeglobals
[KDE]
widgetStyle=kvantum-dark

[General]
ColorScheme=RadiantGlassDark

[Icons]
Theme=Radiant
EOF
%end
