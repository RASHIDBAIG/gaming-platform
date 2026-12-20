import sqlite3
c = sqlite3.connect('gaming.db')
cur = c.cursor()
# Player2 banao
cur.execute("INSERT INTO users (phone, name, password_hash, wallet_balance, locked_balance, is_admin) VALUES ('03009999999', 'Player2', 'dummy', 500.0, 0.0, 0)")
p2_id = cur.lastrowid
# Tournament 1 mein join karwao aur 100 lock karo
cur.execute("UPDATE users SET wallet_balance = 400.0, locked_balance = 100.0 WHERE id = ?", (p2_id,))
cur.execute("INSERT INTO tournament_joins (tournament_id, user_id) VALUES (1, ?)", (p2_id,))
c.commit()
print(f"Player2 (ID: {p2_id}) created, funded Rs.500, joined Tournament 1")
c.close()
