Name:           radiantos-theme
Version:        0.2.0
Release:        1%{?dist}
Summary:        RADIANTOS Radiant Glass design system, themes, dock, and department profiles
License:        GPL-3.0-or-later AND CC-BY-SA-4.0
BuildArch:      noarch

Source0:        radiantos-theme-assets.tar.gz

Requires:       radiantos-release >= 45
Requires:       python3

%description
Installs Radiant Glass color schemes, GTK CSS, QML RadiantTheme singleton,
the org.radiantfruit.dock Plasma 6 applet, Plasma private API adapter,
9 filmmaking department profiles, and radiant-fxd/workspaced/appdetect helpers.

%prep
%autosetup -c -n %{name}-%{version}

%install
mkdir -p %{buildroot}%{_datadir}/color-schemes
mkdir -p %{buildroot}%{_datadir}/radiantos/themes/gtk
mkdir -p %{buildroot}%{_datadir}/radiantos/themes/qml
mkdir -p %{buildroot}%{_datadir}/radiantos/themes/boot
mkdir -p %{buildroot}%{_datadir}/radiantos/themes/login
mkdir -p %{buildroot}%{_datadir}/radiantos/departments
mkdir -p %{buildroot}%{_datadir}/plasma/desktoptheme/RadiantGlass
mkdir -p %{buildroot}%{_datadir}/plasma/look-and-feel/org.radiantfruit.radiantglass
mkdir -p %{buildroot}%{_datadir}/aurorae/themes/RadiantGlass
mkdir -p %{buildroot}%{_datadir}/Kvantum/RadiantGlass
mkdir -p %{buildroot}%{_datadir}/icons/Radiant
mkdir -p %{buildroot}%{_datadir}/wallpapers
mkdir -p %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.dock
mkdir -p %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.menubar
mkdir -p %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.controlcentre
mkdir -p %{buildroot}%{_datadir}/radiantos/plasma-adapter
mkdir -p %{buildroot}%{_libexecdir}/radiantos

install -m 0644 themes/generated/color-schemes/*.colors %{buildroot}%{_datadir}/color-schemes/
install -m 0644 themes/generated/gtk/*.css %{buildroot}%{_datadir}/radiantos/themes/gtk/
install -m 0644 themes/generated/qml/*.qml %{buildroot}%{_datadir}/radiantos/themes/qml/
install -m 0644 themes/generated/boot/* %{buildroot}%{_datadir}/radiantos/themes/boot/
install -m 0644 themes/generated/login/* %{buildroot}%{_datadir}/radiantos/themes/login/
install -m 0644 os/departments/*.toml %{buildroot}%{_datadir}/radiantos/departments/
cp -a themes/generated/plasma/RadiantGlass/* %{buildroot}%{_datadir}/plasma/desktoptheme/RadiantGlass/
cp -a themes/generated/look-and-feel/org.radiantfruit.radiantglass/* %{buildroot}%{_datadir}/plasma/look-and-feel/org.radiantfruit.radiantglass/
cp -a themes/generated/aurorae/RadiantGlass/* %{buildroot}%{_datadir}/aurorae/themes/RadiantGlass/
cp -a themes/generated/kvantum/RadiantGlass/* %{buildroot}%{_datadir}/Kvantum/RadiantGlass/
cp -a themes/generated/icons/Radiant/* %{buildroot}%{_datadir}/icons/Radiant/
cp -a themes/generated/wallpapers/* %{buildroot}%{_datadir}/wallpapers/
cp -a desktop/dock/org.radiantfruit.dock/* %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.dock/
cp -a desktop/menu-bar/org.radiantfruit.menubar/* %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.menubar/
cp -a desktop/control-centre/org.radiantfruit.controlcentre/* %{buildroot}%{_datadir}/plasma/plasmoids/org.radiantfruit.controlcentre/
install -m 0644 desktop/plasma-adapter/RadiantPlasmaAdapter.qml %{buildroot}%{_datadir}/radiantos/plasma-adapter/
install -m 0755 os/services/*.py %{buildroot}%{_libexecdir}/radiantos/

%files
%{_datadir}/color-schemes/*.colors
%{_datadir}/radiantos/themes/gtk/*.css
%{_datadir}/radiantos/themes/qml/*.qml
%{_datadir}/radiantos/themes/boot/*
%{_datadir}/radiantos/themes/login/*
%{_datadir}/radiantos/departments/*.toml
%{_datadir}/plasma/desktoptheme/RadiantGlass
%{_datadir}/plasma/look-and-feel/org.radiantfruit.radiantglass
%{_datadir}/aurorae/themes/RadiantGlass
%{_datadir}/Kvantum/RadiantGlass
%{_datadir}/icons/Radiant
%{_datadir}/wallpapers/*
%{_datadir}/plasma/plasmoids/org.radiantfruit.dock
%{_datadir}/plasma/plasmoids/org.radiantfruit.menubar
%{_datadir}/plasma/plasmoids/org.radiantfruit.controlcentre
%{_datadir}/radiantos/plasma-adapter/RadiantPlasmaAdapter.qml
%{_libexecdir}/radiantos/*.py
