"""
build.py — nationalcourier.pk orchestrator

Run from the build/ directory:    python3 build.py
Output appears under ../output/.

Phase wiring:
  - Phase 1 (Run 1.1, this file): scaffold, copy static assets, write a
    placeholder index.html so the directory tree validates.
  - Phase 2 (Run 2.1+): import templates.py and content/<pid>.py modules to
    render real pages. This file gets a render_all() expansion.
  - Phase 12 (Run 12.1): sitemap.xml, robots.txt, _redirects, _headers, audit.

LESSON-6 ENFORCEMENT: when render_all() lands in Run 2.1, every page
write must `assert PAGES[pid]['h1'] == expected_h1` before writing.
"""

import os
import shutil
import sys
from pathlib import Path

# Make this script runnable from any cwd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from config import (
    SITE,
    PAGES,
    CATEGORIES,
    PBN_BACKLINKS,
    WORD_COUNTS,
    AUDIT_THRESHOLDS,
    total_indexable_pages,
    pages_in_category,
    get_url,
)

# Paths
BUILD_DIR = HERE
PROJECT_DIR = HERE.parent
OUTPUT_DIR = PROJECT_DIR / 'output'
CONTENT_DIR = PROJECT_DIR / 'content'
CSS_DIR = OUTPUT_DIR / 'css'
JS_DIR = OUTPUT_DIR / 'js'


# =============================================================================
# DIRECTORY SCAFFOLDING
# =============================================================================

def ensure_dirs():
    """Create all directories required for the build."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CSS_DIR.mkdir(parents=True, exist_ok=True)
    JS_DIR.mkdir(parents=True, exist_ok=True)
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)

    # Pre-create every page directory so the structure is visible/auditable
    created = 0
    for pid, data in PAGES.items():
        slug = data['slug']
        if data.get('is_homepage'):
            continue
        if data.get('is_404'):
            continue
        # slug like "/jazz-call-packages/" → directory "jazz-call-packages"
        dir_name = slug.strip('/')
        if not dir_name:
            continue
        page_dir = OUTPUT_DIR / dir_name
        page_dir.mkdir(parents=True, exist_ok=True)
        created += 1
    return created


# =============================================================================
# PHASE 1.1 STUB: Write placeholder index.html files
#
# Each page gets a marker file so the structure is verifiable, the URL space
# is reserved, and we can audit the scaffold before Run 2.1 generates real
# templated content.
# =============================================================================

PLACEHOLDER_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex">
<meta name="x-build-placeholder" content="phase-1.1">
<style>body{{font:14px system-ui;padding:24px;color:#333;max-width:680px;margin:auto}}h1{{color:#111}}</style>
</head>
<body>
<h1>{h1}</h1>
<p><strong>PID:</strong> <code>{pid}</code></p>
<p><strong>Category:</strong> {category}</p>
<p><strong>Slug:</strong> <code>{slug}</code></p>
<p><em>Placeholder. Real content lands in Run 2.1+.</em></p>
</body>
</html>
"""


def write_placeholders():
    """Write a small placeholder index.html for every page. Replaced in Run 2.1+."""
    written = 0
    for pid, data in PAGES.items():
        if data.get('is_404'):
            target = OUTPUT_DIR / '404.html'
        elif data.get('is_homepage'):
            target = OUTPUT_DIR / 'index.html'
        else:
            dir_name = data['slug'].strip('/')
            target = OUTPUT_DIR / dir_name / 'index.html'

        # LESSON-6 enforcement preview: assert PID→H1 mapping before write
        assert data['h1'], f"Missing H1 for {pid}"

        html = PLACEHOLDER_TEMPLATE.format(
            pid=pid,
            title=data['h1'][:58],
            h1=data['h1'],
            slug=data['slug'],
            category=data.get('category', '—'),
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding='utf-8')
        written += 1
    return written


# =============================================================================
# REPORTING
# =============================================================================

def print_report(dirs_created, pages_written):
    line = '─' * 60
    print(line)
    print(f"BUILD COMPLETE — {SITE['name']} ({SITE['domain']})")
    print(line)
    print(f"Phase:           1.1 (Foundation scaffold)")
    print(f"Design:          {SITE['design_direction']}")
    print(f"Content DNA:     {SITE['content_dna']}")
    print(f"Output:          {OUTPUT_DIR}")
    print()
    print(f"Page directories created:  {dirs_created}")
    print(f"Placeholder pages written: {pages_written}")
    print(f"Total in sitemap:          {total_indexable_pages()}")
    print()
    print("Pages by category:")
    for cat, info in CATEGORIES.items():
        if cat == 'homepage':
            continue
        n = len(pages_in_category(cat))
        print(f"  {cat:14s}  {info['label']:25s}  {n:3d}")
    print()
    print(f"CSS:  {CSS_DIR / 'style.css'}  ({(CSS_DIR / 'style.css').stat().st_size:,} bytes)")
    print(f"JS:   {JS_DIR / 'main.js'}  ({(JS_DIR / 'main.js').stat().st_size:,} bytes)")
    print()
    print("NEXT: Run 2.1 — templates.py (head, schema, nav, footer, Myths Box,")
    print("       Myth-Bust pattern, FAQ accordion, breadcrumbs, calc wrapper)")
    print(line)


# =============================================================================
# MAIN
# =============================================================================

def main():
    print(f"Building {SITE['name']} → {OUTPUT_DIR}")
    print()
    dirs_created = ensure_dirs()
    pages_written = write_placeholders()
    print_report(dirs_created, pages_written)


if __name__ == '__main__':
    main()
