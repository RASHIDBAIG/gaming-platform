with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

old = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(\"\"), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'

new = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(\"\"), game_mode: str = Form(\"1v1\"), players_per_team: int = Form(1), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'

if old in code:
    code = code.replace(old, new)
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print('Signature fixed!')
else:
    print('Old signature not found - trying manual regex')

    import re
    pattern = r'def add_tournament\(title: str = Form\(\.\.\.\), game: str = Form\(\.\.\.\), entry_fee: float = Form\(\.\.\.\), prize_pool: float = Form\(\.\.\.\), max_teams: int = Form\(\.\.\.\), start_time: str = Form\(.*?\), user: User = Depends\(get_current_user\), db: Session = Depends\(get_db\)\):'
    match = re.search(pattern, code)
    if match:
        sig = match.group(0)
        new_sig = sig.replace('user: User = Depends', 'game_mode: str = Form(\"1v1\"), players_per_team: int = Form(1), user: User = Depends')
        code = code.replace(sig, new_sig, 1)
        with open('main.py', 'w', encoding='utf-8') as f:
            f.write(code)
        print('Signature fixed via regex!')
    else:
        print('Could not find signature - please paste line 185 manually')
