with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Admin route ko update karein taake normal user ko redirect ya custom message mile
old_admin = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin only")'''

new_admin = '''@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not user.is_admin:
        return HTMLResponse(content="<h1>403 - Access Denied</h1><p>Yeh page sirf Admin ke liye hai. <a href='/dashboard'>Back to Dashboard</a></p>", status_code=403)'''

if old_admin in code:
    code = code.replace(old_admin, new_admin)
    print("Admin route secured with custom 403 page!")
else:
    print("Admin route not found - trying regex...")
    import re
    code = re.sub(
        r'if not user\.is_admin:\s*raise HTTPException\(status_code=403, detail="Admin only"\)',
        'if not user.is_admin:\n        return HTMLResponse(content="<h1>403 - Access Denied</h1><p>Yeh page sirf Admin ke liye hai. <a href=\'/dashboard\'>Back to Dashboard</a></p>", status_code=403)',
        code
    )

# Agar bina login /admin khole to login page par redirect karein
old_dep = 'def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
new_dep = 'def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):'

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Done!")
