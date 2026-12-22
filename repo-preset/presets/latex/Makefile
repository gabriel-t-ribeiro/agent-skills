NAME := report
OUTDIR := output

.PHONY: build clean clean-all

build:
	@mkdir -p $(OUTDIR)
	latexmk -pdf -interaction=nonstopmode -synctex=1 -outdir=$(OUTDIR) -jobname=$(NAME) main.tex

clean:
	rm -f $(OUTDIR)/*.aux $(OUTDIR)/*.log $(OUTDIR)/*.fls $(OUTDIR)/*.fdb_latexmk $(OUTDIR)/*.synctex.gz $(OUTDIR)/*.out $(OUTDIR)/*.toc $(OUTDIR)/*.bbl $(OUTDIR)/*.blg $(OUTDIR)/*.lof $(OUTDIR)/*.lot $(OUTDIR)/*.nav $(OUTDIR)/*.snm $(OUTDIR)/*.vrb

clean-all:
	rm -rf $(OUTDIR)
