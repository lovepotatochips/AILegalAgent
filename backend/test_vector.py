import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from app.core.vector_db import vector_db

print("Testing vector database...")

law_collection = vector_db.get_or_create_collection("legal_laws")
print(f"Legal laws collection count: {law_collection.count()}")

knowledge_collection = vector_db.get_or_create_collection("legal_knowledge")
print(f"Legal knowledge collection count: {knowledge_collection.count()}")

if law_collection.count() > 0:
    results = law_collection.query(
        query_texts=["刑事责任"],
        n_results=3
    )
    print(f"\nQuery results for '刑事责任':")
    print(f"Documents: {len(results.get('documents', [[]])[0])}")
    if results.get('documents'):
        for i, (doc, meta) in enumerate(zip(results['documents'][0], results['metadatas'][0])):
            print(f"\n{i+1}. {doc[:100]}...")
            print(f"   Metadata: {meta}")
