# Search (CS50W Project 0)

A front-end clone of Google Search built for Harvard CS50W (Web Programming with Python and JavaScript), implementing standard search, image search, and advanced search interfaces with plain HTML and CSS.

## Pages & Structure

- `index.html`: Standard Google Search interface with navigation to Images and Advanced Search, a centered pill-shaped query bar, **Google Search** submit button, and **I'm Feeling Lucky** (`btnI`) button.
- `image.html`: Google Image Search interface submitting queries to `https://www.google.com/search` with `tbm=isch`.
- `advanced.html`: Advanced Search form supporting `as_q` (all these words), `as_epq` (exact word or phrase), `as_oq` (any of these words), and `as_eq` (none of these words), with a blue primary submit button and aligned labels.
- `styles.css`: Shared styling for top and bottom navigation bars, centered search container, focus states, hover shadows, and Advanced Search layout.

## Usage

No build step or server is required:

1. Open `index.html`, `image.html`, or `advanced.html` directly in a browser, or serve the folder with a local static server (e.g., `python -m http.server 8000`).
2. Enter a query and submit to redirect to Google Search.

## Assets & Notes

- Local image assets referenced by the templates (`google.png`, `google_image.png`, `voice.png`) are expected alongside the HTML files; `image.html` also includes an `alt` attribute fix recommendation if you polish markup further (`voice.png` currently omits `alt`).
- Google Material Symbols (`Material Symbols Outlined`) is loaded from Google Fonts, so an internet connection is needed for the magnifying-glass icon.
- Because Google periodically changes external query parameters and redirect behavior, `btnI` or `tbm=isch` results can vary depending on region and browser handling.
```[cite: 1, 2, 3, 4]