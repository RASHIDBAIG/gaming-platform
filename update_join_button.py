with open('templates/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Purane live-box ko naye live-box se replace karein
old = '''<div class="live-box">
<h3 style="margin:0">🎮 Match LIVE hai!</h3>
<p style="font-size:20px;margin:5px 0">
<strong>Room ID:</strong> 
<span style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_id }}</span>
<button class="copy-btn" onclick="navigator.clipboard.writeText('{{ t.room_id }}'); this.innerText='✅ Copied!'">📋 Copy</button>
</p>
{% if t.room_password %}
<p style="font-size:20px;margin:5px 0">
<strong>Password:</strong> 
<span style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_password }}</span>
<button class="copy-btn" onclick="navigator.clipboard.writeText('{{ t.room_password }}'); this.innerText='✅ Copied!'">📋 Copy</button>
</p>
{% endif %}
{% if t.stream_url %}
<p style="margin:10px 0">
<a href="{{ t.stream_url }}" target="_blank" style="background:#000;color:#0f0;padding:10px 20px;border-radius:6px;text-decoration:none;font-size:16px;display:inline-block">▶ Watch Live Stream</a>
</p>
{% endif %}
<p style="font-size:14px;margin-top:10px">Ab game mein jao, Room ID daalo, aur khelo!</p>
</div>'''

new = '''<div class="live-box">
<h3 style="margin:0">🎮 Match LIVE hai!</h3>
<p style="font-size:20px;margin:5px 0">
<strong>Room ID:</strong> 
<span style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_id }}</span>
<button class="copy-btn" onclick="navigator.clipboard.writeText('{{ t.room_id }}'); this.innerText='✅ Copied!'">📋 Copy</button>
</p>
{% if t.room_password %}
<p style="font-size:20px;margin:5px 0">
<strong>Password:</strong> 
<span style="background:#000;color:#0f0;padding:5px 10px;border-radius:4px;font-family:monospace;font-size:18px">{{ t.room_password }}</span>
<button class="copy-btn" onclick="navigator.clipboard.writeText('{{ t.room_password }}'); this.innerText='✅ Copied!'">📋 Copy</button>
</p>
{% endif %}
{% if t.stream_url %}
<p style="margin:10px 0">
<a href="{{ t.stream_url }}" target="_blank" style="background:#000;color:#0f0;padding:12px 25px;border-radius:6px;text-decoration:none;font-size:18px;display:inline-block;font-weight:bold">🎮 JOIN GAME NOW</a>
</p>
{% endif %}
<p style="font-size:14px;margin-top:10px">Joining Code: Room ID upar se copy karein, game mein paste karein, aur khelo!</p>
</div>'''

html = html.replace(old, new)

with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Dashboard updated with JOIN GAME NOW button!")
