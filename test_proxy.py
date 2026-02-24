import requests
import json

response = requests.post('http://localhost:8000/api/auth/login', data={'username': 'admin', 'password': 'admin123'})
print(f'直接访问后端 - Login Status: {response.status_code}')
token = response.json()['access_token']

chat_response = requests.post(
    'http://localhost:8000/api/chat/send',
    json={'message': '刑事责任年龄', 'conversation_id': None},
    headers={'Authorization': f'Bearer {token}'}
)
print(f'直接访问后端 - Chat Status: {chat_response.status_code}')

try:
    proxy_response = requests.post(
        'http://localhost:3000/api/chat/send',
        json={'message': '刑事责任年龄', 'conversation_id': None},
        headers={'Authorization': f'Bearer {token}'}
    )
    print(f'通过前端代理 - Status: {proxy_response.status_code}')
    print(f'通过前端代理 - Response: {proxy_response.text[:200]}')
except Exception as e:
    print(f'通过前端代理 - Error: {e}')
