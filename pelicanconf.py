from datetime import datetime

AUTHOR = 'Peter Reuterås'
AUTHOR_LOCATION = "Stockholm"
AUTHOR_COUNTRY = "Sweden"
AUTHOR_EMAIL = "peter@reuteras.net"
SITENAME = 'Peter Reuterås'
SITEURL = 'https://reuteras.com'
SITEDOMAIN= 'reuteras.com'
THEME = 'theme'  # Flex (MIT, theme/LICENSE), inlined and modified
SITEDESCRIPTION = 'Thoughts on random things.'
SITETITLE = 'Thoughts on random things'
SITESUBTITLE = "."
SITELOGO = SITEURL + "/images/profile_2023.jpg"

PATH = 'content'
OUTPUT_PATH = "blog/"
ARTICLE_URL = 'posts/{date:%Y}/{date:%b}/{date:%d}/{slug}/'
ARTICLE_SAVE_AS = 'posts/{date:%Y}/{date:%b}/{date:%d}/{slug}/index.html'
PAGE_URL = 'pages/{slug}/'
PAGE_SAVE_AS = 'pages/{slug}/index.html'
STATIC_PATHS = ['images', 'extras']

EXTRA_PATH_METADATA = {
    'extras/ai.txt': {'path': '.well-known/ai.txt'},
    'extras/android-chrome-192x192.png': {'path': 'android-chrome-192x192.png'},
    'extras/apple-touch-icon.png': {'path': 'apple-touch-icon.png'},
    'extras/dnt': {'path': '.well-known/dnt'},
    'extras/dnt-policy.txt': {'path': '.well-known/dnt-policy.txt'},
    'extras/favicon.ico': {'path': 'favicon.ico'},
    'extras/favicon-16x16.png': {'path': 'favicon-16x16.png'},
    'extras/favicon-32x32.png': {'path': 'favicon-32x32.png'},
    'extras/humans.txt': {'path': 'humans.txt'},
    'extras/index.txt': {'path': 'files/index.html'},
    'extras/indieweb.txt': {'path': 'indieweb.txt'},
    # OpenPGP Web Key Directory: peter@ and security@ (see README.md)
    'extras/openpgpkey/policy': {'path': '.well-known/openpgpkey/policy'},
    'extras/openpgpkey/hu/jqbz8wys6j5irhca8bp4qm64b9ii5eyi': {
        'path': '.well-known/openpgpkey/hu/jqbz8wys6j5irhca8bp4qm64b9ii5eyi',
    },
    'extras/openpgpkey/hu/t5s8ztdbon8yzntexy6oz5y48etqsnbb': {
        'path': '.well-known/openpgpkey/hu/t5s8ztdbon8yzntexy6oz5y48etqsnbb',
    },
    'extras/overcast.opml': {'path': 'files/overcast.opml'},
    'extras/pgp-key.txt': {'path': 'pgp-key.txt'},
    'extras/pubvendors.json': {'path': '.well-known/pubvendors.json'},
    'extras/robots.txt': {'path': 'robots.txt'},
    'extras/security.txt': {'path': '.well-known/security.txt'},
    'extras/site.webmanifest': {'path': 'site.webmanifest'},
    'extras/webfinger': {'path': '.well-known/webfinger'},
    # Cloudflare: response headers and redirects
    'extras/_headers': {'path': '_headers'},
    'extras/_redirects': {'path': '_redirects'},
    'extras/wk-indieweb.txt': {'path': '.well-known/indieweb.txt'},
}

PGP_KEY = "pgp-key.txt"

TIMEZONE = 'Europe/Stockholm'

THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True
BROWSER_COLOR = "#333"
PYGMENTS_STYLE = "monokai"

MAIN_MENU = True

I18N_TEMPLATES_LANG = "en"
DEFAULT_LANG = "en"
OG_LOCALE = "en_US"
LOCALE = "en_US"
# Plugins are listed explicitly: Pelican would otherwise load every installed
# namespace plugin, linkbacks included (publishconf.py adds it on request).
PLUGINS = []

# Site search with Pagefind: the index (pagefind/) is built after Pelican by
# `make publish`; the theme shows the search box when this is set.
SEARCH = True
DATE_FORMATS = {
    "en": "%Y-%m-%d",
}
DEFAULT_CATEGORY = "Blog"

ROBOTS = "index, follow, noai, noimageai, nosnippet, noimageindex"
HOME_HIDE_TAGS = True

WEBMENTION = False
WEBMENTION_URL = "https://webmention.io/reuteras.com/webmention"
PINGBACK_URL = "https://webmention.io/reuteras.com/xmlrpc"

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (
    ('python.org', 'https://www.python.org/'),
    ('neovim.io', 'https://neovim.io'),
)

CC_LICENSE = {
    "name": "Creative Commons Attribution-ShareAlike 4.0 International License",
    "version": "4.0",
    "slug": "by-sa",
    "icon": False,
    "language": "en_US",
}

COPYRIGHT_YEAR = datetime.now().astimezone().year
COPYRIGHT_NAME = 'Peter Reuterås'

# Social widget
SOCIAL = (
    ("github", "https://github.com/reuteras"),
    ("mastodon", "https://infosec.exchange/@reuteras_peter"),
    ("rss", "/feeds/all.atom.xml"),
)

MASTODON = "@reuteras_peter@infosec.exchange"

MENUITEMS = (
    ("Archives", "/archives.html"),
    ("Categories", "/categories.html"),
    ("Tags", "/tags.html"),
)

USE_GOOGLE_FONTS = False
DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True
