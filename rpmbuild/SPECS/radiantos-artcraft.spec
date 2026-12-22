Name:           radiantos-artcraft
Version:        0.2.0
Release:        1%{?dist}
Summary:        RADIANTOS pre-installed Creative Suite (Cadence, Ember, Lamina, Helios, Filigree, Animato, Sonora, Lettera, Rondo)
License:        MIT OR Apache-2.0
BuildArch:      %{_arch}

# Built offline-ready into the OS image from pre-compiled binaries + Lettera fonts.
# Source tarball is produced by artcraft/integration/package-artcraft.sh on a build host with Rust/Cargo.
Source0:        radiantos-artcraft-%{_arch}.tar.gz

%description
Bundles pre-compiled native binaries, Lettera font collection (82 fonts),
desktop launchers (with RADIANTOS display names), and architecture manifests for:
Cadence (filmcraft), Ember (effectcraft), Lamina (photocraft), Helios (lightcraft),
Filigree (vectorcraft), Animato (anicraft), Sonora (soundcraft), Lettera (craft-fonts),
and Rondo (loopcraft). Zero post-install importing or internet access required.

%prep
%autosetup -c -n %{name}-%{version}

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/fonts/radiantos-lettera
mkdir -p %{buildroot}%{_datadir}/radiantos/artcraft/manifests

install -m 0755 bin/* %{buildroot}%{_bindir}/
install -m 0644 launchers/*.desktop %{buildroot}%{_datadir}/applications/
install -m 0644 manifests/*.yaml %{buildroot}%{_datadir}/radiantos/artcraft/manifests/
install -m 0644 fonts/* %{buildroot}%{_datadir}/fonts/radiantos-lettera/

%files
%{_bindir}/*
%{_datadir}/applications/radiantos-*.desktop
%{_datadir}/fonts/radiantos-lettera/*
%{_datadir}/radiantos/artcraft/manifests/*.yaml
