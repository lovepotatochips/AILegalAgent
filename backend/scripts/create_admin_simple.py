import requests
import json


def create_admin_via_api():
    api_url = "http://localhost:8000/api/auth/register"
    
    admin_data = {
        "username": "admin",
        "email": "admin@ailegalagent.com",
        "phone": "13800000000",
        "password": "admin123",
        "nickname": "系统管理员",
        "user_type": "admin"
    }
    
    try:
        print("正在创建Admin账号...")
        print(f"API地址: {api_url}")
        
        response = requests.post(api_url, json=admin_data, timeout=5)
        
        if response.status_code == 201:
            print("\n" + "="*50)
            print("Admin账号创建成功！")
            print("="*50)
            print("用户名: admin")
            print("密码: admin123")
            print("邮箱: admin@ailegalagent.com")
            print("="*50 + "\n")
        elif response.status_code == 400:
            print("Admin账号已存在！")
            print("\n" + "="*50)
            print("现有Admin账号信息：")
            print("="*50)
            print("用户名: admin")
            print("密码: admin123")
            print("邮箱: admin@ailegalagent.com")
            print("="*50 + "\n")
        else:
            print(f"创建失败，状态码: {response.status_code}")
            print(f"响应: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("错误: 无法连接到后端服务")
        print("请确保后端服务正在运行 (http://localhost:8000)")
    except Exception as e:
        print(f"错误: {e}")


if __name__ == "__main__":
    create_admin_via_api()
