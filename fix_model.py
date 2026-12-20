with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Tournament class ke andar columns add karein (agar nahi hain)
if 'game_mode = Column' not in code:
    # status column ke baad add karein
    code = code.replace(
        '    status = Column(String(20), default=\"upcoming\")',
        '    status = Column(String(20), default=\"upcoming\")\n    game_mode = Column(String(20), default=\"1v1\")\n    players_per_team = Column(Integer, default=1)'
    )
    print("Tournament model updated with game_mode and players_per_team!")
else:
    print("Columns already exist in model.")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
