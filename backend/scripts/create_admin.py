import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.security import get_password_hash
from app.models.user import User
from app.core.database import Base


def create_admin_user():
    engine = create_engine("mysql+pymysql://root:password@localhost:3306/ailegalagent", echo=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        existing_admin = db.query(User).filter(User.username == "admin").first()
        
        if existing_admin:
            print("Admin用户已存在，更新密码...")
            existing_admin.hashed_password = get_password_hash("admin123")
            existing_admin.email = "admin@ailegalagent.com"
            existing_admin.nickname = "系统管理员"
            existing_admin.is_active = True
            existing_admin.is_verified = True
            existing_admin.user_type = "admin"
        else:
            print("创建Admin用户...")
            admin_user = User(
                username="admin",
                email="admin@ailegalagent.com",
                phone="13800000000",
                hashed_password=get_password_hash("admin123"),
                nickname="系统管理员",
                is_active=True,
                is_verified=True,
                user_type="admin"
            )
            db.add(admin_user)
        
        db.commit()
        print("\n" + "="*50)
        print("Admin账号创建成功！")
        print("="*50)
        print("用户名: admin")
        print("密码: admin123")
        print("邮箱: admin@ailegalagent.com")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"错误: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    create_admin_user()
