with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Admin route mein bina login par /admin-login redirect
old = '''def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):'''
new = '''def admin_page(request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):'''

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
