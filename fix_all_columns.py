import sqlite3
c = sqlite3.connect('gaming.db')
for col in ['room_id', 'room_password', 'stream_url', 'game_mode', 'players_per_team', 'start_time']:
    try:
        c.execute(f'ALTER TABLE tournaments ADD COLUMN {col} TEXT')
        print(f'{col} added')
    except Exception as e:
        print(f'{col}: {e}')
c.commit()
c.close()
print('All columns ready!')
