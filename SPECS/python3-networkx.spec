%global srcname networkx

Name:           python3-networkx
Version:        3.5
Release:        1%{?dist}
Summary:        Library for the creation, manipulation, and study of the structure, dynamics, and functions of complex networks
Summary(ru):    Библиотека для создания, манипулирования и изучения структуры, динамики и функций сложных сетей
License:        BSD-3-Clause
URL:            https://networkx.org
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://github.com/networkx/networkx/archive/refs/tags/networkx-%{version}.tar.gz

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-pytest
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3

%description
NetworkX is a Python package for the creation, manipulation, and study of the structure, dynamics,
and functions of complex networks. It provides tools for network analysis, including algorithms for
centrality, clustering, and many other graph properties.

%description -l ru
NetworkX — пакет на Python для создания, манипулирования и изучения структуры, динамики и функций
сложных сетей. Он предоставляет инструменты анализа графов, включая алгоритмы вычисления центральности,
кластеризации и других характеристик сетей.

%prep
%autosetup -p1 -n %{srcname}-%{srcname}-%{version}

%build
%{pyproject_wheel}

%install
%{pyproject_install}

%check
pip3 install tomli
%{pytest}

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 3.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
