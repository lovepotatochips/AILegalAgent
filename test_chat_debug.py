import requests
import json

response = requests.post('http://localhost:8000/api/auth/login', data={'username': 'admin', 'password': 'admin123'})
token = response.json()['access_token']

chat_response = requests.post(
    'http://localhost:8000/api/chat/send',
    json={'message': '刑事责任年龄', 'conversation_id': None},
    headers={'Authorization': f'Bearer {token}'}
)
print(f'Status: {chat_response.status_code}')
print(f'Response: {chat_response.text}')
if chat_response.status_code != 200:
    print(f'Headers: {chat_response.headers}')
