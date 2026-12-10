Name:           by-mgr
Version:        0.1.0
Release:        2%{?dist}
Summary:        Biyuan system manager CLI for niri desktop configs

License:        MIT
URL:            https://github.com/Maomaokuxs/Biyuan-Fedora-Learning
# by-mgr lives in src/by-mgr-rs/ of Biyuan-Fedora-Learning; tag by-mgr-0.1.0.1
# (0.1.0.1 adds Cargo.lock, needed for --locked build; tag by-mgr-0.1.0 is kept as-is).
Source0:        https://github.com/Maomaokuxs/Biyuan-Fedora-Learning/archive/refs/tags/by-mgr-0.1.0.1.tar.gz

BuildRequires:  cargo

%description
by-mgr is the deployment engine for the Biyuan niri desktop: it deploys
dotfiles (stow symlinks or local copies), takes snapshots, manages
backups/restore/trash, and tracks the config repo. The desktop configs
themselves ship in biyuan-niri-config; by-mgr deploys them.

%prep
%setup -q -n Biyuan-Fedora-Learning-by-mgr-0.1.0.1

%build
cd src/by-mgr-rs
cargo build --release --locked

%install
cd src/by-mgr-rs
install -D -m 755 target/release/by-mgr %{buildroot}%{_bindir}/by-mgr
mkdir -p %{buildroot}%{_datadir}/by-mgr/lib
install -m 644 lib/*.sh %{buildroot}%{_datadir}/by-mgr/lib/

%files
%license LICENSE
%{_bindir}/by-mgr
%{_datadir}/by-mgr/lib/

%changelog
* Thu Dec 10 2026 Maomaokuxs <biyuanh@qq.com> - 0.1.0-2
- Use tag by-mgr-0.1.0.1 (adds Cargo.lock, required for --locked build)
* Thu Dec 10 2026 Maomaokuxs <biyuanh@qq.com> - 0.1.0-1
- Initial package (by-mgr CLI + lib scripts)
