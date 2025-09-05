# moves/forms.py
from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['poster', 'title', 'genre', 'description', 'long_description', 'release_date', 'language', 'imdb_rating']
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'long_description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
        }
