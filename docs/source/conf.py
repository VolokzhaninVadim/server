# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'server'
copyright = '2025, Volokzhanin Vadim'
author = 'Volokzhanin Vadim'
release = '0.0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.intersphinx',
    'sphinxcontrib.plantuml',
    'sphinx.ext.autodoc',
    'sphinx.ext.doctest',
    'sphinx_markdown_builder',
    'sphinx.ext.napoleon',
    'sphinx.ext.autosectionlabel',
    'sphinx.ext.coverage',
    'sphinx.ext.mathjax',
    'sphinx.ext.ifconfig',
    'sphinx.ext.viewcode',
    'sphinx.ext.githubpages',
    'sphinx_togglebutton',
    'myst_parser',
    'sphinx_math_dollar',
    'sphinxcontrib.mermaid'
]

templates_path = ['_templates']
exclude_patterns = [
    'build/*'
]

import os
import shutil

# PlantUML: use system plantuml if available, otherwise fallback to local jar
_plantuml_path = shutil.which('plantuml')
if _plantuml_path:
    plantuml = [_plantuml_path]
elif os.path.exists('/home/volokzhanin/.java/plantuml.jar'):
    plantuml = ['java', '-jar', '/home/volokzhanin/.java/plantuml.jar']
else:
    # Fallback: try to find plantuml.jar in common locations
    plantuml = ['plantuml']

language = 'ru'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_sidebars = {
    '**': ['globaltoc.html', 'sourcelink.html', 'searchbox.html'],
    'using/windows': ['windowssidebar.html', 'searchbox.html'],
}
html_theme = 'sphinx_rtd_theme'
plantuml_output_format = 'svg_img'
html_static_path = ['_static']
html_extra_path = ['../_images']
html_css_files = ['custom.css']
markdown_uri_doc_suffix = ".html"
pygments_style = 'sphinx'
source_suffix = ['.rst', '.md']
myst_heading_anchors = 4
html_js_files = [
   'js/mermaid.js'
]
mermaid_version = "11.12.1"
mermaid_d3_zoom = True
mermaid_output_format = 'raw'
mathjax3_config = {
  "tex": {
    "inlineMath": [['\\(', '\\)']],
    "displayMath": [["\\[", "\\]"]],
  }
}