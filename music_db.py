import sqlite3
import os

if os.path.exists("music.db"):
    os.remove("music.db")

connection = sqlite3.connect("music.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS artists (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        genre TEXT NOT NULL
    )
""")

cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS albums (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL UNIQUE,
        year INTEGER,
        artist_id INTEGER,
        FOREIGN KEY (artist_id) REFERENCES artists(id)
    )
""")

artists = [
    ("MARINA", "Alternate Pop"),
    ("Lady Gaga", "Dance-Pop"),
    ("Blond in Car", "Indie Pop"),
    ("Diana Ross", "R&B")
]

albums = [
    ("Electra Heart", 2012, 1),
    ("Love + Fear", 2019, 1),
    ("The Fame Monster", 2009, 2),
    ("MAYHEM", 2025, 2),
    ("GLIDER", 2026, 3),
    ("ALTAVAN", 2023, 3),
    ("Lady Sings the Blues", 1972, 4),
    ("Diana", 1980, 4)
]

# TODO: insert rows into 'artists', then into 'albums'
# Hint: use parameterized queries — conn.execute("INSERT INTO ... VALUES (?,?,?)", (val1, val2, val3))
# Remember to conn.commit() when done

cursor.executemany("INSERT OR IGNORE INTO artists (name, genre) VALUES (?, ?)", artists)

cursor.executemany("INSERT OR IGNORE INTO albums (title, year, artist_id) VALUES (?, ?, ?)", albums)

connection.commit()

connection.row_factory = sqlite3.Row
cursor = connection.cursor()

cursor.execute("""SELECT artists.name AS name, albums.title AS title, albums.year AS year 
FROM albums 
JOIN artists ON albums.artist_id = artists.id""")

for row in cursor.fetchall():
    print(f"    {row['name']} - {row['title']} ({row['year']})")

connection.close()