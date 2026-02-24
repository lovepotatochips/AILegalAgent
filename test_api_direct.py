import requests
import json

login_response = requests.post('http://localhost:8000/api/auth/login', data={'username': 'admin', 'password': 'admin123'})
print(f"Login: {login_response.status_code}")
token = login_response.json()['access_token']

chat_response = requests.post(
    'http://localhost:8000/api/chat/send',
    json={'message': '刑事责任年龄', 'conversation_id': None},
    headers={'Authorization': f'Bearer {token}'}
)
print(f"Chat: {chat_response.status_code}")
print(f"Response: {json.dumps(chat_response.json(), ensure_ascii=False, indent=2)}")
