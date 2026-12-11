project = 'nbconvertrs'
copyright = '2026, DSport contributors'
author = 'DSport contributors'

extensions = []
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
source_suffix = {'.md': 'myst'}
html_theme = 'alabaster'

man_pages = [
    ('cli', 'nbconvertrs-cli', 'Nbconvertrs CLI reference', [author], 1),
    ('nbconvertrs', 'nbconvertrs', 'Transform Markdown, scripts, and Jupyter notebooks', [author], 1),
]
