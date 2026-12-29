Name:           miyu
Version:        2026.12.10
Release:        1%{?dist}
Summary:        2D anime-style AI assistant in your terminal
License:        AGPL-3.0-or-later
URL:            https://github.com/miyu-agent/miyu

# Upstream rewrote Miyu in 2026.12.0 and split the release into
# component packages: miyu-core (launcher + resources) and
# miyu-tui (terminal interface). The old monolithic
# miyu-<version>-<rel>-x86_64.pkg.tar.zst no longer exists.
Source0:        https://github.com/miyu-agent/miyu/releases/download/v%{version}/miyu-core-%{version}-linux-x86_64.pkg.tar.zst
Source1:        https://github.com/miyu-agent/miyu/releases/download/v%{version}/miyu-tui-%{version}-linux-x86_64.pkg.tar.zst

Requires(post):   shared-mime-info
Requires(postun): shared-mime-info

%description
Miyu is a 2D anime-style AI assistant living in your terminal,
powered by large language models.

%prep
mkdir -p %{name}-%{version}
cd %{name}-%{version}

%build

%install
# 解压上游 Arch 包：core 含启动器与资源，tui 含终端界面
tar xf %{SOURCE0} --zstd
tar xf %{SOURCE1} --zstd
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_prefix}/lib/miyu
mkdir -p %{buildroot}%{_datadir}/miyu
mkdir -p %{buildroot}%{_datadir}/mime/packages

# 启动器是到 /usr/lib/miyu/miyu 的绝对软链，照原样复刻
# （程序照二进制旁边的 resources/ 找资源，必须放在 /usr/lib/miyu，
# 不能挪到 %{_libdir} 的 lib64 下）
ln -s /usr/lib/miyu/miyu %{buildroot}%{_bindir}/miyu
cp -a usr/lib/miyu/. %{buildroot}%{_prefix}/lib/miyu/
cp -a usr/share/miyu/. %{buildroot}%{_datadir}/miyu/
install -m 644 usr/share/mime/packages/miyu.xml %{buildroot}%{_datadir}/mime/packages/miyu.xml

%post
/usr/bin/update-mime-database %{_datadir}/mime &>/dev/null || :

%postun
/usr/bin/update-mime-database %{_datadir}/mime &>/dev/null || :

%files
%license usr/share/licenses/miyu-core/LICENSE
%license usr/share/licenses/miyu-tui/LICENSE
%{_bindir}/miyu
%{_prefix}/lib/miyu/
%{_datadir}/miyu/
%{_datadir}/mime/packages/miyu.xml

%changelog
* Tue Dec 29 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.10-1
- Update to 2026.12.10

* Mon Dec 28 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.8-1
- Update to 2026.12.8
* Sun Dec 27 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.7-1
- Update to 2026.12.7

* Thu Dec 24 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.6-1
- Update to 2026.12.6

* Fri Dec 18 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.4-1
- Update to 2026.12.4

* Thu Dec 17 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.2-1
- Update to 2026.12.2

* Mon Dec 14 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.1-1
- Update to 2026.12.1

* Fri Dec 11 2026 Maomaokuxs <biyuanh@qq.com> - 2026.12.0-1
- Update to 2026.12.0 (upstream rewrite, split into miyu-core + miyu-tui)
- Fix License MIT -> AGPL-3.0-or-later (upstream is AGPL-3.0)

* Thu Nov 05 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.4-1
- Update to 0.7.4

* Thu Oct 22 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.1-1
- Update to 0.7.1

* Sat Oct 03 2026 Maomaokuxs <biyuanh@qq.com> - 0.7.0-1
- Update to 0.7.0

* Tue Sep 22 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.2-1
- Update to 0.6.2 (upstream pkgrel is now 1)

* Sat Sep 19 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.0-1
- Update to 0.6.0 (upstream pkgrel is now 2)

* Fri Aug 28 2026 Maomaokuxs <biyuanh@qq.com> - 0.4.6-1
- Update to 0.4.6

* Fri Aug 28 2026 Maomaokuxs <biyuanh@qq.com> - 0.4.5-1
- Update to 0.4.5

* Sun Jul 26 2026 Maomaokuxs <biyuanh@qq.com> - 0.3.0-1
- Update to 0.3.0
