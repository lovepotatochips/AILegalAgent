import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.knowledge_service import KnowledgeService
from app.core.database import SessionLocal

db = SessionLocal()
ks = KnowledgeService(db)

print("Testing knowledge search...")
print("=" * 50)

results = ks.search_laws("刑事责任年龄", n_results=3)
print(f"Results: {len(results)} found")

if results:
    for i, result in enumerate(results):
        print(f"\n{i+1}. {result['law_name']} - {result['article_number']}")
        print(f"   Title: {result['title']}")
        print(f"   Content: {result['content'][:100]}...")
        print(f"   Score: {result['score']:.4f}")
else:
    print("No results found")

db.close()
