from django import forms
from .models import Playlist, Song

class PlaylistForm(forms.ModelForm):
    class Meta:
        model = Playlist
        fields = ['name', 'songs']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome della playlist'}),
            'songs': forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        }