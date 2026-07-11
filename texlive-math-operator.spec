%global tl_name math-operator
%global tl_revision 76273

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.3a
Release:	%{tl_revision}.1
Summary:	Predefined and new math operators
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/math-operator
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/math-operator.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/math-operator.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/math-operator.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package defines control sequences for roughly one hundred and fifty
math operators, including special functions, probability distributions,
pure mathematical constructions, and a variant of \overline. The package
also provides an interface for users to define new math operators
similar to the amsopn package. New operators can be medium or bold
weight, and they may be declared as \mathord or \mathop subformulas.

