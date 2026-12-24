# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global ffmpeg_version 9.0.2
%global zlib_version 1.4

Name:           opentui
Version:        0.9.18
Release:        %autorelease
Summary:        Native rendering library for terminal user interfaces
License:        Apache-2.0 AND (Apache-2.0 WITH LLVM-exception) AND BSD-3-Clause AND LGPL-2.1-or-later AND MIT AND MIT-0 AND Unicode-3.0 AND Zlib
URL:            https://opentui.com/
VCS:            git:https://github.com/anomalyco/opentui.git
#!RemoteAsset:  sha256:3bc32f384a5e7affa4e28dae1f9839424141ca490fb49a8d63776657ed15c84b
Source0:        https://github.com/anomalyco/opentui/archive/refs/tags/v%{version}.tar.gz#/opentui-%{version}.tar.gz
# The system FFmpeg build lacks the H.264 decoder used by the video backend.
#!RemoteAsset:  sha256:8c3850283eb25fa026482078a04051e0be17347b09ef81a0849bec15a96e002e
Source1:        https://ffmpeg.org/releases/ffmpeg-%{ffmpeg_version}.tar.xz
# Upstream builds zlib objects for both the glibc library and the musl test suite.
#!RemoteAsset:  sha256:02dd159783677a749c04adbdd02b55b8a2bcc7e054f51b76b549199a916ad584
Source2:        https://github.com/madler/zlib/releases/download/v%{zlib_version}/zlib-%{zlib_version}.tar.gz

BuildRequires:  make
%ifarch x86_64
BuildRequires:  nasm
%endif
BuildRequires:  nodejs >= 24
# The native build checks all three Zig version components.
BuildRequires:  zig >= 0.17.1
BuildRequires:  zig <= 0.17.1

Provides:       %{name}-libs = %{version}-%{release}
Provides:       bundled(ffmpeg) = %{ffmpeg_version}
Provides:       bundled(zlib) = %{zlib_version}

%patchlist
# Enable RISC-V graphics, terminal emulation and native ABI tests.
2000-support-riscv64-linux.patch
# Give the shared library a SONAME matching OT_CONTEXT_ABI_VERSION.
2001-version-context-library.patch
# Build both FFmpeg targets offline and use the system assembler on x86_64.
2002-build-video-offline.patch
# Drop build directories from archive member names so GNU strip can rewrite them.
2003-use-object-basenames.patch

%description
OpenTUI provides a native rendering engine for terminal applications.
Its C API manages terminal sessions, text buffers, layout, input events,
images and video.

%package        devel
Summary:        C headers and linker symlink for OpenTUI
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The development package contains the C header and linker symlink for
applications using the OpenTUI context and session API.

%package        static
Summary:        Static library for OpenTUI
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}

%description    static
The static package contains the archive for linking OpenTUI directly
into applications.

%prep
%autosetup -p1
cd packages/native
sh src/vendor/update-zig-deps.sh --check
sh scripts/prepare-zig-deps.sh
install -d .cache/ffmpeg/downloads
install -pm0644 %{SOURCE1} .cache/ffmpeg/downloads/ffmpeg-%{ffmpeg_version}.tar.xz
install -pm0644 %{SOURCE2} .cache/ffmpeg/downloads/zlib-%{zlib_version}.tar.gz

# Zig builds the native libraries after the TypeScript helper prepares the
# media objects. Neither step needs the JavaScript workspace dependencies.
%build
# Keep the cache outside the native build directory so that Zig prints
# absolute paths to the C++ archives required by bundle-libcxx.zig.
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
cd packages/native
node scripts/build-ffmpeg.ts
zig build -Doptimize=ReleaseFast -Drequire-video %{?_smp_mflags} --summary all

%install
cd packages/native
lib=lib/%{_arch}-linux
install -d %{buildroot}%{_libdir}
cp -a "$lib"/libopentui.so* %{buildroot}%{_libdir}/
install -pm0644 "$lib"/libopentui.a %{buildroot}%{_libdir}/
install -Dpm0644 "$lib"/opentui.h %{buildroot}%{_includedir}/opentui.h
# Retain distinct license texts for components with identical file names.
install -d ../../notices
for file in THIRD_PARTY_LICENSES/LLVM THIRD_PARTY_LICENSES/YOGA THIRD_PARTY_LICENSES/ZIG zig-deps/ghostty/LICENSE \
            zig-deps/uucode-*/LICENSE.md src/vendor/ffmpeg/COPYING.LGPLv2.1 src/vendor/ffmpeg/LICENSE-ZLIB \
            src/vendor/stb/LICENSE src/vendor/lcms2/LICENSE src/vendor/wuffs/LICENSE \
            src/vendor/libwebp/COPYING src/vendor/libwebp/PATENTS
do
    cp --parents -p "$file" ../../notices/
done

%check
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
cd packages/native
# The X11 fallback test binds a temporary socket without an X server.
mkdir -p /tmp/.X11-unix
# Run the native suite, C ABI tests for both link modes and the example.
sh scripts/test.sh -Drequire-video %{?_smp_mflags}
# Compile and run the C acceptance test against the installed release library.
%{__cc} %{build_cflags} -std=c11 -I%{buildroot}%{_includedir} src/tests/context-abi.c \
    -L%{buildroot}%{_libdir} %{build_ldflags} -lopentui -pthread -lm -o context-abi
LD_LIBRARY_PATH=%{buildroot}%{_libdir} ./context-abi
# Verify that the stripped archive links without a separate C++ runtime.
%{__cc} %{build_cflags} -std=c11 -I%{buildroot}%{_includedir} src/tests/context-abi.c \
    %{buildroot}%{_libdir}/libopentui.a %{build_ldflags} -pthread -lm -ldl -o context-abi-static
./context-abi-static

%files
%doc packages/native/README.md
%license LICENSE notices
# Context and session ABI 2.
%{_libdir}/libopentui.so.2
%{_libdir}/libopentui.so.2.0.0

%files devel
%{_includedir}/opentui.h
%{_libdir}/libopentui.so

%files static
%{_libdir}/libopentui.a

%changelog
%autochangelog
