class playlist:
    def __init__(self, name, genre):

        self.n = name
        self.g = genre
        self.s = []
        print(f"Playlist - '{self.n}' ({self.g}) is ready.")

    def a_song(self, song):
        if song == "":
            print("Song name empty...")
        else:
            self.songs.append(song)
            print(f"'{song}' added to {self.n}")

    def r_song(self, song):

        if song in self.songs:  
           self.songs.remove(song)
           print(f"'{song}' removed")
        else:
           print(f"'{song}' is not in the playlist...")

    def display(self):
        print(f"=== {self.n} ({self.g}), songs: {len(self.s)} ===")
        num = 1
        for song in self.songs:
            print(f" {num}. {song}")
            num = num + 1

    def __del__(self):
        print(f"Playlist song : '{self.n}'  is deleted")

my_playlist = playlist("Relaxing mix ", "melodious")
while True:
    print("\n1. Add 2. Remove 3. Veiw 4. delete and leave")
    print("only 4 slots")
    choice = input("Choice: ").strip()
    if choice == "1":
        my_playlist.add_song(input("Song name: ").strip)
    elif choice == "2":
            my_playlist.remove_song(input("Song name: ").strip)
    elif choice == "3":
            my_playlist.display()
    elif choice == "4":
            del my_playlist
            break
    else:
          print("Please type 1, 2, 3, or 4.")