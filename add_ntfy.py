import re

with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. requests import + ntfy function add karein (agar nahi hai)
if 'def notify_admin' not in code:
    ntfy_code = '''

import requests

NTFY_TOPIC = "gaming-arena-rashid-x7k2m9"  # apna topic name yahan daalein

def notify_admin(message: str, title: str = "Gaming Arena Alert"):
    try:
        requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            headers={"Title": title, "Priority": "high"},
            timeout=5
        )
    except Exception:
        pass
'''
    # imports ke baad add karein (Base = declarative_base() ke baad)
    marker = "Base = declarative_base()"
    if marker in code:
        code = code.replace(marker, marker + ntfy_code, 1)
    else:
        code = ntfy_code + "\n" + code

# 2. Register route mein notification
code = code.replace(
    '    db.refresh(user)\n    token = create_token({"user_id": user.id})',
    '    db.refresh(user)\n    notify_admin(f"Naya user: {name} ({phone})", "New Registration")\n    token = create_token({"user_id": user.id})'
)

# 3. Deposit request mein notification
code = code.replace(
    '    tx = Transaction(user_id=user.id, amount=amount, type="deposit", status="pending")\n    db.add(tx)\n    db.commit()',
    '    tx = Transaction(user_id=user.id, amount=amount, type="deposit", status="pending")\n    db.add(tx)\n    db.commit()\n    notify_admin(f"Deposit request: Rs.{amount} from {user.name} ({user.phone})", "Deposit Request")'
)

# 4. Join tournament mein notification
code = code.replace(
    '    db.add(TournamentJoin(tournament_id=tournament_id, user_id=user.id))\n    db.commit()',
    '    db.add(TournamentJoin(tournament_id=tournament_id, user_id=user.id))\n    db.commit()\n    notify_admin(f"{user.name} ne tournament {tournament_id} join kiya (Rs.{t.entry_fee})", "Tournament Join")'
)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("ntfy notifications added to main.py!")
