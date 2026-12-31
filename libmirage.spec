#
# Conditional build:
%bcond_without	apidocs		# gtk-doc API documentation
#
Summary:	CD-ROM image access library
Summary(pl.UTF-8):	Biblioteka do obsługi obrazów CD-ROM
Name:		libmirage
Version:	3.3.3
Release:	2
License:	GPL v2+
Group:		Libraries
Source0:	https://downloads.sourceforge.net/cdemu/%{name}-%{version}.tar.xz
# Source0-md5:	b01eb887ead1c8bbc680f244761673d3
URL:		https://cdemu.sourceforge.io/
BuildRequires:	bzip2-devel >= 1.0.0
BuildRequires:	cmake >= 3.16
BuildRequires:	gettext-tools >= 0.15
BuildRequires:	glib2-devel >= 1:2.58
BuildRequires:	gobject-introspection-devel >= 1.42.0
%{?with_apidocs:BuildRequires:	gtk-doc >= 1.4}
BuildRequires:	intltool >= 0.21
BuildRequires:	libchdr-devel >= 0.2
BuildRequires:	libgcrypt-devel
BuildRequires:	libsamplerate-devel >= 0.1.0
BuildRequires:	libsndfile-devel >= 1.0.0
BuildRequires:	pkgconfig >= 1:0.16
BuildRequires:	rpmbuild(macros) >= 2.047
BuildRequires:	vala
BuildRequires:	xz-devel >= 5.0.0
BuildRequires:	zlib-devel >= 1.2.4
Requires(post,postun):	/sbin/ldconfig
Requires(post,postun):	shared-mime-info
Requires:	bzip2%{?_isa} >= 1.0.0
Requires:	glib2%{?_isa} >= 1:2.58
Requires:	libchdr%{?_isa} >= 0.2
Requires:	xz-libs%{?_isa} >= 5.0.0
Requires:	zlib%{?_isa} >= 1.2.4
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
CD-ROM image access library.

%description -l pl.UTF-8
Biblioteka do obsługi obrazów CD-ROM.

%package devel
Summary:	libmirage development package
Summary(pl.UTF-8):	libmirage - część dla programistów
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	glib2-devel%{?_isa} >= 1:2.58

%description devel
Header files, GObject Introspection data and Vala API for libmirage.

%description devel -l pl.UTF-8
Pliki nagłówkowe, dane GObject Introspection i API dla języka Vala
do biblioteki libmirage.

%package -n vala-libmirage
Summary:	Vala API for libmirage library
Summary(pl.UTF-8):	API języka Vala do biblioteki libmirage
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}
Requires:	vala
BuildArch:	noarch

%description -n vala-libmirage
Vala API for libmirage library.

%description -n vala-libmirage -l pl.UTF-8
API języka Vala do biblioteki libmirage.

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
%cmake -B build \
	-DGTKDOC_ENABLED=%{__ON_OFF apidocs} \
	-DPOST_INSTALL_HOOKS=OFF

%{__make} -C build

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
%{_libdir}/libmirage.so.*.*.*
%ghost %{_libdir}/libmirage.so.12
%{_libdir}/girepository-1.0/Mirage-3.2.typelib
%dir %{_libdir}/libmirage-3.3
%{_libdir}/libmirage-3.3/filter-*.so
%{_libdir}/libmirage-3.3/image-*.so
%{_datadir}/mime/packages/libmirage-*.xml

%files devel
%defattr(644,root,root,755)
%{_libdir}/libmirage.so
%{_includedir}/libmirage-3.3
%{_datadir}/gir-1.0/Mirage-3.2.gir
%{_pkgconfigdir}/libmirage.pc

%files -n vala-libmirage
%defattr(644,root,root,755)
%{_datadir}/vala/vapi/libmirage.vapi

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gtkdocdir}/libmirage
%endif
