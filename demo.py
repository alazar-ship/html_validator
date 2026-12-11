from playlist2 import song, singlylinkedPlaylist, doublylinkedPlaylist, circularlinkedPlaylist
songs = [
    song(1, "Leman Lemash", "Teddy Afro", "Abugida", 180),
    song(2, "Ayne Hulgize", "Teddy Afro", "Abugida", 200),
    song(3, "Lela Alawkem", "Teddy Afro", "Abugida", 220)
]
playlists = [
    ("Singly Linked Playlist", singlylinkedPlaylist()),
    ("Doubly Linked Playlist", doublylinkedPlaylist()),
    ("Circular Linked Playlist", circularlinkedPlaylist())
]
for name, playlist in playlists:
    print("\n" + name)
    for track in songs:
        playlist.add_song(track)
    playlist.display_playlist()
    print("Total duration:", playlist.total_duration(), "seconds")
    print("Current song:", playlist.current_song().title)
    print("Next song:", playlist.next_song().title)