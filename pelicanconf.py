AUTHOR = 'Justice Suh'
SITENAME = 'Justice Suh'
SITEURL = ''

THEME = 'theme'

PATH = 'content'
OUTPUT_PATH = 'output'

TIMEZONE = 'America/New_York'
DEFAULT_LANG = 'en'

EXTRA_PATH_METADATA = {
    'news': {'save_as': '', 'url': ''},
    'projects': {'save_as': '', 'url': ''},
}

ARCHIVES_SAVE_AS = ''
AUTHOR_SAVE_AS = ''
AUTHORS_SAVE_AS = ''
TAGS_SAVE_AS = ''

FEED_ALL_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None

ARTICLE_URL = '{category}/{slug}/'
ARTICLE_SAVE_AS = '{category}/{slug}/index.html'

CATEGORY_URL = '{slug}/'
CATEGORY_SAVE_AS = '{slug}/index.html'

PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'

NAV_ITEMS = [
    ('Writing', 'writing/'),
    ('Projects', 'projects/'),
    ('News', 'news/'),
]
