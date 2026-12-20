with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Admin login route add karein (agar nahi hai)
admin_login_code = '''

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
'''
if '/admin-login' not in code:
    code += admin_login_code
    print("Admin login route added!")

# 2. Admin route ko sirf admin ke liye lock karein (normal user ko block karein)
old_admin = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")'''

new_admin = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        return HTMLResponse("<h1>403 - Access Denied</h1><p>Yeh page sirf Admin ke liye hai. <a href='/dashboard'>Back to Dashboard</a></p>", status_code=403)'''

if old_admin in code:
    code = code.replace(old_admin, new_admin)
    print("Admin route secured!")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Done!")
