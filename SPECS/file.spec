%bcond_with 32bit

Name:           file
Version:        5.46
Release:        1%{?dist}

Summary:        File type identification and analysis
Summary(ru):    Определение и анализ типов файлов

License:        BSD-2-Clause
URL:            http://www.darwinsys.com/file

Source0:        http://ftp.astron.com/pub/file/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       %{name}-libs = %{version}-%{release}
Conflicts:      toybox < 0.8.2-2

%description
The file package provides a utility for determining file types. It identifies
files based on their content (magic numbers and other tests), not just by file
name extensions. The file command is widely used on Unix-like systems for
inspecting and classifying files.

%description -l ru
Пакет file содержит утилиту для определения типа файлов. Она идентифицирует
файлы по их содержимому (magic-правила и другие тесты), а не только по
расширению имени. Утилита file широко используется в Unix-подобных системах
для анализа и классификации файлов.

%package libs
Summary:        Shared library for file type detection (libmagic)
Summary(ru):    Разделяемая библиотека определения типов файлов (libmagic)

%description -n %{name}-libs
This package contains the shared libmagic library and the compiled magic
database used by the file command and by applications that use libmagic.

%description -l ru -n %{name}-libs
Этот подпакет содержит разделяемую библиотеку libmagic и скомпилированную базу
magic-правил, используемые утилитой file и приложениями, работающими через libmagic.

%package devel
Summary:        Development files for libmagic
Summary(ru):    Файлы разработки для libmagic
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This package contains headers, pkg-config files, and symlinks needed to develop
applications that use the libmagic API.

%description -l ru -n %{name}-devel
Этот подпакет содержит заголовочные файлы, данные pkg-config и символьные ссылки,
необходимые для разработки приложений, использующих API libmagic.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --disable-silent-rules
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" ../configure \
    --prefix=/usr \
    --libdir=/usr/lib32 \
    --host=i686-pc-linux-gnu
%make_build
popd
%endif

%install
pushd build64
%make_install %{?_smp_mflags}
popd

%if %{with 32bit}
%make32_install
%endif

%check
make %{?_smp_mflags} check

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/*
%{_mandir}/*man1/*
%{_mandir}/*man4/*

%files libs
%defattr(-,root,root)
%{_libdir}/*.so.*
%{_datadir}/misc/magic.mgc

%files devel
%defattr(-,root,root)
%{_libdir}/*.so
%{_includedir}/*
%{_mandir}/*man3/*
%{_libdir}/pkgconfig/libmagic.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 5.46-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
