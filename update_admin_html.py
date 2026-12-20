with open('templates/admin.html', 'r', encoding='utf-8') as f:
    html = f.read()

old = '<input type="number" name="max_teams" placeholder="Max Teams" required>'
new = '<input type="number" name="max_teams" placeholder="Max Teams" required>\n<input type="datetime-local" name="start_time" required>'
html = html.replace(old, new)

with open('templates/admin.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("admin.html updated with start_time input!")
