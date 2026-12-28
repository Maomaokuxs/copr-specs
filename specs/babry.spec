Name:           babry
Version:        0.9.1
Release:        1%{?dist}
Summary:        Smart boundary-aware screenshot tool for Linux Wayland

License:        Apache-2.0
URL:            https://github.com/kregonia/babry
Source0:        https://raw.githubusercontent.com/kregonia/babry/v%{version}/LICENSE

ExclusiveArch:  x86_64

Requires:       fontconfig
Requires:       libxkbcommon
Requires:       libwayland-client

Conflicts:      babry-gui

BuildRequires:  curl

%description
Babry is a smart boundary-aware screenshot tool for Linux Wayland.

This is the native screenshot editor and CLI only, without the GUI
workbench. For the full version with the GPUI graphical workbench
(babry --gui / --settings) and the desktop entry, install babry-gui
instead.

%prep
curl -sL -o babry-amd64-linux https://github.com/kregonia/babry/releases/download/v%{version}/babry-amd64-linux-v%{version}
chmod +x babry-amd64-linux

%build

%install
install -Dm755 babry-amd64-linux %{buildroot}%{_bindir}/babry
install -Dm644 %{SOURCE0} %{buildroot}%{_licensedir}/%{name}/LICENSE

%files
%{_bindir}/babry
%{_licensedir}/%{name}/LICENSE

%changelog
* Mon Dec 28 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.1-1
- Update to 0.9.1
* Sun Dec 27 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.2-1
- Update to 0.8.2

* Mon Dec 21 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.1-1
- Update to 0.8.1

* Sun Dec 20 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.4-1
- Update to 0.7.4

* Sat Dec 19 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.3-1
- Update to 0.7.3

* Thu Dec 17 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.1-1
- Update to 0.7.1

* Wed Dec 16 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.4-1
- Update to 0.6.4

* Mon Dec 14 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.3-1
- Update to 0.6.3

* Fri Dec 11 2026 Maomaokuxs <biyuanh@qq.com> - 0.5.0-1
- Update to 0.5.0

* Sun Dec 06 2026 Maomaokuxs <biyuanh@qq.com> - 0.4.1-2
- Split the GUI workbench into the separate babry-gui package (this
  package now conflicts with it)

* Sun Dec 06 2026 Maomaokuxs <biyuanh@qq.com> - 0.4.1-1
- Update to 0.4.1

* Thu Dec 03 2026 Maomaokuxs <biyuanh@qq.com> - 0.3.1-1
- Update to 0.3.1
* Sat Nov 14 2026 Maomaokuxs <biyuanh@qq.com> - 0.2.1-1
- Update to 0.2.1
* Thu Nov 12 2026 Maomaokuxs <biyuanh@qq.com> - 0.2.0-1
- Update to 0.2.0
* Sun Nov 08 2026 Maomaokuxs <biyuanh@qq.com> - 0.1.9-1
- Update to 0.1.9

* Thu Nov 05 2026 Maomaokuxs <biyuanh@qq.com> - 0.1.7-1
- Update to 0.1.7

* Sat Oct 17 2026 Biyuan <biyuan@example.com> - 0.1.4-1
- Update to 0.1.4
* Thu Oct 15 2026 Biyuan <biyuan@example.com> - 0.1.1-1
- Update to 0.1.1
- Initial package
