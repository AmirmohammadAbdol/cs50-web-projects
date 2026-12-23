from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    pass

class Category(models.Model):
    category_name = models.CharField(max_length=64)
    def __str__(self):
        return self.category_name


class Listing(models.Model):
    title = models.CharField(max_length=64)
    description = models.CharField(max_length=512)
    image = models.CharField(max_length=512)
    price = models.OneToOneField("Bid", on_delete=models.SET_NULL, null=True, blank=True, related_name='highest_bid_for')
    isActive = models.BooleanField(default=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category')
    watchlist = models.ManyToManyField(User, blank=True, related_name='watchlist')
    slug = models.SlugField(unique=True, blank=True)

    def __str__(self):
        return self.title
    
class Bid(models.Model):
    bid_price = models.FloatField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_bid')
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='bids')

    def __str__(self):
        return f"${self.bid_price:.2f} by {self.user.username}" 
    
class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_comment')
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='listing_comment')
    message = models.CharField(max_length=512)

    def __str__ (self):
        return f'{self.author} commented on {self.listing.title}'
