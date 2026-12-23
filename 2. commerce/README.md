# Commerce — CS50W Project 2

An eBay-style auction web application built with Django for Harvard CS50W (Web Programming with Python and JavaScript).

## Features Implemented

- **Authentication**: User registration, login, and logout backed by a custom `User` model (`AUTH_USER_MODEL = 'auctions.User'`).
- **Auction Listings**: Create active listings with title, description, image URL, category, and auto-generated slugs; browse active listings and filter by category.
- **Listing Detail & Bidding**: View listing pages (`/listings/<slug>`), place higher bids tracked via `Bid` records and `Listing.price`, and close auctions.
- **Watchlist**: Add/remove listings from a user's watchlist and filter saved items by category.
- **Comments**: Authenticated users can post comments on listings.
- **Won Auctions**: View closed auctions won by the current user, with category filtering.
- **Admin Integration**: `User`, `Category`, `Listing`, `Comment`, and `Bid` are registered in Django Admin.

## Setup & Run

1. Install dependencies from the repository's `requirements.txt` (`Django>=3.0.2`).
2. From the `commerce/` directory (`manage.py`), run migrations:
   ```bash
   python manage.py migrate