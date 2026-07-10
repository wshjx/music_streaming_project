from django.urls import path
from .views import SongListView, user_playlists, create_playlist, add_song

urlpatterns = [
    path('', SongListView.as_view(), name='song_list'),
    path('playlists/', user_playlists, name='user_playlists'),
    path('playlists/new/', create_playlist, name='create_playlist'),
    path('songs/add/', add_song, name='add_song'),
]