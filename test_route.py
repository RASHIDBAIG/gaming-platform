import requests

# Login as Rashid (admin) - pehle login karein aur cookie lein
s = requests.Session()
r = s.post('http://127.0.0.1:8000/login', data={'phone': '03339228768', 'password': 'rashid123'}, allow_redirects=False)
print('Login status:', r.status_code)

# Ab set_room call karein
r2 = s.post('http://127.0.0.1:8000/admin/set-room/1', data={'room_id': '12345678', 'room_password': 'test123', 'stream_url': 'https://youtube.com/live/test'}, allow_redirects=False)
print('Set-room status:', r2.status_code)
print('Location:', r2.headers.get('location', 'none'))
