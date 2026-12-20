with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Model mein game_mode aur players_per_team add karein (agar nahi hain)
if 'game_mode' not in code:
    code = code.replace(
        '    max_players = Column(Integer, default=100)',
        '''    max_players = Column(Integer, default=100)
    game_mode = Column(String(20), default="1v1")
    players_per_team = Column(Integer, default=1)'''
    )

# 2. add_tournament route mein accept karein
old_sig = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(""), max_players: int = Form(100), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
new_sig = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(""), max_players: int = Form(100), game_mode: str = Form("1v1"), players_per_team: int = Form(1), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
code = code.replace(old_sig, new_sig)

# 3. Tournament create karte waqt save karein
code = code.replace(
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, max_players=max_players)',
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, max_players=max_players, game_mode=game_mode, players_per_team=players_per_team)'
)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("main.py updated with game_mode & players_per_team!")
