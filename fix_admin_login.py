with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

admin_route = """

@app.get("/admin-login")
def admin_login_get():
    return {"message": "Admin Login page. Use POST /admin-login with phone and password."}

@app.post("/admin-login")
def admin_login_post(phone: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == phone).first()
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")
    if not user.is_admin:
        raise HTTPException(403, "Not an admin")
    token = create_token({"user_id": user.id})
    resp = RedirectResponse(url="/admin", status_code=303)
    resp.set_cookie("access_token", token, httponly=True)
    return resp
"""

if '/admin-login' not in code:
    code += admin_route
    print("Admin login route added!")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Done!")
