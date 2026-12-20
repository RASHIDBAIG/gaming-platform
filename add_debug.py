with open('templates/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Har tournament ke andar debug line add karein (sirf agar nahi hai)
if 'DEBUG:' not in html:
    html = html.replace(
        '<small>Entry: Rs.{{ t.entry_fee }} | Prize: Rs.{{ t.prize_pool }} | Time: {{ t.start_time or \'TBA\' }}</small><br>',
        '<small>Entry: Rs.{{ t.entry_fee }} | Prize: Rs.{{ t.prize_pool }} | Time: {{ t.start_time or \'TBA\' }}</small><br>\n<small style="color:#ff0">DEBUG: status={{ t.status }} | room_id={{ t.room_id }} | password={{ t.room_password }}</small><br>'
    )
    with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('Debug line added!')
else:
    print('Debug line already present')
