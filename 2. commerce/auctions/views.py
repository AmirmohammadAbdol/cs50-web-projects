from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render , redirect , get_object_or_404
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import User, Category, Listing , Comment, Bid
from django.utils.text import slugify
from urllib.parse import quote


def index(request):
    active_listings = Listing.objects.filter(isActive = True)
    categs = Category.objects.all()
    return render(request, "auctions/index.html", {
                  "listings": active_listings,
                  "categories": categs,
                })

@login_required
def create_listing(request):
    categs = Category.objects.all()
    if request.method == 'GET':
        return render(request, 'auctions/create.html', {
            'categories': categs,
        })
    else:
        title = request.POST['title']
        description = request.POST['description']
        imageurl = request.POST['imageurl']
        price = request.POST['price']
        category = request.POST['category']

        categoryData = Category.objects.get(category_name=category)
        current_user = request.user
        f = Listing(title=title, description=description, image=imageurl, price=None, category=categoryData, owner=current_user, slug = slugify(title))
        f.save()

        bid = Bid(bid_price=float(price), user=current_user, listing=f)
        bid.save() 
        f.price = bid
        f.save()
        
        return HttpResponseRedirect((reverse(index)))


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

def filterCategory(request):
    if request.method == 'POST':
        category_form = request.POST['category']
        if category_form == 'all':
            return redirect(index)
        category = Category.objects.get(category_name = category_form)
        active_listings = Listing.objects.filter(isActive = True, category=category)
        categs = Category.objects.all()
        return render(request, "auctions/index.html", {
                    "listings": active_listings,
                    "categories": categs,
                    "selected_category": category_form,
                    })
    
def listing_detail(request, slug):
    bidMessage = request.GET.get('bidMessage', '')
    listing = get_object_or_404(Listing, slug=slug)
    is_in_watchlist = request.user in listing.watchlist.all()
    allComments = Comment.objects.filter(listing=listing)
    user_last_bid = None
    if request.user.is_authenticated:
        last_bid = Bid.objects.filter(user=request.user, listing=listing).order_by('-bid_price').first()
        user_last_bid = last_bid.bid_price if last_bid else None
    is_owner = request.user.username == listing.owner.username
    
    message = None
    closed_auctions = Listing.objects.filter(isActive=False)
    won_auctions = []
    for item in closed_auctions:
        highest_bid = Bid.objects.filter(listing=item).order_by('-bid_price').first()
        if highest_bid and highest_bid.user == request.user:
            won_auctions.append(item.title)
    if listing.title in won_auctions:
        message = 'Congratulations! You Won the Auction.'

    return render(request, 'auctions/listing.html', {
        'listing': listing,
        'is_in_watchlist': is_in_watchlist,
        'allComments': allComments,
        'bidMessage': bidMessage,
        'user_last_bid': user_last_bid,
        'is_owner': is_owner,
        'message': message
    })

@login_required      
def remove_watchlist(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    current_user = request.user
    listing.watchlist.remove(current_user)
    return redirect('listing_detail', slug=slug)

@login_required
def add_watchlist(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    current_user = request.user
    listing.watchlist.add(current_user)
    return redirect('listing_detail', slug=slug)

@login_required
def watchlist(request):
    current_user = request.user
    watchlist_listings = current_user.watchlist.all()
    categories = Category.objects.all()
    selected_category = "all"
    if request.method == "POST":
        selected_category = request.POST.get("category", "all")
        if selected_category != "all":
            category = Category.objects.get(category_name=selected_category)
            watchlist_listings = watchlist_listings.filter(category=category)
    return render(request, "auctions/watchlist.html", {
        "listings": watchlist_listings,
        "categories": categories,
        "selected_category": selected_category,
    })

@login_required
def addComment(request, slug):
    current_user = request.user
    listing = get_object_or_404(Listing, slug=slug)
    message = request.POST['newComment']
    newComment = Comment(author= current_user, listing=listing, message=message)
    newComment.save()
    return redirect('listing_detail', slug=slug)

@login_required
def addBid(request, slug):
    newBid = float(request.POST['newBid'])
    listing = get_object_or_404(Listing, slug=slug)
    if newBid > listing.price.bid_price:
        updateBid = Bid(bid_price = newBid, user=request.user, listing=listing)
        updateBid.save()
        listing.price = updateBid
        listing.save()
        message = quote("Bid Successful!")
    else:
        message = quote("Bid Failed! Bid must be higher than the current bid.")

    return HttpResponseRedirect(
        f"{reverse('listing_detail', args=[slugify(listing.title)])}?bidMessage={message}"
    )

def close_auction(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    listing.isActive = False
    listing.save()
    is_owner = request.user.username == listing.owner.username
    is_in_watchlist = request.user in listing.watchlist.all()
    allComments = Comment.objects.filter(listing=listing)
    if request.user.is_authenticated:
        last_bid = Bid.objects.filter(user=request.user, listing=listing).order_by('-bid_price').first()
        user_last_bid = last_bid.bid_price if last_bid else None
    else:
        user_last_bid = None
    return render(request, 'auctions/listing.html', {
        'listing': listing,
        'is_in_watchlist': is_in_watchlist,
        'allComments': allComments,
        'bidMessage': None,
        'user_last_bid': user_last_bid,
        'is_owner': is_owner,
        'message': 'Auction Was Closed Successfully'
    })

@login_required
def won_auctions(request):
    closed_auctions = Listing.objects.filter(isActive=False)
    won_auctions = []
    categs = Category.objects.all()
    for listing in closed_auctions:
        highest_bid = Bid.objects.filter(listing=listing).order_by('-bid_price').first()
        if highest_bid and highest_bid.user == request.user:
            won_auctions.append(listing)
    print(highest_bid)
    return render(request, 'auctions/won_auctions.html', {
        'won_auctions': won_auctions,
        'categories' : categs,
    })

def filterWinningCategory(request):
    if request.method == 'POST':
        category_form = request.POST['category']
        if category_form == 'all':
            return redirect('won_auctions')

        category = Category.objects.get(category_name=category_form)
        won_auctions = Listing.objects.filter(
            isActive=False,
            category=category,
            price__user=request.user
        )
        categs = Category.objects.all()
        return render(request, "auctions/won_auctions.html", {
            "listings": won_auctions,
            "categories": categs,
            "selected_category": category_form,
        })
    else:
        return redirect('won_auctions')
