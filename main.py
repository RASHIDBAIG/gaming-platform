from fastapi import FastAPI, Depends, HTTPException, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRET_KEY = "change-this-secret-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

DATABASE_URL = "sqlite:///./gaming.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String(15), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    password_hash = Column(String(255), nullable=False)
    wallet_balance = Column(Float, default=0.0)
    locked_balance = Column(Float, default=0.0)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float, nullable=False)
    type = Column(String(20))
    status = Column(String(20), default="pending")
    reference_id = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)

class Tournament(Base):
    __tablename__ = "tournaments"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    game = Column(String(50), nullable=False)
    entry_fee = Column(Float, nullable=False)
    prize_pool = Column(Float, nullable=False)
    max_teams = Column(Integer, nullable=False)
    status = Column(String(20), default="upcoming")
    room_id = Column(String(50))
    room_password = Column(String(50))
    stream_url = Column(String(300))
    game_mode = Column(String(20), default="1v1")
    players_per_team = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def hash_password(p: str):
    return pwd_context.hash(p)

def verify_password(p: str, h: str):
    return pwd_context.verify(p, h)

def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not logged in")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid user")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

app = FastAPI(title="Gaming Platform - Free Starter")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {})

@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat()}

@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse(request, "register.html", {})

@app.post("/register")
def register(name: str = Form(...), phone: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    if db.query(User).filter(User.phone == phone).first():
        raise HTTPException(status_code=400, detail="Phone already registered")
    user = User(name=name, phone=phone, password_hash=hash_password(password))
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_token({"user_id": user.id})
    resp = RedirectResponse(url="/dashboard", status_code=303)
    resp.set_cookie("access_token", token, httponly=True)
    return resp

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html", {})

@app.post("/login")
def login(phone: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == phone).first()
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"user_id": user.id})
    resp = RedirectResponse(url="/dashboard", status_code=303)
    resp.set_cookie("access_token", token, httponly=True)
    return resp

@app.get("/logout")
def logout():
    resp = RedirectResponse(url="/", status_code=303)
    resp.delete_cookie("access_token")
    return resp

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    tournaments = db.query(Tournament).order_by(Tournament.created_at.desc()).all()
    joined = db.query(TournamentJoin).filter(TournamentJoin.user_id == user.id).all()
    joined_ids = [j.tournament_id for j in joined]
    return templates.TemplateResponse(request, "dashboard.html", {
        "user": user, "tournaments": tournaments, "joined_ids": joined_ids
    })

@app.post("/wallet/deposit-request")
def deposit_request(amount: float = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    tx = Transaction(user_id=user.id, amount=amount, type="deposit", status="pending")
    db.add(tx)
    db.commit()
    return RedirectResponse(url="/dashboard?msg=deposit_pending", status_code=303)

@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        return HTMLResponse(content="<h1>403 - Access Denied</h1><p>Yeh page sirf Admin ke liye hai. <a href='/dashboard'>Back to Dashboard</a></p>", status_code=403)
    pending = db.query(Transaction).filter(Transaction.status == "pending").all()
    tournaments = db.query(Tournament).all()
    joins_by_t = {}
    for t in tournaments:
        joins_by_t[t.id] = db.query(TournamentJoin).filter(TournamentJoin.tournament_id == t.id).all()
    return templates.TemplateResponse(request, "admin.html", {
        "user": user, "pending": pending, "tournaments": tournaments, "joins_by_t": joins_by_t
    })

@app.post("/admin/approve/{tx_id}")
def approve_tx(tx_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403)
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()
    if not tx or tx.status != "pending":
        raise HTTPException(status_code=404)
    tx.status = "completed"
    u = db.query(User).filter(User.id == tx.user_id).first()
    if tx.type == "deposit":
        u.wallet_balance += tx.amount
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/admin/add-tournament")
def add_tournament(title: str = Form(...), game: str = Form(...), entry_fee: float = Form(...), prize_pool: float = Form(...), max_teams: int = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403)
    t = Tournament(title=title, game=game, entry_fee=entry_fee, prize_pool=prize_pool, max_teams=max_teams)
    db.add(t)
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)

class TournamentJoin(Base):
    __tablename__ = "tournament_joins"
    id = Column(Integer, primary_key=True)
    tournament_id = Column(Integer, ForeignKey("tournaments.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    joined_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

@app.post("/tournament/join/{tournament_id}")
def join_tournament(tournament_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404, "Tournament not found")
    if t.status != "upcoming":
        raise HTTPException(400, "Tournament not open")
    already = db.query(TournamentJoin).filter(TournamentJoin.tournament_id == tournament_id, TournamentJoin.user_id == user.id).first()
    if already:
        raise HTTPException(400, "Already joined")
    if user.wallet_balance < t.entry_fee:
        raise HTTPException(400, "Insufficient balance")
    user.wallet_balance -= t.entry_fee
    user.locked_balance += t.entry_fee
    db.add(Transaction(user_id=user.id, amount=t.entry_fee, type="entry_fee", status="locked", reference_id=f"tournament_{tournament_id}"))
    db.add(TournamentJoin(tournament_id=tournament_id, user_id=user.id))
    db.commit()
    return RedirectResponse(url="/dashboard", status_code=303)

@app.post("/admin/declare-winner/{tournament_id}")
def declare_winner(tournament_id: int, winner_user_id: int = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403)
    
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404, "Tournament not found")
    if t.status != "upcoming":
        raise HTTPException(400, "Tournament already completed")
    
    joins = db.query(TournamentJoin).filter(TournamentJoin.tournament_id == tournament_id).all()
    if len(joins) < 2:
        raise HTTPException(400, "At least 2 players needed")
    
    winner_join = next((j for j in joins if j.user_id == winner_user_id), None)
    if not winner_join:
        raise HTTPException(400, "Winner not in tournament")
    
    total_pool = t.entry_fee * len(joins)
    commission = total_pool * 0.15
    reward = total_pool - commission  # 85%
    
    # Winner ko reward
    winner = db.query(User).filter(User.id == winner_user_id).first()
    winner.locked_balance -= t.entry_fee
    winner.wallet_balance += reward
    db.add(Transaction(user_id=winner_user_id, amount=reward, type="reward", status="completed", reference_id=f"tournament_{tournament_id}"))
    
    # Losers ka locked balance clear (paisa platform ko gaya)
    for j in joins:
        if j.user_id != winner_user_id:
            loser = db.query(User).filter(User.id == j.user_id).first()
            loser.locked_balance -= t.entry_fee
            db.add(Transaction(user_id=j.user_id, amount=t.entry_fee, type="entry_fee", status="lost", reference_id=f"tournament_{tournament_id}"))
    
    # Platform commission record
    db.add(Transaction(user_id=None, amount=commission, type="commission", status="completed", reference_id=f"tournament_{tournament_id}"))
    
    t.status = "completed"
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/admin/delete-tournament/{tournament_id}")
def delete_tournament(tournament_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404)
    # Joined users ka locked balance wapas karein
    joins = db.query(TournamentJoin).filter(TournamentJoin.tournament_id == tournament_id).all()
    for j in joins:
        u = db.query(User).filter(User.id == j.user_id).first()
        if u and t.status != "completed":
            u.locked_balance -= t.entry_fee
            u.wallet_balance += t.entry_fee
        db.delete(j)
    db.delete(t)
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/admin/delete-transaction/{tx_id}")
def delete_transaction(tx_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    tx = db.query(Transaction).filter(Transaction.id == tx_id).first()
    if tx:
        db.delete(tx)
        db.commit()
    return RedirectResponse(url="/admin", status_code=303)

@app.post("/admin/delete-user/{user_id}")
def delete_user(user_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    if user_id == user.id:
        raise HTTPException(400, "Cannot delete yourself")
    u = db.query(User).filter(User.id == user_id).first()
    if u:
        db.query(Transaction).filter(Transaction.user_id == user_id).delete()
        db.query(TournamentJoin).filter(TournamentJoin.user_id == user_id).delete()
        db.delete(u)
        db.commit()
    return RedirectResponse(url="/admin", status_code=303)


@app.get("/admin-login", response_class=HTMLResponse)
def admin_login_page(request: Request):
    return HTMLResponse("""
    <!DOCTYPE html><html><head><title>Admin Login</title>
    <style>body{font-family:Arial;padding:40px;background:#111;color:#fff}
    input{padding:10px;margin:5px;width:250px}button{padding:10px 30px;background:#0f0;border:0;cursor:pointer;font-weight:bold}</style></head>
    <body><h1>Admin Login</h1>
    <form method="post" action="/admin-login">
    <input name="phone" placeholder="Admin Phone" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <button type="submit">Login as Admin</button>
    </form></body></html>
    """)

@app.post("/admin-login")
def admin_login(phone: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == phone).first()
    if not user or not verify_password(password, user.password_hash) or not user.is_admin:
        return HTMLResponse("Invalid admin credentials or not an admin. <a href='/admin-login'>Try again</a>", status_code=401)
    token = create_token({"user_id": user.id})
    resp = RedirectResponse(url="/admin", status_code=303)
    resp.set_cookie("access_token", token, httponly=True)
    return resp

@app.post("/admin/set-room/{tournament_id}")
def set_room(tournament_id: int, room_id: str = Form(...), room_password: str = Form(""), stream_url: str = Form(""), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(403)
    t = db.query(Tournament).filter(Tournament.id == tournament_id).first()
    if not t:
        raise HTTPException(404)
    t.room_id = room_id
    t.room_password = room_password
    t.stream_url = stream_url
    t.status = "live"
    db.commit()
    return RedirectResponse(url="/admin", status_code=303)
