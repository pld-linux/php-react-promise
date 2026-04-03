%define		pkgname	promise
Summary:	A lightweight implementation of CommonJS Promises/A for PHP
Name:		php-react-%{pkgname}
Version:	3.3.0
Release:	1
License:	MIT
Group:		Development/Libraries
Source0:	https://github.com/reactphp/promise/archive/v%{version}/%{pkgname}-%{version}.tar.gz
# Source0-md5:	4a14ce7a4ae7e3e46942aea215427668
URL:		https://github.com/reactphp/promise
Requires:	php(core) >= 7.1.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A lightweight implementation of CommonJS Promises/A for PHP.

%prep
%setup -q -n %{pkgname}-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/React/Promise
cp -a src/* $RPM_BUILD_ROOT%{php_data_dir}/React/Promise

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md README.md LICENSE
%dir %{php_data_dir}/React
%{php_data_dir}/React/Promise
