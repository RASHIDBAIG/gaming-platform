import re

with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# add_tournament function ka poora signature dhoondein
pattern = r'(@app\.post\("/admin/add-tournament"\)\s*def add_tournament\()[^)]*(\):)'
match = re.search(pattern, code, re.S)

if match:
    sig = match.group(0)
    print("Old signature found:")
    print(sig[:300])
    
    # Agar game_mode missing hai to add karein
    if 'game_mode' not in sig:
        # user: User = Depends se pehle add karein
        new_sig = sig.replace(
            'user: User = Depends(get_current_user)',
            'game_mode: str = Form("1v1"), players_per_team: int = Form(1), user: User = Depends(get_current_user)'
        )
        code = code.replace(sig, new_sig, 1)
        print("Signature updated with game_mode and players_per_team!")
    else:
        print("Signature already has game_mode")
    
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
else:
    print("add_tournament function not found! Check main.py manually.")
