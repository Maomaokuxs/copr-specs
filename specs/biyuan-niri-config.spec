Name:           biyuan-niri-config
Version:        20261210
Release:        2%{?dist}
Summary:        Biyuan niri desktop environment configs

License:        MIT
URL:            https://github.com/Maomaokuxs/Biyuan-niri-desktop
# Version = tag date of Biyuan-niri-desktop (e.g. 20261210).
# Bump Version to the new tag on updates.
Source0:        https://github.com/Maomaokuxs/Biyuan-niri-desktop/archive/%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
Requires:       stow
Requires:       by-mgr

%description
Config templates and wallpapers for the Biyuan niri desktop
(niri + quickshell bar, waybar fallback, mako, rofi, kitty,
fastfetch, starship, waypaper, hypridle/hyprlock, xdg-desktop-portal).
Files live under %{_datadir}/biyuan-niri-desktop/; deploy them with
by-mgr (by-mgr where %{_datadir}/biyuan-niri-desktop, then
by-mgr deploy stow|local). The .by-mgr-root marker makes this
directory a valid by-mgr repo.

%prep
%setup -q -n Biyuan-niri-desktop-%{version}

%build

%install
mkdir -p %{buildroot}%{_datadir}/biyuan-niri-desktop
cp -a dotfiles wallpapers %{buildroot}%{_datadir}/biyuan-niri-desktop/
touch %{buildroot}%{_datadir}/biyuan-niri-desktop/.by-mgr-root

%files
%license LICENSE
%{_datadir}/biyuan-niri-desktop/

%package -n biyuan-niri-desktop
Summary:        Biyuan niri desktop environment (meta package)
Requires:       %{name} = %{version}-%{release}
Requires:       niri
Requires:       quickshell
Requires:       waybar
Requires:       rofi
Requires:       kitty
Requires:       mako
Requires:       fastfetch
Requires:       stow
Requires:       wl-clipboard
Requires:       grim
Requires:       slurp
Requires:       xdg-desktop-portal-wlr
Recommends:     starship
Recommends:     hyprlock
Recommends:     hypridle
Recommends:     awww
Recommends:     waypaper
Recommends:     hellwal
Recommends:     jetbrainsmono-nerd-fonts
Recommends:     fcitx5

%description -n biyuan-niri-desktop
Meta package pulling in everything for the Biyuan niri desktop.
Hard requirements come from Fedora official repos; Recommends
cover third-party repos (terra, eddievs/hyprland, biyuan/software)
and are skipped silently when unavailable. After install, deploy
with by-mgr (by-mgr where %{_datadir}/biyuan-niri-desktop, then
by-mgr deploy stow|local), then log into a niri session.

%files -n biyuan-niri-desktop

%post -n biyuan-niri-desktop
echo "Biyuan niri desktop installed. Deploy with by-mgr:"
echo "  by-mgr where /usr/share/biyuan-niri-desktop"
echo "  by-mgr deploy stow   (or: by-mgr deploy local)"
echo "then log into a niri session (first login initializes wallpaper/theme)."

%changelog
* Thu Dec 10 2026 Maomaokuxs <biyuanh@qq.com> - 20261210-2
- Drop biyuan-niri-deploy (deploy via by-mgr instead); Require by-mgr;
  add .by-mgr-root marker so the RPM path is a valid by-mgr repo
* Thu Dec 10 2026 Maomaokuxs <biyuanh@qq.com> - 20261210-1
- Sync desktop configs to 20261210 (tag 20261210)
* Tue Nov 10 2026 Maomaokuxs <biyuanh@qq.com> - 20260922-2
- Update pinned commit after history rewrite
* Tue Sep 22 2026 Maomaokuxs <biyuanh@qq.com> - 20260922-1
- Initial package (niri desktop configs, quickshell default bar)
