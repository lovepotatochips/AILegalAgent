import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.core.database import SessionLocal
from app.services.knowledge_service import KnowledgeService


def build_vector_index():
    db = SessionLocal()
    
    try:
        print("开始构建向量索引...")
        knowledge_service = KnowledgeService(db)
        
        print("正在索引法律条款...")
        law_count = knowledge_service.index_all_laws()
        print(f"✓ 已索引 {law_count} 条法律条款")
        
        print("正在索引法律知识...")
        knowledge_count = knowledge_service.index_all_knowledge()
        print(f"✓ 已索引 {knowledge_count} 条法律知识")
        
        print("\n向量索引构建完成！")
        
    except Exception as e:
        print(f"构建索引失败: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    build_vector_index()
