Name:           radiantos-logos
Version:        45.0.0
Release:        1%{?dist}
Summary:        RADIANTOS and RADIANTFRUIT logos and icons
License:        CC-BY-SA-4.0
BuildArch:      noarch

Source0:        radiantos-logo.svg
Source1:        radiantfruit-mark.svg

Provides:       system-logos = 45.0.0-1
Obsoletes:      fedora-logos <= 42.0.1-99
Obsoletes:      generic-logos <= 45.0.0-99

%description
Original RADIANTOS and RADIANTFRUIT logos replacing fedora-logos in compliance with Fedora Remix trademark guidelines.

%install
mkdir -p %{buildroot}%{_datadir}/pixmaps
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/scalable/apps
install -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/pixmaps/radiantos-logo.svg
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/pixmaps/radiantfruit-mark.svg
install -m 0644 %{SOURCE0} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/radiantos-logo.svg
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/radiantfruit-mark.svg

%files
%{_datadir}/pixmaps/radiantos-logo.svg
%{_datadir}/pixmaps/radiantfruit-mark.svg
%{_datadir}/icons/hicolor/scalable/apps/radiantos-logo.svg
%{_datadir}/icons/hicolor/scalable/apps/radiantfruit-mark.svg
