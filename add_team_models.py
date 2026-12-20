with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

team_models = '''

class Team(Base):
    __tablename__ = "teams"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    captain_id = Column(Integer, ForeignKey("users.id"))
    tournament_id = Column(Integer, ForeignKey("tournaments.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

class TeamMember(Base):
    __tablename__ = "team_members"
    id = Column(Integer, primary_key=True, index=True)
    team_id = Column(Integer, ForeignKey("teams.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    joined_at = Column(DateTime, default=datetime.utcnow)
'''
if 'class Team(Base):' not in code:
    code = code.replace('Base.metadata.create_all(bind=engine)', team_models + '\nBase.metadata.create_all(bind=engine)')

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Team models added!")
