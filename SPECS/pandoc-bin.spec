%global debug_package %{nil}

Name:           pandoc-bin
Version:        3.6.4
Release:        1%{?dist}
Summary:        A utility for converting documents between various formats
Summary(ru):    Утилита для конвертации документов между различными форматами

License:        GPL-2.0-or-later
URL:            https://github.com/jgm/pandoc
Source0:        https://github.com/jgm/pandoc/releases/download/3.6.4/pandoc-3.6.4-linux-amd64.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
pandoc is a universal document converter. This package ships the prebuilt
pandoc binary and its accompanying manual pages, allowing conversion between
many formats including Markdown, LaTeX, HTML, and DOCX.

%description -l ru
pandoc — универсальный конвертер документов. Данный пакет поставляет готовый
бинарный файл pandoc и сопутствующие man-страницы, позволяя конвертировать
документы между множеством форматов, включая Markdown, LaTeX, HTML и DOCX.

%package        devel
Summary:        Manual pages for pandoc
Summary(ru):    Man-страницы для pandoc

%description -n %{name}-devel
This subpackage contains manual pages for pandoc.

%description -l ru -n %{name}-devel
Подпакет содержит man-страницы для pandoc.

%prep
%autosetup -p1 -n pandoc-%{version}

%build

%install
install -d %{buildroot}%{_bindir} %{buildroot}%{_mandir}
mv share/man/* %{buildroot}%{_mandir}
mv bin/pandoc %{buildroot}%{_bindir}/pandoc

%files
%{_bindir}/pandoc

%files -n %{name}-devel
%{_mandir}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.6.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
