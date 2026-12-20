import re

with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. add_tournament function ka signature dhoond kar update karein
pattern = r'def add_tournament\([^)]*\):'
match = re.search(pattern, code, re.S)
if match:
    old_sig = match.group(0)
    if 'game_mode' not in old_sig:
        new_sig = old_sig.replace('user: User = Depends', 'game_mode: str = Form("1v1"), players_per_team: int = Form(1), user: User = Depends')
        code = code.replace(old_sig, new_sig, 1)
        print("Signature updated!")
    else:
        print("Signature already has game_mode")
else:
    print("add_tournament function not found!")

# 2. Tournament(...) create line mein game_mode aur players_per_team add karein
if 'game_mode=game_mode' not in code:
    code = code.replace(
        't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams',
        't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, game_mode=game_mode, players_per_team=players_per_team'
    )
    print("Tournament creation updated!")
else:
    print("Tournament creation already updated")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("All done!")
