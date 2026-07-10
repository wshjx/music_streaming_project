from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Song, Playlist, Genre
from .forms import PlaylistForm

class SongListView(ListView):
    model = Song
    template_name = 'streaming/song_list.html'
    context_object_name = 'songs'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Song.objects.filter(title__icontains=query) | Song.objects.filter(artist__icontains=query)
        return Song.objects.all()

@login_required
def user_playlists(request):
    playlists = Playlist.objects.filter(user=request.user)
    return render(request, 'streaming/user_playlists.html', {'playlists': playlists})

@login_required
def create_playlist(request):
    if request.method == 'POST':
        form = PlaylistForm(request.POST)
        if form.is_valid():
            playlist = form.save(commit=False)
            playlist.user = request.user  # Assegna automaticamente l'utente loggato
            playlist.save()
            form.save_m2m()  # Salva la relazione Many-to-Many con le canzoni selezionate
            messages.success(request, "Playlist creata con successo!")
            return redirect('user_playlists')
    else:
        form = PlaylistForm()
    return render(request, 'streaming/playlist_form.html', {'form': form})

def is_curator(user):
    return user.is_authenticated and user.role == 'curator'

@login_required
@user_passes_test(is_curator, login_url='song_list')
def add_song(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        artist = request.POST.get('artist')
        genre_id = request.POST.get('genre')

        if title and artist and genre_id:
            genre = get_object_or_404(Genre, id=genre_id)
            Song.objects.create(title=title, artist=artist, genre=genre)
            messages.success(request, "Nuova canzone aggiunta con successo al catalogo generale!")
            return redirect('song_list')
        else:
            messages.error(request, "Tutti i campi sono obbligatori per aggiungere un brano.")

    genres = Genre.objects.all()
    return render(request, 'streaming/add_song.html', {'genres': genres})