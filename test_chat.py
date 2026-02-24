import requests
import json

response = requests.post('http://localhost:8000/api/auth/login', data={'username': 'admin', 'password': 'admin123'})
print(f'Login Status: {response.status_code}')
if response.status_code == 200:
    token = response.json()['access_token']
    print(f'Token: {token}')
    
    chat_response = requests.post(
        'http://localhost:8000/api/chat/send',
        json={'message': '刑事责任年龄', 'conversation_id': None},
        headers={'Authorization': f'Bearer {token}'}
    )
    print(f'\nChat Status: {chat_response.status_code}')
    print(f'Chat Response: {json.dumps(chat_response.json(), ensure_ascii=False, indent=2)}')
else:
    print(f'Login failed: {response.text}')
