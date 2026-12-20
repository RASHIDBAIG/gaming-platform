with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

if 'stream_url' not in code:
    code = code.replace(
        '    room_id = Column(String(50))\n    room_password = Column(String(50))',
        '    room_id = Column(String(50))\n    room_password = Column(String(50))\n    stream_url = Column(String(300))'
    )
    code = code.replace(
        'def set_room(tournament_id: int, room_id: str = Form(...), room_password: str = Form(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):',
        'def set_room(tournament_id: int, room_id: str = Form(...), room_password: str = Form(...), stream_url: str = Form(""), user: User = Depends(get_current_user), db: Session = Depends(get_db)):'
    )
    code = code.replace(
        '    t.room_id = room_id\n    t.room_password = room_password\n    t.status = "live"',
        '    t.room_id = room_id\n    t.room_password = room_password\n    t.stream_url = stream_url\n    t.status = "live"'
    )
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(code)
    print("main.py mein stream_url add ho gaya!")
else:
    print("stream_url pehle se maujood hai.")
