# reuteras.com: Pelican site with the inlined Flex theme (theme/).
# Dependencies are pinned in uv.lock: `uv sync --locked` (stops if it is out of date).
# `uv run --frozen` then runs from that environment without syncing again.

PELICAN = uv run --frozen pelican
INPUTDIR = content
OUTPUTDIR = blog

.PHONY: help html serve devserver publish linkbacks clean

help:
	@echo 'make html        build with pelicanconf.py (local URLs)'
	@echo 'make serve       serve blog/ on http://localhost:8000'
	@echo 'make devserver   rebuild on change and serve'
	@echo 'make publish     production build plus the Pagefind search index'
	@echo '                 (what Cloudflare runs)'
	@echo 'make linkbacks   publish build that also sends pingbacks/webmentions;'
	@echo '                 run locally only, it keeps what was sent in cache/'
	@echo 'make clean       remove blog/'

html:
	$(PELICAN) $(INPUTDIR) -o $(OUTPUTDIR) -s pelicanconf.py

serve:
	$(PELICAN) -l $(INPUTDIR) -o $(OUTPUTDIR) -s pelicanconf.py

devserver:
	$(PELICAN) -lr $(INPUTDIR) -o $(OUTPUTDIR) -s pelicanconf.py

publish:
	$(PELICAN) $(INPUTDIR) -o $(OUTPUTDIR) -s publishconf.py
	uv run --frozen python -m pagefind --site $(OUTPUTDIR)

linkbacks:
	LINKBACKS=1 $(MAKE) publish

clean:
	rm -rf $(OUTPUTDIR)
