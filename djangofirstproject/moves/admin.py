from django.contrib import admin
from .models import Movie

class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'language', 'imdb_rating', 'get_image_preview')
    search_fields = ('title', 'genre', 'language')
    list_filter = ('genre', 'language')
    
    def get_image_preview(self, obj):
        if obj.poster:
            return f'<img src="{obj.poster.url}" width="50" height="50" style="object-fit: cover;" />'
        return "No Image"
    get_image_preview.short_description = 'Poster'
    get_image_preview.allow_tags = True

admin.site.register(Movie, MovieAdmin)
