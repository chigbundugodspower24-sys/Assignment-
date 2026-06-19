
playlist = [
    ("Blinding Lights", "The Weeknd", 200, "Pop"),
    ("Essence", "Wizkid", 245, "Afrobeats"),
    ("Shape of You", "Ed Sheeran", 233, "Pop"),
    ("Calm Down", "Rema", 239, "Afrobeats"),
    ("As It Was", "Harry Styles", 167, "Pop"),
    ("Rush", "Ayra Starr", 188, "Afrobeats"),
    ("Someone Like You", "Adele", 285, "Soul"),
    ("Perfect", "Ed Sheeran", 263, "Pop"),
    ("Montero", "Lil Nas X", 137, "Hip-Hop"),
    ("People", "Libianca", 201, "Afrobeats")
]
total_seconds = 0

for song in playlist:
    total_seconds += song[2]

hours = total_seconds // 3600

remaining_seconds = total_seconds % 3600

minutes = remaining_seconds // 60
seconds = remaining_seconds % 60
genres = set()
for song in playlist:
    genres.add(song[3])
longest_song = playlist[0]
for song in playlist:
    if song[2] > longest_song[2]:
        longest_song = song
shortest_song = playlist[0]
for song in playlist:
    if song[2] < shortest_song[2]:
        # Update the shortest song
        shortest_song = song
songs_over_3_minutes = []
for song in playlist:
    if song[2] > 180:
        songs_over_3_minutes.append(song)
artist_count = {}
for song in playlist:
    artist = song[1]
    if artist in artist_count:
        artist_count[artist] += 1
    else:
        artist_count[artist] = 1

print("PLAYLIST ANALYSER")
print("-" * 30)
print("Total Duration:",
      f"{hours:02}:{minutes:02}:{seconds:02}")

print("\nUnique Genres:")
print(genres)
print("\nLongest Track:")
print(f"{longest_song[0]} by {longest_song[1]} "
      f"({longest_song[2]} seconds)")

print("\nShortest Track:")
print(f"{shortest_song[0]} by {shortest_song[1]} "
      f"({shortest_song[2]} seconds)")
print("\nSongs Over 3 Minutes:")
for song in songs_over_3_minutes:
    print(f"- {song[0]} by {song[1]} ({song[2]} seconds)")
print("\nArtist Appearances:")

for artist, count in artist_count.items():
    print(f"{artist}: {count}")