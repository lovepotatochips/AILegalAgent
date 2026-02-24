import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwiZXhwIjoxNzcxODU4MTkzfQ.MjfPdOy_jCgiJpl8Ksr6GHnAN1A9dyqqrtj4YnVDU0I"
headers = {"Authorization": f"Bearer {token}"}
response = requests.get('http://localhost:8000/api/auth/me', headers=headers)
print(f'Status: {response.status_code}')
print(f'Response: {response.text}')
