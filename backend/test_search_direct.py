import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.services.knowledge_service import KnowledgeService
from app.core.database import SessionLocal

db = SessionLocal()
ks = KnowledgeService(db)

print("Testing knowledge search...")
results = ks.search_laws("刑事责任年龄", n_results=3)
print(f"Results: {results}")
print(f"Results count: {len(results)}")

if results:
    for i, result in enumerate(results):
        print(f"\n{i+1}. {result['law_name']} - {result['article_number']}")
        print(f"   Content: {result['content'][:100]}...")

db.close()
