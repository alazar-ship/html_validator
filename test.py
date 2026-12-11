from playlist2 import song, singlylinkedPlaylist, doublylinkedPlaylist, circularlinkedPlaylist
def get_titles(playlist):
    titles = []
    temp = playlist.head
    while temp is not None:
        titles.append(temp.song.title)
        temp = temp.next
        if temp is playlist.head:
            break
    return titles
def test_invalid_song():
    try:
        song(1, "Bad Song", "Artist", "Album", 0)
        assert False
    except ValueError:
        pass
    try:
        song("", "Bad Song", "Artist", "Album", 100)
        assert False
    except ValueError:
        pass
    print("Invalid song tests passed!")
def test_singly():
    print("\nTesting Singly Linked Playlist")
    a = song(1, "Leman Lemash", "Teddy Afro", "Abugida", 180)
    b = song(2, "Ayne Hulgize", "Teddy Afro", "Abugida", 200)
    c = song(3, "Lela Alawkem", "Teddy Afro", "Abugida", 220)
    d = song(4, "Lefkir Neber", "Tewodros Tadesse", "Classic", 250)
    e = song(5, "Ewedihalehu", "Teddy Afro", "Tikur Sew", 240)
    f = song(6, "Yasteseryal", "Teddy Afro", "Yasteseryal", 260)
    g = song(7, "Leman Lemash", "Teddy Afro", "Abugida", 230)
    p = singlylinkedPlaylist()
    assert p.head is None
    assert p.tail is None
    assert p.current is None
    assert p.add_song(a) == True
    assert p.add_song(b) == True
    assert p.add_song(c) == True
    assert get_titles(p) == ["Leman Lemash", "Ayne Hulgize", "Lela Alawkem"]
    assert p.head.song is a
    assert p.tail.song is c
    assert p.current.song is a
    assert p.add_song(song(1, "Duplicate", "Artist", "Album", 100)) == False
    assert p.insert_song(0, d) == True
    assert p.insert_song(2, e) == True
    assert p.insert_song(5, f) == True
    assert p.insert_song(7, g) == False
    assert p.insert_song(-1, g) == False
    assert p.insert_song(2, a) == False
    assert get_titles(p) == ["Lefkir Neber", "Leman Lemash", "Ewedihalehu", "Ayne Hulgize", "Lela Alawkem", "Yasteseryal"]
    assert p.current.song is a
    assert len(p.search_song("LEMAN LEMASH")) == 1
    assert len(p.search_song("unknown")) == 0
    assert p.current_song() is a
    assert p.next_song() is e
    assert p.previous_song() is a
    p.current = p.head
    assert p.previous_song() is None
    assert p.current is p.head
    p.current = p.tail
    assert p.next_song() is None
    assert p.current is p.tail
    assert p.add_song(g) == True
    assert len(p.search_song("leman lemash")) == 2
    assert p.total_duration() == 1580
    p.current = p.head.next
    assert p.remove_song(1) == True
    assert p.current.song is e
    assert p.remove_song(7) == True
    assert p.remove_song(100) == False
    current_before = p.current
    p.reverse_playlist()
    assert p.current is current_before
    assert get_titles(p) == ["Yasteseryal", "Lela Alawkem", "Ayne Hulgize", "Ewedihalehu", "Lefkir Neber"]
    assert p.head.song.title == "Yasteseryal"
    assert p.tail.song.title == "Lefkir Neber"
    p.display_playlist()
    empty = singlylinkedPlaylist()
    assert empty.current_song() is None
    assert empty.next_song() is None
    assert empty.previous_song() is None
    assert empty.remove_song(1) == False
    assert empty.total_duration() == 0
    empty.reverse_playlist()
    assert empty.head is None
    assert empty.tail is None
    single = singlylinkedPlaylist()
    single.add_song(a)
    assert single.current_song() is a
    assert single.remove_song(1) == True
    assert single.head is None
    assert single.tail is None
    assert single.current is None
    print("Singly linked tests passed!")
def test_doubly():
    print("\nTesting Doubly Linked Playlist")
    a = song(1, "Leman Lemash", "Teddy Afro", "Abugida", 180)
    b = song(2, "Ayne Hulgize", "Teddy Afro", "Abugida", 200)
    c = song(3, "Lela Alawkem", "Teddy Afro", "Abugida", 220)
    d = song(4, "Lefkir Neber", "Tewodros Tadesse", "Classic", 250)
    e = song(5, "Ewedihalehu", "Teddy Afro", "Tikur Sew", 240)
    f = song(6, "Yasteseryal", "Teddy Afro", "Yasteseryal", 260)
    p = doublylinkedPlaylist()
    assert p.head is None
    assert p.tail is None
    assert p.current is None
    assert p.add_song(a) == True
    assert p.add_song(b) == True
    assert p.add_song(c) == True
    assert p.head.song is a
    assert p.tail.song is c
    assert p.add_song(song(1, "Duplicate", "Artist", "Album", 100)) == False
    assert p.insert_song(0, d) == True
    assert p.insert_song(2, e) == True
    assert p.insert_song(5, f) == True
    assert p.insert_song(-1, song(7, "Bad", "Artist", "Album", 100)) == False
    assert p.insert_song(10, song(8, "Bad", "Artist", "Album", 100)) == False
    assert p.insert_song(2, a) == False
    assert get_titles(p) == ["Lefkir Neber", "Leman Lemash", "Ewedihalehu", "Ayne Hulgize", "Lela Alawkem", "Yasteseryal"]
    assert p.head.next.prev is p.head
    assert p.tail.prev.next is p.tail
    assert p.current.song is a
    assert len(p.search_song("LEMAN LEMASH")) == 1
    assert len(p.search_song("unknown")) == 0
    assert p.current_song() is a
    assert p.next_song() is e
    assert p.previous_song() is a
    p.current = p.head
    assert p.previous_song() is None
    assert p.current is p.head
    p.current = p.tail
    assert p.next_song() is None
    assert p.current is p.tail
    assert p.total_duration() == 1350
    p.current = p.head.next
    assert p.remove_song(1) == True
    assert p.current.song is e
    assert p.remove_song(6) == True
    assert p.remove_song(100) == False
    current_before = p.current
    p.reverse_playlist()
    assert p.current is current_before
    assert get_titles(p) == ["Lela Alawkem", "Ayne Hulgize", "Ewedihalehu", "Lefkir Neber"]
    assert p.head.prev is None
    assert p.tail.next is None
    p.display_playlist()
    empty = doublylinkedPlaylist()
    assert empty.current_song() is None
    assert empty.next_song() is None
    assert empty.previous_song() is None
    assert empty.remove_song(1) == False
    assert empty.total_duration() == 0
    empty.reverse_playlist()
    single = doublylinkedPlaylist()
    single.add_song(a)
    assert single.remove_song(1) == True
    assert single.head is None
    assert single.tail is None
    assert single.current is None
    print("Doubly linked tests passed!")
def test_circular():
    print("\nTesting Circular Linked Playlist")
    a = song(1, "Leman Lemash", "Teddy Afro", "Abugida", 180)
    b = song(2, "Ayne Hulgize", "Teddy Afro", "Abugida", 200)
    c = song(3, "Lela Alawkem", "Teddy Afro", "Abugida", 220)
    d = song(4, "Lefkir Neber", "Tewodros Tadesse", "Classic", 250)
    e = song(5, "Ewedihalehu", "Teddy Afro", "Tikur Sew", 240)
    f = song(6, "Yasteseryal", "Teddy Afro", "Yasteseryal", 260)
    p = circularlinkedPlaylist()
    assert p.head is None
    assert p.tail is None
    assert p.current is None
    assert p.add_song(a) == True
    assert p.add_song(b) == True
    assert p.add_song(c) == True
    assert p.tail.next is p.head
    assert p.add_song(song(1, "Duplicate", "Artist", "Album", 100)) == False
    assert p.insert_song(0, d) == True
    assert p.insert_song(2, e) == True
    assert p.insert_song(5, f) == True
    assert p.insert_song(-1, song(7, "Bad", "Artist", "Album", 100)) == False
    assert p.insert_song(10, song(8, "Bad", "Artist", "Album", 100)) == False
    assert p.insert_song(2, a) == False
    assert get_titles(p) == ["Lefkir Neber", "Leman Lemash", "Ewedihalehu", "Ayne Hulgize", "Lela Alawkem", "Yasteseryal"]
    assert p.tail.next is p.head
    assert p.current.song is a
    assert len(p.search_song("LEMAN LEMASH")) == 1
    assert len(p.search_song("unknown")) == 0
    assert p.current_song() is a
    assert p.total_duration() == 1350
    p.current = p.tail
    assert p.next_song() is d
    assert p.current is p.head
    p.current = p.head.next
    assert p.remove_song(1) == True
    assert p.current.song is e
    assert p.remove_song(6) == True
    assert p.remove_song(100) == False
    assert p.tail.next is p.head
    current_before = p.current
    p.reverse_playlist()
    assert p.current is current_before
    assert get_titles(p) == ["Lela Alawkem", "Ayne Hulgize", "Ewedihalehu", "Lefkir Neber"]
    assert p.tail.next is p.head
    count = 0
    temp = p.head
    while True:
        count += 1
        temp = temp.next
        if temp is p.head:
            break
        assert count <= 4
    assert count == 4
    p.display_playlist()
    empty = circularlinkedPlaylist()
    assert empty.current_song() is None
    assert empty.next_song() is None
    assert empty.remove_song(1) == False
    assert empty.total_duration() == 0
    empty.reverse_playlist()
    single = circularlinkedPlaylist()
    single.add_song(a)
    assert single.head is single.tail
    assert single.tail.next is single.head
    assert single.next_song() is a
    assert single.remove_song(1) == True
    assert single.head is None
    assert single.tail is None
    assert single.current is None
    print("Circular linked tests passed!")
def test_duplicates():
    a = song(1, "Song A", "Artist", "Album", 100)
    duplicate = song(1, "Song B", "Artist", "Album", 120)
    playlists = [singlylinkedPlaylist(), doublylinkedPlaylist(), circularlinkedPlaylist()]
    for p in playlists:
        assert p.add_song(a) == True
        assert p.add_song(duplicate) == False
        assert p.insert_song(0, duplicate) == False
    print("Duplicate ID tests passed!")
test_invalid_song()
test_singly()
test_doubly()
test_circular()
test_duplicates()
print("ALL TESTS PASSED!")
