with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Tournament model mein naye fields
code = code.replace(
    '    status = Column(String(20), default="upcoming")\n    created_at = Column(DateTime, default=datetime.utcnow)',
    '''    status = Column(String(20), default="upcoming")
    room_id = Column(String(50))
    room_password = Column(String(50))
    start_time = Column(String(50))
    max_players = Column(Integer, default=100)
    created_at = Column(DateTime, default=datetime.utcnow)'''
)

# 2. add_tournament route mein naye fields accept karein
old_add = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
new_add = 'def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), start_time: str = Form(""), max_players: int = Form(100), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
code = code.replace(old_add, new_add)

code = code.replace(
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams)',
    '    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams, start_time=start_time, max_players=max_players)'
)

# 3. Room ID/Password set karne ka route
room_route = '''

@app.post("/admin/set-room/{tournament_id}")
def set_room(tournament_id: int, room_id: str = Form(...), room_password: str = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404)
    t.room_id = room_id
    t.room_password = room_password
    t.status = "live"
    db.commit()
    notify_admin(f"Tournament {t.title} LIVE ho gaya! Room ID: {room_id}", "Match Live")
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/admin/complete-tournament/{tournament_id}")
def complete_tournament(tournament_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404)
    t.status = "completed"
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)
'''
if 'set-room' not in code:
    code += room_route

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("main.py updated with room and time fields!")
