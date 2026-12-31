AUTHOR = 'Justice Suh'
SITENAME = 'Justice Suh'
SITEURL = ''

THEME = 'theme'

PATH = 'content'
OUTPUT_PATH = 'output'

TIMEZONE = 'America/New_York'
DEFAULT_LANG = 'en'

USE_FOLDER_AS_CATEGORY = True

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
