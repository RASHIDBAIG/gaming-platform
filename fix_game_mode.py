with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Check karein ke add_tournament function mein game_mode hai ya nahi
import re
match = re.search(r'def add_tournament\(.*?\):', code, re.S)
if match:
    print('Current signature:')
    print(match.group(0)[:300])

    # Agar game_mode missing hai to replace karein
    if 'game_mode' not in match.group(0):
        old_sig = match.group(0)
        new_sig = old_sig.replace(
            'max_players: int = Form(100),',
            'max_players: int = Form(100), game_mode: str = Form("1v1"), players_per_team: int = Form(1),'
        )
        code = code.replace(old_sig, new_sig)
        print('Signature updated!')

    # Tournament create line mein bhi add karein
    if 'game_mode=game_mode' not in code:
        code = code.replace(
            't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, max_players=max_players)',
            't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, max_players=max_players, game_mode=game_mode, players_per_team=players_per_team)'
        )
        print('Tournament create line updated!')

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('Done!')
