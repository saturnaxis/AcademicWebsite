"""Approved Research landing constraints; authority: Design/DESIGN_PRINCIPLES.md.
Do not change values to make an implementation pass without author approval.
"""
RESEARCH_SECTIONS = ('research-themes', 'research-opportunities', 'featured-research', 'research-constellation', 'research-resources')
SECTION_LABELS = ('Research themes', 'Research opportunities', 'Featured research',
                  'Heart of the Lion', 'Software and resources')
CONTENTS_BREAKPOINT = 900
CONTENTS_WIDTH = 180
WIZARD_WIDTH = 220
WIZARD_MOBILE_WIDTH = 180
WIZARD_BREAKPOINT = 600
RESEARCH_THEME_COUNT = 6
FEATURED_COUNT = 3
MIN_TARGET_PX = 44
RESEARCH_BODY_PX = 18
RESEARCH_GRID = ((600, 1), (900, 2), (None, 3))
# In-depth Scientific Postcard: one study per row; its own width sets its columns.
POSTCARD_COLUMNS_MIN = 640
FIGURE_MIN_PX = 720  # Enlarged figures scroll on phones instead of shrinking their axes.
FIGURE_WIDE_MIN_PX = 420  # From 850px wide, square and tall figures fit the window instead of losing an axis.
VIDEO_MIN_PX = 200  # Smallest player YouTube supports.
# Theme pages: studies first. Groups without entries are omitted.
THEME_SECTIONS = ('Browse studies', 'Software and projects', 'Research guides and methods', 'Related themes')
STUDY_FILTER_MIN = 6  # Search and filters appear from this many studies.
POSTCARD_WORDS = {'headline': (6, 14), 'overview': (60, 90), 'finding': (25, 45)}
VIEWPORTS = ((1440,900),(768,1024),(390,844),(320,568))
VIEWPORT_WIDTHS = tuple(w for w, _ in VIEWPORTS)
THEMES = ('light', 'dark')

# Source-level contracts: exact shared selectors, not a CSS rendering engine.
GRID_SELECTOR = '.research-landing #research-themes .research-grid'
TARGET_SELECTORS = ('.button', '.header #theme-toggle', '.header .nav-contact', '.fold>summary',
                    '.postcard-links a', '.research-sidebar nav a',
                    '.research-landing #research-themes h3 a',
                    '.study-index a', '.related-themes a', '#research-explorer>summary', '.explorer-lane a', '#explorer-connected a', '.research-contents a', '.research-contents button', '.research-opportunity-actions a',
                    '.research-opportunity-actions button', '.record-links a', '.record-index a', '.record-papers a', '.paper-profiles a', '.carousel-steps button', '.course-book a')
# Homepage order, its newest media cards, and media cards in view: (widest window, cards).
NEWEST_MEDIA = 9
HOME_SECTIONS = ('home', 'projects', 'in-the-media', 'recent-activity')
# What every game card states, in this order. A large download is added at the end.
GAME_FACTS = ('Explore', 'Play on', 'Ready now')
# Widest game popup: (window from, share of the window, limit), and its reading size there.
GAME_POPUP = (601, .92, 1120)
GAME_TEXT_PX = 18
# Game tiles on the Games page: narrowest width with the picture on top, gap, and the greatest height on (phones, wider windows) with one sentence.
# Project tiles: the side of the square cover up to 600px wide and above it, and the greatest height of a tile, also in a wide system font.
PROJECT_COVER = (80, 112)
PROJECT_TILE_HEIGHT = (380, 330)
GAME_TILE = (230, 14)
GAME_TILE_HEIGHT = (400, 530)
MEDIA_IN_VIEW = ((640, 1), (1000, 2), (None, 3))

SHARED_TARGETS = ('.header nav a', '.header nav button', '.footer-inner a', '.footer-inner button', '.close')

def research_columns(width):
    return next(cols for limit, cols in RESEARCH_GRID if limit is None or width <= limit)
# Every postcard ends with one action bar. Only available actions appear, always in this order.
POSTCARD_ACTIONS = ('View', 'arXiv', 'Journal', 'Main figure', 'Figures', 'YouTube', 'Simulation', 'Video', 'SciX', 'GitHub',
                    'Audio overview', 'Cite')
# Phones (v0.7.03): up to this width the menu is one button, sections under .fold start closed, and the header is no higher.
MENU_BREAKPOINT = 600
HEADER_PHONE_PX = 90
# One look (v0.7.01): title sizes as (least, share of the window, most) in px, the smallest text, and the fill of a main button.
PAGE_TITLE = (32, .04, 48)
SECTION_TITLE = (25.6, .026, 32)
GROUP_TITLE_PX = 22.4
LEAST_TEXT_PX = 14
MAIN_BUTTON = {'light': 'rgb(23, 75, 136)', 'dark': 'rgb(47, 86, 136)'}
# Bands (v0.8.03): the tint behind every other section of the two long pages, by the title of the section. No other page has any.
BAND = {'light': 'rgb(233, 240, 247)', 'dark': 'rgb(43, 66, 92)'}
BANDS = {'research/': ('Explore my research', 'Featured research', 'Research software and resources'),
         'teaching/': ('East Texas A&M University', 'University of Nebraska at Kearney')}
