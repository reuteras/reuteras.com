# Production settings: `make publish` (Cloudflare Pages runs the same).
# Everything in pelicanconf.py, then the overrides below.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *

SITEURL = "https://reuteras.com"
RELATIVE_URLS = False

# Feeds: pelicanconf.py turns them off for development. These are Pelican's
# defaults, i.e. the feeds the site has served so far.
FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"
TRANSLATION_FEED_ATOM = "feeds/all-{lang}.atom.xml"
AUTHOR_FEED_ATOM = "feeds/{slug}.atom.xml"
AUTHOR_FEED_RSS = "feeds/{slug}.rss.xml"

DELETE_OUTPUT_DIRECTORY = True

# Linkbacks (pingbacks and webmentions to the sites an article links to) only
# with LINKBACKS=1, i.e. `make linkbacks` on a machine that keeps cache/. What
# has been sent is recorded in cache/, which is not in git: a CI build would
# send them all again on every build.
if os.environ.get("LINKBACKS") == "1":
    PLUGINS = ["pelican.plugins.linkbacks"]
    LINKBACKS_CERT_VERIFY = True
