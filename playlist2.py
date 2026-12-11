
class song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            print("Invalid duration")
        if not isinstance(song_id, (int, str)) or isinstance(song_id, bool):
            print("Invalid song ID")
        if isinstance(song_id, str) and song_id == "":
            print("Song ID cannot be empty")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
class SinglyNode:
    def __init__(self, song):
        self.song = song
        self.next = None
class singlylinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def has_id(self, song_id):
        temp = self.head
        while temp is not None:
            if temp.song.song_id == song_id:
                return True
            temp = temp.next
        return False
    def add_song(self, song):
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        new_node = SinglyNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True
    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0:
            print("Invalid position")
            return False
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        if position == 0:
            new_node = SinglyNode(song)
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
                self.current = new_node
            return True
        temp = self.head
        index = 0
        while index < position - 1 and temp is not None:
            temp = temp.next
            index += 1
        if temp is None:
            print("Invalid position")
            return False
        new_node = SinglyNode(song)
        new_node.next = temp.next
        temp.next = new_node
        if new_node.next is None:
            self.tail = new_node
        return True
    def remove_song(self, song_id):
        prev = None
        temp = self.head
        while temp is not None and temp.song.song_id != song_id:
            prev = temp
            temp = temp.next
        if temp is None:
            print("Song not found")
            return False
        successor = temp.next
        if prev is None:
            self.head = successor
        else:
            prev.next = successor
        if temp is self.tail:
            self.tail = prev
        if self.head is None:
            self.tail = None
        if temp is self.current:
            if successor is not None:
                self.current = successor
            else:
                self.current = prev
        return True
    def search_song(self, title):
        results = []
        temp = self.head
        while temp is not None:
            if temp.song.title.lower() == title.lower():
                results.append(temp.song)
            temp = temp.next
        return results
    def current_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current.next is None:
            print("You are at the last song")
            return None
        self.current = self.current.next
        return self.current.song
    def previous_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current is self.head:
            print("You are at the first song")
            return None
        temp = self.head
        while temp.next is not self.current:
            temp = temp.next
        self.current = temp
        return self.current.song
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        index = 1
        while temp is not None:
            print(index, temp.song.title, "-", temp.song.artist)
            temp = temp.next
            index += 1
    def total_duration(self):
        total = 0
        temp = self.head
        while temp is not None:
            total += temp.song.duration
            temp = temp.next
        return total
    def reverse_playlist(self):
        prev = None
        temp = self.head
        self.tail = self.head
        while temp is not None:
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node
        self.head = prev
class DoublyNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None
class doublylinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def has_id(self, song_id):
        temp = self.head
        while temp is not None:
            if temp.song.song_id == song_id:
                return True
            temp = temp.next
        return False
    def add_song(self, song):
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        new_node = DoublyNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        return True
    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0:
            print("Invalid position")
            return False
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        if position == 0:
            new_node = DoublyNode(song)
            new_node.next = self.head
            if self.head is not None:
                self.head.prev = new_node
            else:
                self.tail = new_node
                self.current = new_node
            self.head = new_node
            return True
        temp = self.head
        index = 0
        while index < position - 1 and temp is not None:
            temp = temp.next
            index += 1
        if temp is None:
            print("Invalid position")
            return False
        new_node = DoublyNode(song)
        new_node.next = temp.next
        new_node.prev = temp
        temp.next = new_node
        if new_node.next is not None:
            new_node.next.prev = new_node
        else:
            self.tail = new_node
        return True
    def remove_song(self, song_id):
        temp = self.head
        while temp is not None and temp.song.song_id != song_id:
            temp = temp.next
        if temp is None:
            print("Song not found")
            return False
        successor = temp.next
        predecessor = temp.prev
        if predecessor is not None:
            predecessor.next = successor
        else:
            self.head = successor
        if successor is not None:
            successor.prev = predecessor
        else:
            self.tail = predecessor
        if temp is self.current:
            if successor is not None:
                self.current = successor
            else:
                self.current = predecessor
        return True
    def search_song(self, title):
        results = []
        temp = self.head
        while temp is not None:
            if temp.song.title.lower() == title.lower():
                results.append(temp.song)
            temp = temp.next
        return results
    def current_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current.next is None:
            print("You are at the last song")
            return None
        self.current = self.current.next
        return self.current.song
    def previous_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current.prev is None:
            print("You are at the first song")
            return None
        self.current = self.current.prev
        return self.current.song
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        index = 1
        while temp is not None:
            print(index, temp.song.title, "-", temp.song.artist)
            temp = temp.next
            index += 1
    def total_duration(self):
        total = 0
        temp = self.head
        while temp is not None:
            total += temp.song.duration
            temp = temp.next
        return total
    def reverse_playlist(self):
        temp = self.head
        while temp is not None:
            temp.next, temp.prev = temp.prev, temp.next
            temp = temp.prev
        self.head, self.tail = self.tail, self.head
class CircularNode:
    def __init__(self, song):
        self.song = song
        self.next = None
class circularlinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def has_id(self, song_id):
        if self.head is None:
            return False
        temp = self.head
        while True:
            if temp.song.song_id == song_id:
                return True
            temp = temp.next
            if temp is self.head:
                break
        return False
    def add_song(self, song):
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        new_node = CircularNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
            new_node.next = new_node
        else:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        return True
    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0:
            print("Invalid position")
            return False
        if self.has_id(song.song_id):
            print("Duplicate song ID")
            return False
        if position == 0:
            new_node = CircularNode(song)
            if self.head is None:
                self.head = new_node
                self.tail = new_node
                self.current = new_node
                new_node.next = new_node
            else:
                new_node.next = self.head
                self.head = new_node
                self.tail.next = self.head
            return True
        temp = self.head
        index = 0
        while index < position - 1 and temp is not self.tail:
            temp = temp.next
            index += 1
        if index != position - 1:
            print("Invalid position")
            return False
        new_node = CircularNode(song)
        new_node.next = temp.next
        temp.next = new_node
        if temp is self.tail:
            self.tail = new_node
        self.tail.next = self.head
        return True
    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty")
            return False
        prev = self.tail
        temp = self.head
        while temp.song.song_id != song_id:
            prev = temp
            temp = temp.next
            if temp is self.head:
                print("Song not found")
                return False
        successor = temp.next
        if temp is self.head and temp is self.tail:
            self.head = None
            self.tail = None
            self.current = None
            return True
        prev.next = successor
        if temp is self.head:
            self.head = successor
        if temp is self.tail:
            self.tail = prev
        self.tail.next = self.head
        if temp is self.current:
            self.current = successor
        return True
    def search_song(self, title):
        results = []
        if self.head is None:
            return results
        temp = self.head
        while True:
            if temp.song.title.lower() == title.lower():
                results.append(temp.song)
            temp = temp.next
            if temp is self.head:
                break
        return results
    def current_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        self.current = self.current.next
        return self.current.song
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        index = 1
        while True:
            print(index, temp.song.title, "-", temp.song.artist)
            temp = temp.next
            index += 1
            if temp is self.head:
                break
    def total_duration(self):
        total = 0
        if self.head is None:
            return total
        temp = self.head
        while True:
            total += temp.song.duration
            temp = temp.next
            if temp is self.head:
                break
        return total
    def reverse_playlist(self):
        if self.head is None or self.head is self.tail:
            return
        prev = self.tail
        temp = self.head
        while True:
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node
            if temp is self.head:
                break
        self.tail = self.head
        self.head = prev
        self.tail.next = self.head
