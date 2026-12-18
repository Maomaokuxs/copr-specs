Name:           python3-screeninfo
Version:        0.9.0
Release:        1%{?dist}
Summary:        Fetch location and size of physical screens

License:        MIT
URL:            https://github.com/rr-/screeninfo
Source0:        https://files.pythonhosted.org/packages/d0/77/9e360ed049fc21a6818615786f3008269c246f9add03562e1da915d24443/screeninfo-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-uv-build

%description
Screeninfo fetches the location and size of physical screens,
a helper dependency for wallpaper and display tooling.

%prep
%autosetup -n screeninfo-%{version} -p1

%build
%pyproject_wheel

%install
%pyproject_install

%files
%license LICENSE.md
%{python3_sitelib}/screeninfo/
%{python3_sitelib}/screeninfo-%{version}*.dist-info/

%changelog
* Fri Dec 18 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.0-1
- Update to 0.9.0 (upstream switched build backend to uv_build)

* Wed Sep 23 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.1-1
- Initial package (clone terra's package into biyuan/software)
