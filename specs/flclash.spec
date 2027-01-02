%global debug_package %{nil}
%global __os_install_post %{nil}
%global __arch_install_post %{nil}
%global __provides_exclude_from ^%{_libdir}/%{name}/.*$
%global __requires_exclude ^(libjvm|libflutter.*|libapp|libdart.*|lib.*_plugin|libsqlite3[.]so[(].*|libconcord.*|libnative).*

Name:           flclash
Version:        0.9.7
Release:        3%{?dist}
Summary:        Cross-platform proxy client built with Flutter

License:        GPL-3.0-only
URL:            https://github.com/concord-net/FlClash
Source0:        https://github.com/concord-net/FlClash/releases/download/v%{version}/FlClash-%{version}-linux-amd64.rpm
Source1:        https://raw.githubusercontent.com/Maomaokuxs/copr-specs/main/assets/flclash/flclash-tun.te
Source2:        https://raw.githubusercontent.com/concord-net/FlClash/main/LICENSE#/LICENSE
Source3:        https://raw.githubusercontent.com/Maomaokuxs/copr-specs/main/assets/flclash/99-flclash-tun.rules
Source4:        https://raw.githubusercontent.com/Maomaokuxs/copr-specs/main/assets/flclash/flclash-tun-rule.sh

BuildRequires:  desktop-file-utils
BuildRequires:  selinux-policy-devel

Requires:       policycoreutils
Requires:       iproute

%description
FlClash is a cross-platform proxy client (Clash/Mihomo front-end)
built with Flutter, supporting rule-based routing, TUN mode,
system tray integration and subscription management.
Repackaged from the official upstream RPM without modification.

%prep
cp %{SOURCE2} LICENSE
rm -rf %{name}-%{version}
mkdir %{name}-%{version}
cd %{name}-%{version}
rpm2cpio %{SOURCE0} | cpio -idm

%build
checkmodule -M -m -o flclash-tun.mod %{SOURCE1}
semodule_package -o flclash-tun.pp -m flclash-tun.mod

%install
mkdir -p %{buildroot}%{_libdir}/flclash %{buildroot}%{_bindir} %{buildroot}%{_datadir}
# 应用本体统一进 /usr/lib（官方包放在 /usr/share，无他因）
cp -a %{name}-%{version}/usr/share/FlClash/. %{buildroot}%{_libdir}/flclash/
ln -s %{_libdir}/flclash/FlClash %{buildroot}%{_bindir}/FlClash
# desktop/图标/元数据照搬官方包（Exec/Icon 均为裸名，无需改路径）
cp -a %{name}-%{version}/usr/share/applications %{buildroot}%{_datadir}/
cp -a %{name}-%{version}/usr/share/pixmaps %{buildroot}%{_datadir}/
cp -a %{name}-%{version}/usr/share/metainfo %{buildroot}%{_datadir}/
# SELinux 策略 + udev 规则 + TUN 路由补丁（Fedora 适配）
mkdir -p %{buildroot}%{_datadir}/selinux/packages %{buildroot}%{_sysconfdir}/udev/rules.d %{buildroot}%{_libexecdir}/flclash
install -m 644 flclash-tun.pp %{buildroot}%{_datadir}/selinux/packages/flclash-tun.pp
install -m 644 %{SOURCE3} %{buildroot}%{_sysconfdir}/udev/rules.d/99-flclash-tun.rules
install -m 755 %{SOURCE4} %{buildroot}%{_libexecdir}/flclash/flclash-tun-rule.sh

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/com.follow.clash.desktop

%post
semodule -i %{_datadir}/selinux/packages/flclash-tun.pp 2>/dev/null || :
udevadm control --reload-rules 2>/dev/null || :
%postun
if [ $1 -eq 0 ]; then
    semodule -r flclash-tun 2>/dev/null || :
fi

%files
%license LICENSE
%{_bindir}/FlClash
%{_libdir}/flclash/
%{_datadir}/applications/com.follow.clash.desktop
%{_datadir}/pixmaps/FlClash.png
%{_datadir}/metainfo/
%{_datadir}/selinux/packages/flclash-tun.pp
%{_sysconfdir}/udev/rules.d/99-flclash-tun.rules
%{_libexecdir}/flclash/

%changelog
* Sat Jan 02 2027 Maomaokuxs <biyuanh@qq.com> - 0.9.7-3
- Exclude bundled libraries from Provides
- Exclude bundled library requirements (libjvm/libffmpeg)
* Mon Dec 21 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.7-1
- Update to 0.9.7
- Adapt to upstream desktop file rename (com.follow.clash.desktop)

* Sat Dec 19 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.6-4
- Allow FlClashCore (init_t) relabelfrom/relabelto on tun_socket
  (verified locally before packaging: zero AVC denials across restart)

* Sat Dec 19 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.6-3
- Add getopt/setopt to netlink_tcpdiag_socket allow (core sets sockopt
  on the diag socket, still denied after 0.9.6-2)

* Sat Dec 19 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.6-2
- Allow FlClashCore (init_t) netlink_tcpdiag_socket so find-process-mode
  connection owner lookup is not blocked by SELinux

* Fri Dec 18 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.6-1
- Update to 0.9.6
- Allow FlClashCore (init_t) name_connect to http_cache ports (e.g. 8080)
  so proxy nodes on those ports are not blocked by SELinux

* Sun Dec 06 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.5-2
- Add SELinux policy module (flclash-tun) and udev rule for TUN mode on Fedora

* Sun Nov 29 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.5-1
- Update to 0.9.5

* Sat Nov 21 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.4-1
- Update to 0.9.4

* Thu Nov 05 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.3-1
- Update to 0.9.3

* Sat Oct 17 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.1-1
- Update to 0.9.1
* Thu Oct 15 2026 Maomaokuxs <biyuanh@qq.com> - 0.9.0-1
- Update to 0.9.0
- Update to 0.8.99

* Thu Sep 24 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.98-3
- Fix dangling /usr/bin symlink (absolute libdir path)

* Thu Sep 24 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.98-2
- Move app dir to /usr/lib (repo path standard)
- Initial package (repack official upstream RPM)
