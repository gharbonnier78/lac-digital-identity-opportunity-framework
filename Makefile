SHELL := /bin/bash
VERSION := 0.1.0
PAPER := lac-digital-identity-opportunity-framework-v$(VERSION)

.PHONY: all validate tables paper clean package

all: validate paper

validate:
	python scripts/validate_data.py

tables:
	python scripts/export_latex_tables.py

paper: tables
	mkdir -p dist
	cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
	cp paper/main.pdf dist/$(PAPER).pdf

clean:
	cd paper && latexmk -C main.tex || true
	rm -f dist/$(PAPER).pdf

package: all
	cd .. && zip -r $(PAPER)-github-package.zip $$(basename $(CURDIR)) \
		-x '*/.git/*' '*/__pycache__/*' '*/paper/*.aux' '*/paper/*.log' \
		'*/paper/*.fls' '*/paper/*.fdb_latexmk' '*/paper/*.out' '*/paper/*.bbl' '*/paper/*.blg'
