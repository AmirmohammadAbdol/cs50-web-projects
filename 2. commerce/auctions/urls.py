from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path('create', views.create_listing, name='create'),
    path('filterCategory', views.filterCategory, name='filterCategory'),
    path('filterWinningCategory', views.filterWinningCategory, name='filterWinningCategory'),
    path('listings/<slug:slug>', views.listing_detail, name='listing_detail'),
    path('remove_watchlist/<slug:slug>', views.remove_watchlist, name='remove_watchlist'),
    path('add_watchlist/<slug:slug>', views.add_watchlist, name='add_watchlist'),
    path('watchlist', views.watchlist, name='watchlist'),
    path('addComment/<slug:slug>', views.addComment, name='addComment'),
    path('addBid/<slug:slug>', views.addBid, name='addBid'),
    path('close_auction/<slug:slug>', views.close_auction, name='close_auction'),
    path('won_auctions', views.won_auctions, name='won_auctions'),


]
