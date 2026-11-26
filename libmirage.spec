#
# Conditional build:
%bcond_without	apidocs		# gtk-doc API documentation
#
Summary:	CD-ROM image access library
Summary(pl.UTF-8):	Biblioteka do obsługi obrazów CD-ROM
Name:		libmirage
Version:	3.3.3
Release:	1
License:	GPL v2+
Group:		Libraries
Source0:	https://downloads.sourceforge.net/cdemu/%{name}-%{version}.tar.xz
# Source0-md5:	b01eb887ead1c8bbc680f244761673d3
URL:		https://cdemu.sourceforge.io/
BuildRequires:	bzip2-devel
BuildRequires:	cmake >= 3.16
BuildRequires:	gettext-tools >= 0.15
BuildRequires:	glib2-devel >= 1:2.38
BuildRequires:	gobject-introspection-devel >= 1.42.0
%{?with_apidocs:BuildRequires:	gtk-doc >= 1.4}
BuildRequires:	intltool >= 0.21
BuildRequires:	libgcrypt-devel
BuildRequires:	libsamplerate-devel >= 0.1.0
BuildRequires:	libsndfile-devel >= 1.0.0
BuildRequires:	pkgconfig >= 1:0.16
BuildRequires:	rpmbuild(macros) >= 1.605
BuildRequires:	vala
BuildRequires:	xz-devel >= 5.0.0
BuildRequires:	zlib-devel >= 1.2.4
Requires(post,postun):	/sbin/ldconfig
Requires(post,postun):	shared-mime-info
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
CD-ROM image access library.

%description -l pl.UTF-8
Biblioteka do obsługi obrazów CD-ROM.

%package devel
Summary:	libmirage development package
Summary(pl.UTF-8):	libmirage - część dla programistów
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files, GObject Introspection data and Vala API for libmirage.

%description devel -l pl.UTF-8
Pliki nagłówkowe, dane GObject Introspection i API dla języka Vala
do biblioteki libmirage.

%package apidocs
Summary:	libmirage API documentation
Summary(pl.UTF-8):	Dokumentacja API libmirage
Group:		Documentation
Requires:	gtk-doc-common
BuildArch:	noarch

%description apidocs
libmirage API documentation.

%description apidocs -l pl.UTF-8
Dokumentacja API libmirage.

%prep
%setup -q

%build
install -d build
cd build
%cmake .. \
	-DGTKDOC_ENABLED=%{?with_apidocs:ON}%{!?with_apidocs:OFF} \
	-DPOST_INSTALL_HOOKS=OFF

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%if %{with apidocs}
# upstream hardcodes the gtk-doc html dir
install -d $RPM_BUILD_ROOT%{_gtkdocdir}
%{__mv} $RPM_BUILD_ROOT%{_datadir}/gtk-doc/html/libmirage $RPM_BUILD_ROOT%{_gtkdocdir}
%endif

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post
/sbin/ldconfig
%update_mime_database

%postun
/sbin/ldconfig
%update_mime_database

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS NEWS README
%attr(755,root,root) %{_libdir}/libmirage.so.*.*.*
%ghost %{_libdir}/libmirage.so.12
%dir %{_libdir}/libmirage-3.3
%attr(755,root,root) %{_libdir}/libmirage-3.3/*.so
%{_datadir}/mime/packages/libmirage-*.xml
%{_libdir}/girepository-1.0/Mirage-3.2.typelib

%files devel
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libmirage.so
%{_includedir}/libmirage-3.3
%{_pkgconfigdir}/libmirage.pc
%{_datadir}/gir-1.0/Mirage-3.2.gir
%{_datadir}/vala/vapi/libmirage.*

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gtkdocdir}/libmirage
%endif
