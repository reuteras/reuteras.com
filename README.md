# reuteras.com

<img src="assets/logo.png" alt="reuteras.com icon" width="96">

Source of [reuteras.com](https://reuteras.com): a [Pelican](https://getpelican.com)
site with a modified [Flex](https://github.com/alexandrevicenzi/Flex) theme
(MIT, see `theme/LICENSE`) kept in `theme/`, and
[Pagefind](https://pagefind.app) for site search. Hosted on Cloudflare Workers
(static files only, no code).

## Layout

- `content/`: articles, pages, images and `extras/` (copied to fixed paths by
  `EXTRA_PATH_METADATA` in `pelicanconf.py`, among them `.well-known/*` and
  Cloudflare's `_headers` and `_redirects`)
- `content/extras/security.txt` is PGP-signed and served as
  `/.well-known/security.txt`. It expires 2027-12-23: before then, update
  `Expires`, sign it again and copy it to
  [static-sites](https://github.com/reuteras/static-sites). Cloudflare's
  managed security.txt is off on purpose, because it can't serve a signed
  file. Ignore the "Security.txt not configured" insight.
- `content/extras/openpgpkey/` is the OpenPGP Web Key Directory for
  `peter@reuteras.com` and `security@reuteras.com`, served under
  `/.well-known/openpgpkey/`. When the key changes, export it again, both there
  and to `content/extras/pgp-key.txt`:

  ```sh
  PGP_ID=AD76F38C807C6FACAA6199F64CBEAB69E35E1833
  gpg --armor --export-options export-minimal --export $PGP_ID \
    > content/extras/pgp-key.txt
  gpg --export-options export-minimal \
    --export-filter 'keep-uid=mbox = peter@reuteras.com' --export $PGP_ID \
    > content/extras/openpgpkey/hu/jqbz8wys6j5irhca8bp4qm64b9ii5eyi
  gpg --export-options export-minimal \
    --export-filter 'keep-uid=mbox = security@reuteras.com' --export $PGP_ID \
    > content/extras/openpgpkey/hu/t5s8ztdbon8yzntexy6oz5y48etqsnbb
  ```

- `theme/`: templates and static files of the theme
- `pelicanconf.py`: all settings; `publishconf.py`: production overrides
  (feeds, absolute URLs, optional linkbacks)

## Build

`pyproject.toml` gives lower bounds (`>=`); the exact versions are pinned in
`uv.lock`. uv only resolves releases older than 7 days (`exclude-newer` in
`pyproject.toml`).

```bash
uv sync --locked
make html        # development build in blog/
make serve       # http://localhost:8000
make publish     # production build plus the search index (blog/pagefind/)
```

Search only works after `make publish`: the index is built by Pagefind from
the generated HTML, only from articles and visible pages (`data-pagefind-body`).

## Cloudflare Workers

`wrangler.jsonc` has the Worker's settings. In the dashboard (the Worker →
Settings → Build):

- Worker name: `reuteras-com`
- Production branch: `main`, builds for other branches off
- Root directory: `/` (`wrangler.jsonc` points to the output in `blog/`)
- Build command: `uv sync --locked && make publish` (uv is in the build image,
  Python comes from `.python-version`)
- Deploy command: `npx wrangler deploy` (the default)
- `www.reuteras.com` and `web.reuteras.com`: Cloudflare redirect rule to
  `https://reuteras.com` (a `_redirects` file cannot match a host)

## Linkbacks

The linkbacks plugin sends pingbacks and webmentions to the sites an article
links to, and records what it has sent in `cache/` (not in git). It is
therefore not part of the Cloudflare build. After publishing a new article,
run it locally:

```bash
make linkbacks
```

## Checks

```bash
pre-commit run --all-files
```
