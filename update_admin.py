with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

old = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")
    pending = db.query(Transaction).filter(Transaction.status == "pending").all()
    return templates.TemplateResponse(request, "admin.html", {
        "user": user, "pending": pending
    })'''

new = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")
    pending = db.query(Transaction).filter(Transaction.status == "pending").all()
    tournaments = db.query(Tournament).all()
    joins_by_t = {}
    for t in tournaments:
        joins_by_t[t.id] = db.query(TournamentJoin).filter(TournamentJoin.tournament_id == t.id).all()
    return templates.TemplateResponse(request, "admin.html", {
        "user": user, "pending": pending, "tournaments": tournaments, "joins_by_t": joins_by_t
    })'''

if old in code:
    code = code.replace(old, new)
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print("Admin route updated!")
else:
    print("WARNING: Old admin route not found. Check manually.")
