%global debug_package %{nil}

Name:           python3-imageio-ffmpeg
Version:        0.8.2
Release:        1%{?dist}
Summary:        FFMPEG wrapper for Python (with bundled static binary)

License:        BSD-2-Clause
URL:            https://github.com/imageio/imageio-ffmpeg
Source0:        https://files.pythonhosted.org/packages/5d/14/3b70aad546d18016d41ab45f41046ea0ab857a9b353fdf12f3f07a7a6f15/imageio_ffmpeg-%{version}-py3-none-manylinux_2_28_x86_64.whl

BuildRequires:  python3-devel
BuildRequires:  python3
BuildRequires:  unzip

# NOTE: no BuildArch/ExclusiveArch on purpose — rpkg preprocess_spec
# fails with "No compatible architectures" when both are set (same
# convention as miyu/flclash/mcloud repacks; builder is x86_64 anyway).

%description
imageio-ffmpeg is a Python wrapper for FFmpeg, shipping a static
ffmpeg binary so no system FFmpeg is needed. Required by waypaper
for video wallpaper support.

%prep
%setup -q -c -n %{name}-%{version} -T
unzip -q -o %{SOURCE0}

%build

%install
sitelib=$(python3 -c "import sysconfig; print(sysconfig.get_path('purelib'))")
mkdir -p %{buildroot}$sitelib
cp -a imageio_ffmpeg %{buildroot}$sitelib/
mkdir -p %{buildroot}$sitelib/imageio_ffmpeg-%{version}.dist-info
cp -a imageio_ffmpeg-%{version}.dist-info/{METADATA,WHEEL,top_level.txt,licenses} \
    %{buildroot}$sitelib/imageio_ffmpeg-%{version}.dist-info/
chmod +x %{buildroot}$sitelib/imageio_ffmpeg/binaries/ffmpeg-linux-*

%files
%license imageio_ffmpeg-%{version}.dist-info/licenses/LICENSE
%{python3_sitelib}/imageio_ffmpeg/
%{python3_sitelib}/imageio_ffmpeg-%{version}.dist-info/

%changelog
* Sun Nov 29 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.2-1
- Update to 0.8.2

* Thu Nov 05 2026 Maomaokuxs <biyuanh@qq.com> - 0.8.1-2
- Fix LICENSE path for 0.8.1 (moved to licenses/)

* Sat Sep 26 2026 Maomaokuxs <biyuanh@qq.com> - 0.6.0-1
- Initial package (wheel repack, ffmpeg binary for waypaper video wallpapers)
