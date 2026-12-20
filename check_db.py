import sqlite3
c = sqlite3.connect('gaming.db')
print(c.execute('SELECT id, title, status, room_id, room_password, stream_url FROM tournaments').fetchall())
c.close()
