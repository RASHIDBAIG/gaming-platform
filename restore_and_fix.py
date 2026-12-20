with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Tournament model mein columns add karein (agar nahi hain)
if 'game_mode = Column' not in code:
    code = code.replace(
        '    status = Column(String(20), default=\"upcoming\")',
        '    status = Column(String(20), default=\"upcoming\")\n    game_mode = Column(String(20), default=\"1v1\")\n    players_per_team = Column(Integer, default=1)'
    )

# add_tournament signature mein add karein
if 'game_mode: str = Form' not in code:
    code = code.replace(
        'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(\"\"), user: User = Depends(get_current_user), db: Session = Depends(get_db)):',
        'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(\"\"), game_mode: str = Form(\"1v1\"), players_per_team: int = Form(1), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
    )

# Tournament create line mein add karein
if 'game_mode=game_mode' not in code:
    code = code.replace(
        't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time)',
        't = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, game_mode=game_mode, players_per_team=players_per_team)'
    )

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("main.py clean version updated with game_mode!")
