.PHONY: build clean

build:
	latexmk -pdf -interaction=nonstopmode -synctex=1 main.tex

clean:
	latexmk -C
	rm -f *.aux *.log *.fls *.fdb_latexmk *.synctex.gz *.out *.toc *.bbl *.blg
