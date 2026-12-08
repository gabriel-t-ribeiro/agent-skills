TYPST := $(shell command -v typst 2>/dev/null || find "$$HOME/.vscode/extensions" -name typst -type f 2>/dev/null | head -n 1)
NAME := report

.PHONY: build watch clean

build:
	@mkdir -p output
	$(TYPST) compile main.typ output/$(NAME).pdf

watch:
	@mkdir -p output
	$(TYPST) watch main.typ output/$(NAME).pdf

clean:
	rm -rf output
