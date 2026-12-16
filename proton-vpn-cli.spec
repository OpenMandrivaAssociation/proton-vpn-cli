Name:		proton-vpn-cli
Version:	1.2.0
Release:	1
URL: https://github.com/ProtonVPN/proton-vpn-cli
Source0: https://github.com/ProtonVPN/proton-vpn-cli/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Summary:	ProtonVPN CLI Linux app
License:	GPL-3.0-only
Group:		Development/Python

BuildRequires: python%{pyver}dist(setuptools)
BuildRequires: python%{pyver}dist(wheel)
BuildRequires: python%{pyver}dist(pytest)
BuildRequires: python%{pyver}dist(pytest-asyncio)
BuildRequires: python%{pyver}dist(pytest-cov)
BuildRequires: python%{pyver}dist(behave)
BuildRequires: python%{pyver}dist(parse)
BuildRequires: python%{pyver}dist(packaging)

BuildSystem:	python
BuildArch:	noarch

Requires: python%{pyver}dist(click)
Requires: python%{pyver}dist(dbus-fast)
Requires: python%{pyver}dist(tabulate)
Requires: python%{pyver}dist(proton-core)
Requires: python%{pyver}dist(proton-vpn-api-core)

%global __requires_exclude ^python%{pyver}dist\\(proton-keyring-linux\\)$

%description
%{summary}.

%files
%license LICENSE COPYING.md
%{_bindir}/protonvpn
%{py_sitedir}/proton/vpn/cli
%{py_sitedir}/proton_vpn_cli-%{version}-py%{pyver}.egg-info
