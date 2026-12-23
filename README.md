# CS50W — Web Programming with Python and JavaScript

Solutions for four Harvard CS50W projects, organized as a single repository.

## Projects

| Project | Stack | Highlights |
| :--- | :--- | :--- |
| [search](./search) | HTML, CSS | Google Search, Image Search, and Advanced Search UI |
| [wiki](./wiki) | Django, Markdown | Encyclopedia CRUD, Markdown-to-HTML rendering, random page |
| [commerce](./commerce) | Django, SQLite, ORM | Auctions, bidding, watchlists, comments, categories |
| [mail](./mail) | Django, JS (Fetch API) | Single-page mail client, inbox/sent/archive, mailbox actions |

## Quick Start (Django Projects)

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd commerce # or wiki / mail
python manage.py migrate
python manage.py runserver