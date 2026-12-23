# Wiki — CS50W Project 1

A Django-based Markdown encyclopedia built for Harvard CS50W (Web Programming with Python and JavaScript). Entries are stored as Markdown files and rendered to HTML using `markdown2`.

## Features Implemented

- **Index & Entry Views**: Lists encyclopedia entries and renders individual pages at `wiki/<title>/`, normalizing case via redirect to lowercase slugs.
- **Markdown Rendering**: Converts stored Markdown entries to HTML using `markdown2` (`mk_to_html`).
- **Search**: Handles `POST` queries to `wiki/search`—redirecting to an exact case-insensitive match or listing substring matches (with a not-found fallback).
- **Create Page**: Supports viewing and submitting new entries at `wiki/newpage`, rejecting duplicates (case-insensitive) via `exist.html`.
- **Edit & Save**: Loads existing Markdown into `edit.html` (`wiki/edit`) and persists updates via `util.save_entry` (`wiki/save`).
- **Random Entry**: Selects a random entry with `random.choice` at `wiki/random_entry`.

## Routes

| Path | View | Purpose |
| :--- | :--- | :--- |
| `wiki/` | `views.index` | Encyclopedia home page |
| `wiki/<str:title>/` | `views.entry` | Entry detail view |
| `wiki/search` | `views.search` | Exact or substring search |
| `wiki/newpage` | `views.newpage` | Create a new entry |
| `wiki/edit` | `views.edit` | Edit an existing entry |
| `wiki/save` | `views.save` | Persist entry edits |
| `wiki/random_entry` | `views.random_entry` | Jump to a random entry |

## Setup & Run

1. Install dependencies (including Django and `markdown2`) from the repository's `requirements.txt`.
2. From the project root (`manage.py` directory), apply migrations:
   ```bash
   python manage.py migrate