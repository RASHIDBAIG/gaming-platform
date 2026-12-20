with open('main.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Duplicate Team/TeamMember classes count karein
import re
team_matches = list(re.finditer(r'class Team\(Base\):.*?(?=\nclass |\nBase\.metadata|\Z)', code, re.S))
member_matches = list(re.finditer(r'class TeamMember\(Base\):.*?(?=\nclass |\nBase\.metadata|\Z)', code, re.S))

print(f"Team classes found: {len(team_matches)}")
print(f"TeamMember classes found: {len(member_matches)}")

# Agar ek se zyada hain to extra wale hata dein
if len(team_matches) > 1:
    # Pehle wale ko rakhein, baqi hata dein (reverse order mein)
    for m in reversed(team_matches[1:]):
        code = code[:m.start()] + code[m.end():]
    print("Extra Team classes removed!")

if len(member_matches) > 1:
    for m in reversed(member_matches[1:]):
        code = code[:m.start()] + code[m.end():]
    print("Extra TeamMember classes removed!")

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("Done!")
