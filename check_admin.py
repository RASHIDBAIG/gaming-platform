with open('templates/admin.html', 'r', encoding='utf-8') as f:
    html = f.read()
if 'set-room' not in html:
    print('Admin panel mein set-room form nahi hai! Naya admin.html chahiye.')
else:
    print('Admin panel mein set-room form maujood hai!')
