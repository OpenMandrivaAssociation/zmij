%define major 1
%define libname %mklibname %{name} %{major}
%define devname %mklibname -d %{name}
%define _empty_manifest_terminate_build 0

Name:		zmij
Version:	1.2
Release:	1
Summary:	Fast floating-point to decimal conversion
Group:		System/Libraries
License:	MIT
URL:		https://github.com/vitaut/zmij
Source0:	https://github.com/vitaut/zmij/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz
# Clang rejects the unbounded constexpr arrays. Same change as
# https://github.com/vitaut/zmij/commit/5b87a80c60
Patch0:		zmij-explicit-array-sizes.patch
Patch1:		zmij-soname.patch

BuildRequires:	cmake
BuildSystem:	cmake
BuildOption:	-DBUILD_SHARED_LIBS=ON
BuildOption:	-DZMIJ_TEST=OFF
BuildOption:	-DZMIJ_EXAMPLE=OFF

%description
zmij converts floating-point numbers to decimal strings.

%package -n %{libname}
Summary:	Shared library for zmij
Group:		System/Libraries

%description -n %{libname}
Shared library for zmij.

%package -n %{devname}
Summary:	Development files for zmij
Group:		Development/C++
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
Headers and the CMake package for zmij. The imported target is zmij::zmij.

%files -n %{libname}
%license LICENSE
%{_libdir}/libzmij.so.%{major}*

%files -n %{devname}
%{_includedir}/zmij.h
%{_includedir}/zmij-to-chars.h
%{_libdir}/libzmij.so
%{_libdir}/cmake/zmij/
