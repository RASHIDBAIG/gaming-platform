with open('templates/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()
import re
html = re.sub(r'\n<small style="color:#ff0">DEBUG:.*?</small><br>', '', html)
with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Debug line removed!')
