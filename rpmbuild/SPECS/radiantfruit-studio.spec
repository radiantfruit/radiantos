Name:           radiantfruit-studio
Version:        0.2.0
Release:        1%{?dist}
Summary:        RADIANTFRUIT studio platform & 14 pre-installed production apps
License:        GPL-3.0-or-later
BuildArch:      noarch

Source0:        radiantfruit-studio-src.tar.gz

Requires:       python3
Requires:       python3-dasbus
Requires:       python3-gobject
Requires:       python3-pyside6
Requires:       sqlite
Requires:       qt6-qtdeclarative

%description
Installs the RADIANTFRUIT studio daemon (org.radiantfruit.Studio1),
default /etc/radiantfruit/studio.toml, Studio Panel QML, and all 14
pre-installed offline-first filmmaking & production apps:
Story, Screenplay, Shot Division, References, Call Sheet, Editor Sheet,
Character Card, Unit Management, Production Inventory Management,
Shot Planner, Finance Manager, Media Viewer, Account Manager, and Employee Manager.

%prep
%autosetup -c -n %{name}-%{version}

%install
mkdir -p %{buildroot}%{_sysconfdir}/radiantfruit
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_libexecdir}/radiantfruit
mkdir -p %{buildroot}%{_userunitdir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/radiantfruit

cat << 'EOF' > %{buildroot}%{_sysconfdir}/radiantfruit/studio.toml
[studio]
name = "RADIANTFRUIT Demo Studio"
tagline = "Collaborative Filmmaking & VFX Pipeline"
logo = "/usr/share/pixmaps/radiantfruit-mark.svg"
server_url = "http://127.0.0.1:8742"
mode = "offline-demo"
EOF

cp -a radiantfruit %{buildroot}%{_datadir}/radiantfruit/
install -m 0755 radiantfruit/daemon/radiantfruitd.py %{buildroot}%{_libexecdir}/radiantfruit/radiantfruitd.py
install -m 0644 radiantfruit/daemon/radiantfruitd.service %{buildroot}%{_userunitdir}/radiantfruitd.service
install -m 0644 radiantfruit/launchers/*.desktop %{buildroot}%{_datadir}/applications/

cat << 'EOF' > %{buildroot}%{_bindir}/radiant-app
#!/usr/bin/env bash
PYTHONPATH=/usr/share/radiantfruit exec python3 -m radiantfruit.apps.radiant_app "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/radiant-app

%files
%dir %{_sysconfdir}/radiantfruit
%config(noreplace) %{_sysconfdir}/radiantfruit/studio.toml
%{_bindir}/radiant-app
%{_libexecdir}/radiantfruit/radiantfruitd.py
%{_userunitdir}/radiantfruitd.service
%{_datadir}/applications/radiantfruit-*.desktop
%{_datadir}/radiantfruit
