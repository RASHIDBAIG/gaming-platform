with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Agar /admin-login pehle se nahi hai to add karein
if '/admin-login' not in code:
    admin_login = '''

@app.get("/admin-login", response_class=HTMLResponse)
def admin_login_page(request: Request):
    return HTMLResponse('''
    <!DOCTYPE html><html><head><title>Admin Login</title>
    <style>body{font-family:Arial;padding:40px;background:#111;color:#fff}
    input{padding:10px;margin:5px;width:250px}button{padding:10px 30px;background:#0f0;border:0;cursor:pointer;font-weight:bold}</style></head>
    <body><h1>🔐 Admin Login</h1>
    <form method="post" action="/admin-login">
    <input name="phone" placeholder="Admin Phone" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <button type="submit">Login as Admin</button>
    </form></body></html>
    ''')

@app.post("/admin-login")
def admin_login(phone: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == phone).first()
    if not user or not verify_password(password, user.password_hash):
        return HTMLResponse("Invalid credentials. <a href='/admin-login'>Try again</a>", status_code=401)
    if not user.is_admin:
        return HTMLResponse("Yeh account Admin nahi hai. <a href='/admin-login'>Try again</a>", status_code=403)
    token = create_token({"user_id": user.id})
    resp = RedirectResponse(url="/admin", status_code=303)
    resp.set_cookie("access_token", token, httponly=True)
    return resp
'''
    code += admin_login
    print("Admin login route added!")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Done!")
