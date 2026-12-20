import sqlite3
c = sqlite3.connect('gaming.db')
try:
    c.execute('ALTER TABLE tournaments ADD COLUMN game_mode TEXT DEFAULT "1v1"')
    print("game_mode column added")
except Exception as e:
    print("game_mode:", e)
try:
    c.execute('ALTER TABLE tournaments ADD COLUMN players_per_team INTEGER DEFAULT 1')
    print("players_per_team column added")
except Exception as e:
    print("players_per_team:", e)
c.commit()
c.close()
