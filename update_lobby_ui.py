with open('templates/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

old = '''<div class="live-box">
🎮 <strong>Lobby/Room ID:</strong> {{ t.room_id }}
{% if t.room_password %} | 🔑 <strong>Password:</strong> {{ t.room_password }}{% endif %}
<br>
{% if t.stream_url %}
📺 <a href="{{ t.stream_url }}" target="_blank">▶ Watch Live Stream</a>
{% endif %}
</div>'''

new = '''<div class="live-box">
<h3 style="margin:0">🎮 Match LIVE hai!</h3>
<p style="font-size:20px;margin:5px 0">
<strong>Room ID:</strong> 
<span id="room-{{ t.id }}" style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_id }}</span>
<button onclick="navigator.clipboard.writeText('{{ t.room_id }}'); this.innerText='✅ Copied!'" style="background:#000;color:#fff;padding:5px 10px;border:0;cursor:pointer;border-radius:4px">📋 Copy</button>
</p>
{% if t.room_password %}
<p style="font-size:20px;margin:5px 0">
<strong>Password:</strong> 
<span style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_password }}</span>
<button onclick="navigator.clipboard.writeText('{{ t.room_password }}'); this.innerText='✅ Copied!'" style="background:#000;color:#fff;padding:5px 10px;border:0;cursor:pointer;border-radius:4px">📋 Copy</button>
</p>
{% endif %}
{% if t.stream_url %}
<p style="margin:10px 0">
<a href="{{ t.stream_url }}" target="_blank" style="background:#000;color:#0f0;padding:10px 20px;border-radius:6px;text-decoration:none;font-size:16px;display:inline-block">▶ Watch Live Stream</a>
</p>
{% endif %}
<p style="font-size:14px;margin-top:10px">Ab game mein jao, Room ID daalo, aur khelo!</p>
</div>'''

html = html.replace(old, new)

with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Dashboard updated with copy buttons!")
