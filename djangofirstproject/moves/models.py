from django.db import models
from cloudinary.models import CloudinaryField
from autoslug import AutoSlugField

class Movie(models.Model):
    poster = CloudinaryField('image', folder='movies/posters/')   # movie poster
    title = models.CharField(max_length=100)                      # movie name
    genre = models.CharField(max_length=100, blank=True)          # Action / Comedy
    description = models.TextField()                              # short description
    long_description = models.TextField(blank=True)               # detailed description
    release_date = models.DateField(null=True, blank=True)        # optional
    language = models.CharField(max_length=50, default="Hindi")   # default
    imdb_rating = models.FloatField(default=0.0, blank=True)      # rating
    movie_slug = AutoSlugField(populate_from='title', unique=True, null=True, default=None)

    def __str__(self):
        return self.title