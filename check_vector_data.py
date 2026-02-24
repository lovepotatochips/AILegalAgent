import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.core.vector_db import VectorDB
from app.core.database import SessionLocal
from app.models.law import LawArticle

db = SessionLocal()
vector_db = VectorDB()

print("Checking vector database data...")
print("=" * 50)

collection = vector_db.get_or_create_collection("legal_laws")
count = collection.count()
print(f"Legal laws collection count: {count}")

if count > 0:
    print(f"\nCollection metadata: {collection.metadata}")
    
    # Get some data
    data = collection.get(limit=5, include=['documents', 'metadatas', 'embeddings'])
    print(f"\nSample data (first 5):")
    for i, (doc, meta) in enumerate(zip(data['documents'][:5], data['metadatas'][:5])):
        print(f"\n{i+1}. ID: {meta.get('id')}")
        print(f"   Content: {doc[:100]}...")
        print(f"   Metadata: {meta}")
        
        # Check if law exists in database
        law = db.query(LawArticle).filter(LawArticle.id == meta.get('id')).first()
        print(f"   Law in DB: {'Yes' if law else 'No'}")
        if law:
            print(f"   Law title: {law.title}")

# Check database
print(f"\n{'=' * 50}")
print("Checking database...")
laws = db.query(LawArticle).all()
print(f"Total laws in database: {len(laws)}")
for law in laws[:5]:
    print(f"\n- {law.law_name} - {law.article_number}")
    print(f"  Title: {law.title}")

db.close()
