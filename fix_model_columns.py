with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Check karein ke Tournament model mein room_id hai ya nahi
if 'room_id = Column' not in code:
    # Tournament class ke andar status ke baad columns add karein
    old = '    status = Column(String(20), default="upcoming")'
    new = '''    status = Column(String(20), default="upcoming")
    room_id = Column(String(50))
    room_password = Column(String(50))
    stream_url = Column(String(300))'''
    code = code.replace(old, new, 1)
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print('Tournament model mein room_id, room_password, stream_url add ho gaye!')
else:
    print('Columns pehle se model mein hain')
