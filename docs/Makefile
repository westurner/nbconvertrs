# Minimal makefile for Sphinx documentation built with sphinxdocrs

SPHINXOPTS    ?=
SPHINXBUILD   ?= SPHINXDOCRS_NATIVE=1 cargo run --manifest-path ../../../../../Cargo.toml -p sphinxdocrs --bin sphinx-build-rs --
SOURCEDIR     = .
BUILDDIR      = _build

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile

%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
