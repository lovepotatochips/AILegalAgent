import requests
import json

response = requests.post('http://localhost:8000/api/auth/login', data={'username': 'admin', 'password': 'admin123'})
token = response.json()['access_token']

search_response = requests.get(
    'http://localhost:8000/api/knowledge-base/search',
    params={'query': '刑事责任年龄', 'n_results': 3},
    headers={'Authorization': f'Bearer {token}'}
)
print(f'Search Status: {search_response.status_code}')
print(f'Search Response: {json.dumps(search_response.json(), ensure_ascii=False, indent=2)}')
