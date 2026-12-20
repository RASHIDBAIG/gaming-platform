with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

old = '''@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    tournaments = db.query(Tournament).order_by(Tournament.created_at.desc()).all()
    return templates.TemplateResponse(request, "dashboard.html", {
        "user": user, "tournaments": tournaments
    })'''

new = '''@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    tournaments = db.query(Tournament).order_by(Tournament.created_at.desc()).all()
    joined = db.query(TournamentJoin).filter(TournamentJoin.user_id == user.id).all()
    joined_ids = [j.tournament_id for j in joined]
    return templates.TemplateResponse(request, "dashboard.html", {
        "user": user, "tournaments": tournaments, "joined_ids": joined_ids
    })'''

if old in code:
    code = code.replace(old, new)
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print("Dashboard route updated successfully!")
else:
    print("WARNING: Old dashboard route not found. Check main.py manually.")
