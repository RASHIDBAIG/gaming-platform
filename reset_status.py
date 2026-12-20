import sqlite3
c = sqlite3.connect('gaming.db')
c.execute("UPDATE tournaments SET status='upcoming' WHERE id=1")
c.commit()
print('Status reset to upcoming!')
c.close()
