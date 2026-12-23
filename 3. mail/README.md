# Mail — CS50W Project 3

A single-page email client built with Django and JavaScript (`fetch` API) for Harvard CS50W (Web Programming with Python and JavaScript).

## Features Implemented

- **Authentication**: User registration, login, and logout backed by a custom `User` model (`AUTH_USER_MODEL = 'mail.User'`).
- **Single-Page Client (`inbox.js`)**: Toggles between Inbox, Sent, Archive, Compose, and Email Detail views without full page reloads, updating active navigation button states.
- **JSON API Endpoints**:
  - `POST /emails` — Compose and send emails to one or more registered users.
  - `GET /emails/<mailbox>` — Fetch mailbox listings (`inbox`, `sent`, `archive`).
  - `GET` / `PUT` / `DELETE` `/emails/<int:email_id>` — Retrieve, update read/archive state, or manage individual messages.
- **Models & Serialization**: `Email` model with `serialize()` output for sender, recipients, subject, body, timestamp, read status, and archive status.

## Setup & Run

1. Install dependencies from the repository's `requirements.txt` (`Django>=3.0.2`).
2. From the `mail/` directory (`manage.py`), apply migrations:
   ```bash
   python manage.py migrate