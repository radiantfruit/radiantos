Name:           radiantos-release
Version:        45
Release:        1%{?dist}
Summary:        RADIANTOS release files and system identity
License:        GPL-3.0-or-later
BuildArch:      noarch

Provides:       system-release = %{version}-%{release}
Provides:       system-release(%{version})
Provides:       radiantos-release-variant = %{version}-%{release}
Provides:       fedora-release = %{version}-99
Provides:       fedora-release-common = %{version}-99
Provides:       fedora-release-kde = %{version}-99
Provides:       fedora-release-kde-desktop = %{version}-99
Provides:       fedora-release-variant = %{version}-99
Obsoletes:      fedora-release <= %{version}-99
Obsoletes:      fedora-release-common <= %{version}-99
Obsoletes:      fedora-release-kde <= %{version}-99
Obsoletes:      fedora-release-kde-desktop <= %{version}-99
Obsoletes:      generic-release <= %{version}-99

%description
RADIANTOS system-release package replacing Fedora branding packages per Fedora Remix trademark guidelines. Based on Fedora Linux 45.

%install
mkdir -p %{buildroot}%{_sysconfdir} %{buildroot}%{_prefix}/lib %{buildroot}%{_sysconfdir}/radiantos

cat << 'EOF' > %{buildroot}%{_prefix}/lib/os-release
NAME="RADIANTOS"
VERSION="0.1.0 (Filmmaker Workstation)"
ID=radiantos
ID_LIKE=fedora
VERSION_ID=45
PRETTY_NAME="RADIANTOS 0.1.0 (Based on Fedora Linux 45)"
ANSI_COLOR="0;38;2;245;158;11"
LOGO=radiantos-logo
HOME_URL="https://radiantos.org"
SUPPORT_URL="https://radiantos.org/support"
BUG_REPORT_URL="https://radiantos.org/issues"
VARIANT="Filmmaker Workstation"
VARIANT_ID=radiantos-workstation
EOF

ln -s ../usr/lib/os-release %{buildroot}%{_sysconfdir}/os-release
echo "RADIANTOS release 45 (Based on Fedora Linux 45)" > %{buildroot}%{_sysconfdir}/radiantos-release
ln -s radiantos-release %{buildroot}%{_sysconfdir}/system-release
cp %{buildroot}%{_sysconfdir}/radiantos-release %{buildroot}%{_sysconfdir}/issue
cp %{buildroot}%{_sysconfdir}/radiantos-release %{buildroot}%{_sysconfdir}/issue.net

%files
%{_prefix}/lib/os-release
%{_sysconfdir}/os-release
%{_sysconfdir}/radiantos-release
%{_sysconfdir}/system-release
%{_sysconfdir}/issue
%{_sysconfdir}/issue.net
%dir %{_sysconfdir}/radiantos
