%global __provides_exclude_from ^%{_datadir}/babry/.*$
Name:           babry-gui
Version:        0.9.1
Release:        2%{?dist}
Summary:        Smart boundary-aware screenshot tool for Linux Wayland (with GUI workbench)

License:        Apache-2.0
URL:            https://github.com/kregonia/babry
Source0:        https://raw.githubusercontent.com/kregonia/babry/v%{version}/LICENSE
Source1:        https://github.com/kregonia/babry/releases/download/v%{version}/babry-amd64-linux-v%{version}.tar.gz#/%{name}-%{version}-full.tar.gz

ExclusiveArch:  x86_64

Requires:       fontconfig
Requires:       libxkbcommon
Requires:       libwayland-client
Requires:       libxcb
Requires:       libxkbcommon-x11

Conflicts:      babry

%description
Babry is a smart boundary-aware screenshot tool for Linux Wayland.

This is the full version with the GPUI graphical workbench: run
babry --gui to open the workbench, babry --settings for the settings
page, or pick "Babry" from the application menu. The plain babry
package only ships the native screenshot editor and CLI, without
the workbench.

%prep
mkdir -p full
tar xzf %{SOURCE1} -C full --strip-components=1

%build

%install
install -Dm755 full/bin/babry %{buildroot}%{_libexecdir}/babry/babry
install -Dm755 full/bin/babry-gui %{buildroot}%{_libexecdir}/babry/babry-gui
install -Dm755 full/babry-launch %{buildroot}%{_libexecdir}/babry/babry-launch
mkdir -p %{buildroot}%{_bindir}
ln -s %{_libexecdir}/babry/babry-launch %{buildroot}%{_bindir}/babry
ln -s %{_libexecdir}/babry/babry-gui %{buildroot}%{_bindir}/babry-gui
install -Dm644 full/io.github.kregonia.Babry.desktop %{buildroot}%{_datadir}/applications/io.github.kregonia.Babry.desktop
install -Dm644 full/babry-mark.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/io.github.kregonia.Babry.svg
install -Dm644 full/systemd/babry.slice %{buildroot}%{_prefix}/lib/systemd/user/babry.slice
install -Dm644 full/systemd/babry-background.slice %{buildroot}%{_prefix}/lib/systemd/user/babry-background.slice
install -Dm644 %{SOURCE0} %{buildroot}%{_licensedir}/%{name}/LICENSE
install -Dm644 full/licenses/gpui/LICENSE-APACHE %{buildroot}%{_licensedir}/%{name}/LICENSE-APACHE
# 0.7 起默认 HUD/工作台拆成主题包，程序在 /usr/share/babry/themes 下发现
install -Dm644 full/bin/themes/default/theme.toml %{buildroot}%{_datadir}/babry/themes/default/theme.toml
install -Dm755 full/bin/themes/default/libbabry_hud.so %{buildroot}%{_datadir}/babry/themes/default/libbabry_hud.so
ln -s %{_libexecdir}/babry/babry-gui %{buildroot}%{_datadir}/babry/themes/default/console

%files
%{_bindir}/babry
%{_bindir}/babry-gui
%{_libexecdir}/babry/
%{_datadir}/applications/io.github.kregonia.Babry.desktop
%{_datadir}/icons/hicolor/scalable/apps/io.github.kregonia.Babry.svg
%{_prefix}/lib/systemd/user/babry.slice
%{_prefix}/lib/systemd/user/babry-background.slice
%{_licensedir}/%{name}/LICENSE
%{_licensedir}/%{name}/LICENSE-APACHE
%{_datadir}/babry/themes/

%changelog
* Sat Jan 02 2027 Maomaokuxs <biyuanh@qq.com> - 0.9.1-2
- Exclude bundled libraries from Provides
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
- Install the default HUD/console theme to /usr/share/babry/themes

* Wed Dec 16 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.4-1
- Update to 0.6.4

* Mon Dec 14 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.3-1
- Update to 0.6.3

* Fri Dec 11 2026 Maomaokuxs <biyuanh@qq.com> - 0.5.0-1
- Update to 0.5.0

* Sun Dec 06 2026 Maomaokuxs <biyuanh@qq.com> - 0.4.1-1
- Initial package (full version with GUI workbench, split from babry)
