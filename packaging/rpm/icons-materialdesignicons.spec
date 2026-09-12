# Version is injected by packaging/rpm/Makefile via `zfr version`.
# RPM Version cannot contain '-'; use `zfr version -r` (hyphens → '_').
# srcversion is the unsanitized Meson/git version and names the tarball.
%{!?version:%global version 0.0.0}
%{!?srcversion:%global srcversion %{version}}

Name:           icons-materialdesignicons
Version:        %{version}
Release:        1%{?dist}
Summary:        Pictogrammers Material Design Icons (MDI)

License:        AGPL-3.0-or-later
URL:            https://pictogrammers.com/library/mdi/
Packager:       Lenik (谢继雷) <lenik@bodz.net>
Source0:        %{name}-%{srcversion}.tar.xz

%global debug_package %{nil}
BuildArch:      noarch
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  python3
BuildRequires:  iconlibutils
BuildRequires:  asciidoctor
Requires:       iconlibutils
Requires:       bash-shlib

%description
Pictogrammers Material Design Icons (MDI)
.
Provides icon assets under /usr/share/icons-materialdesignicons, a preview index, and a
launcher `icons-materialdesignicons` (`iconlib -l materialdesignicons`).

%prep
%setup -q -n %{name}-%{srcversion}

%build
meson setup build \
    --prefix=%{_prefix} \
    --bindir=%{_bindir} \
    --datadir=%{_datadir} \
    --mandir=%{_mandir} \
    --sysconfdir=%{_sysconfdir} \
    --localstatedir=%{_localstatedir} \
    --buildtype=plain
meson compile -C build

%install
meson install -C build --destdir=%{buildroot}

%files
%{_bindir}/icons-materialdesignicons
%{_datadir}/bash-completion/completions/icons-materialdesignicons
%{_mandir}/man1/icons-materialdesignicons.1*
%{_datadir}/icons-materialdesignicons/
%{_datadir}/doc/icons-materialdesignicons/

%changelog
* Thu Aug 20 2026 Lenik (谢继雷) <lenik@bodz.net>
- Align spec with debian/control (Meson, AGPL-3.0-or-later).
- Version comes from `zfr version`, the same method meson.build uses.
