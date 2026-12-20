import sqlite3, re

print("=== 1. DATABASE STRUCTURE ===")
c = sqlite3.connect('gaming.db')
cols = c.execute("PRAGMA table_info(tournaments)").fetchall()
for col in cols:
    print(f"  {col[1]} ({col[2]})")
print("  Data:", c.execute("SELECT id, status, room_id, room_password, stream_url FROM tournaments").fetchall())
c.close()

print("\n=== 2. main.py SET_ROOM ROUTE ===")
with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

idx = code.find('def set_room')
if idx != -1:
    print(code[idx-60:idx+500])
else:
    print("  set_room NOT FOUND in main.py!")

print("\n=== 3. admin.html FORM ===")
with open('templates/admin.html', 'r', encoding='utf-8') as f:
    html = f.read()
m = re.search(r'<form[^>]*set-room.*?</form>', html, re.S)
if m:
    print(m.group(0))
else:
    print("  set-room form NOT FOUND in admin.html!")
