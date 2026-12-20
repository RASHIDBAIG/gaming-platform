with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Tournament model mein start_time add karein
code = code.replace(
    '    status = Column(String(20), default="upcoming")\n    created_at = Column(DateTime, default=datetime.utcnow)',
    '    status = Column(String(20), default="upcoming")\n    start_time = Column(String(50))\n    created_at = Column(DateTime, default=datetime.utcnow)'
)

# add_tournament route mein start_time accept karein
code = code.replace(
    'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):',
    'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(""), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
)

code = code.replace(
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams)',
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time)'
)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Tournament model and route updated with start_time!")
